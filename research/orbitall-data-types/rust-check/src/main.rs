//! Check that arrow-rs and pyarrow agree on the proposed Parquet layout.
//!
//!     rust-check <from_python.parquet> <from_rust.parquet>
//!
//! It reads the first file, which `measure_parquet.py` wrote, and prints what
//! it finds. Then it writes two molecules to the second file, for
//! `measure_parquet.py --read-rust` to read.

use std::collections::HashMap;
use std::fs::File;
use std::sync::Arc;

use arrow::array::{
    Array, ArrayRef, FixedSizeListArray, Float64Array, Int32Array, ListArray, UInt8Array,
    new_null_array,
};
use arrow::buffer::OffsetBuffer;
use arrow::datatypes::{DataType, Field, Schema};
use arrow::record_batch::RecordBatch;
use parquet::arrow::ArrowWriter;
use parquet::arrow::arrow_reader::ParquetRecordBatchReaderBuilder;
use parquet::basic::{Compression, Encoding, ZstdLevel};
use parquet::file::metadata::KeyValue;
use parquet::file::properties::WriterProperties;
use parquet::schema::types::ColumnPath;

type Failure = Box<dyn std::error::Error>;

fn read(path: &str) -> Result<(), Failure> {
    let builder = ParquetRecordBatchReaderBuilder::try_new(File::open(path)?)?;
    let schema = builder.schema().clone();
    println!(
        "file keys: {:?}",
        schema.metadata().keys().collect::<Vec<_>>()
    );
    for field in schema.fields() {
        println!(
            "  {}: {}, nullable={}, metadata={:?}",
            field.name(),
            field.data_type(),
            field.is_nullable(),
            field.metadata()
        );
    }
    let mut rows = 0;
    for batch in builder.build()? {
        let batch = batch?;
        if rows == 0 {
            let column = batch
                .column_by_name("positions")
                .ok_or("no positions column")?;
            let list = column
                .as_any()
                .downcast_ref::<ListArray>()
                .ok_or("positions isn't a list")?;
            let vectors = list
                .values()
                .as_any()
                .downcast_ref::<FixedSizeListArray>()
                .ok_or("positions doesn't hold fixed-size lists")?;
            let numbers = vectors
                .values()
                .as_any()
                .downcast_ref::<Float64Array>()
                .ok_or("positions doesn't hold float64")?;
            // One flat slice: x, y and z of every atom of every molecule.
            let flat: &[f64] = numbers.values();
            let offsets = list.value_offsets();
            println!(
                "molecule 0 has {} atoms; its first is at {:?}; the batch's positions are one slice of {} numbers",
                offsets[1] - offsets[0],
                &flat[0..3],
                flat.len()
            );
            let hessian = batch.column_by_name("hessian").ok_or("no hessian column")?;
            println!(
                "hessian: {} of {} rows are null",
                hessian.null_count(),
                hessian.len()
            );
        }
        rows += batch.num_rows();
    }
    println!("rows read: {rows}");
    Ok(())
}

fn write(path: &str) -> Result<(), Failure> {
    let unit = |name: &str| HashMap::from([("unit".to_string(), name.to_string())]);
    // Water and H2. Rounded example geometries, in Ångström.
    let numbers = Float64Array::from(vec![
        0.0, 0.0, 0.1173, 0.0, 0.7572, -0.4692, 0.0, -0.7572, -0.4692, 0.0, 0.0, 0.0, 0.0, 0.0,
        0.74,
    ]);
    let element = Arc::new(Field::new("element", DataType::Float64, false));
    let vectors = FixedSizeListArray::try_new(element, 3, Arc::new(numbers), None)?;
    let vector = Arc::new(Field::new("element", vectors.data_type().clone(), false));
    let offsets = OffsetBuffer::new(vec![0i32, 3, 5].into());
    let positions = ListArray::try_new(vector, offsets.clone(), Arc::new(vectors), None)?;
    let atomic_numbers = ListArray::try_new(
        Arc::new(Field::new("element", DataType::UInt8, false)),
        offsets,
        Arc::new(UInt8Array::from(vec![8u8, 1, 1, 1, 1])),
        None,
    )?;
    let per_atom_vector = positions.data_type().clone();

    let version = "{\"version\": \"0.1.0\"}".to_string();
    let fields = vec![
        Field::new("atomic_numbers", atomic_numbers.data_type().clone(), false),
        Field::new("positions", per_atom_vector.clone(), false).with_metadata(unit("angstrom")),
        Field::new("charge", DataType::Int32, false).with_metadata(unit("e")),
        Field::new("multiplicity", DataType::Int32, false),
        Field::new("energy", DataType::Float64, true).with_metadata(unit("eV")),
        Field::new("forces", per_atom_vector.clone(), true).with_metadata(unit("eV / angstrom")),
    ];
    let schema = Arc::new(Schema::new_with_metadata(
        fields,
        HashMap::from([("molsim".to_string(), version.clone())]),
    ));
    let columns: Vec<ArrayRef> = vec![
        Arc::new(atomic_numbers),
        Arc::new(positions),
        Arc::new(Int32Array::from(vec![0, 0])),
        Arc::new(Int32Array::from(vec![1, 1])),
        // An example energy for water, and none for H2.
        Arc::new(Float64Array::from(vec![Some(-2079.1), None])),
        new_null_array(&per_atom_vector, 2),
    ];
    let batch = RecordBatch::try_new(schema.clone(), columns)?;

    let vector_leaf = |name: &str| {
        ColumnPath::from(vec![
            name.to_string(),
            "list".into(),
            "element".into(),
            "list".into(),
            "element".into(),
        ])
    };
    let properties = WriterProperties::builder()
        .set_compression(Compression::ZSTD(ZstdLevel::default()))
        .set_dictionary_enabled(false)
        .set_column_encoding(vector_leaf("positions"), Encoding::BYTE_STREAM_SPLIT)
        .set_column_encoding(vector_leaf("forces"), Encoding::BYTE_STREAM_SPLIT)
        .set_column_encoding(ColumnPath::from("energy"), Encoding::BYTE_STREAM_SPLIT)
        // arrow-rs keeps the schema's own metadata only inside its ARROW:schema
        // entry, where DuckDB and polars don't look. So set the key here too.
        .set_key_value_metadata(Some(vec![KeyValue::new("molsim".to_string(), version)]))
        .build();
    let mut writer = ArrowWriter::try_new(File::create(path)?, schema, Some(properties))?;
    writer.write(&batch)?;
    writer.close()?;
    println!("wrote {path}");
    Ok(())
}

fn main() -> Result<(), Failure> {
    let arguments: Vec<String> = std::env::args().collect();
    if arguments.len() != 3 {
        return Err("usage: rust-check <from_python.parquet> <from_rust.parquet>".into());
    }
    read(&arguments[1])?;
    write(&arguments[2])
}
