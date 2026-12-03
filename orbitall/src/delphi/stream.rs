//! Delphi's event stream: every event, and every span as it closes, written as
//! one line of JSON.
//!
//! Rust code emits events with `tracing`. Python code emits them with
//! structlog, whose last processor hands them to [`emit_python`]. Both reach
//! the same layer, [`StreamLayer`], which writes each line to the sinks that are
//! attached: files, in-memory captures for tests, and standard error.
//!
//! Each line starts with the same keys: `time`, `level`, `source`, `run_id`
//! (inside a calculation), `spans` and `event`. The event's own fields follow.
//! When a span closes, the layer writes a `span closed` event with the span's
//! name, its fields and `elapsed_ms`; when one opens, a `span opened` event.
//! Every line inside a span has a `span_id`: the span itself for those two
//! events, and the innermost span for the rest. Span events also have the
//! `parent_id` of the span around them.
//!
//! Fields can be lists and maps: pass them with `tracing::field::valuable`.
//! That needs `--cfg tracing_unstable`, which `orbitall/.cargo/config.toml`
//! sets. Without it, Delphi doesn't compile.
//!
//! Nothing here writes to standard output.

use std::fs::File;
use std::io::Write;
use std::path::Path;
use std::sync::Mutex;
use std::sync::atomic::{AtomicU64, Ordering};
use std::time::{Instant, SystemTime, UNIX_EPOCH};

use serde_json::{Map, Number, Value};
use tracing::field::{Field, Visit};
use tracing::span::{Attributes, Id, Record};
use tracing::{Event, Level, Subscriber};
use tracing_subscriber::fmt::format::Writer;
use tracing_subscriber::fmt::time::FormatTime;
use tracing_subscriber::layer::{Context, Layer, SubscriberExt};
use tracing_subscriber::registry::{LookupSpan, Scope};

use super::error::{Error, Result};

#[cfg(not(tracing_unstable))]
compile_error!(
    "Delphi's event stream needs `--cfg tracing_unstable`. orbitall/.cargo/config.toml \
     sets it, but Cargo ignores that when RUSTFLAGS is set: add it to RUSTFLAGS, \
     or build from orbitall/."
);

/// The `tracing` target of events and spans that come from Python.
pub const PYTHON_TARGET: &str = "delphi::python";

/// The keys every line starts with. An event field with one of these names is
/// written as `<name>_field` instead.
const FIXED_KEYS: [&str; 7] = [
    "time", "level", "source", "run_id", "spans", "span_id", "event",
];

/// The version of the line format, written on each `run` span.
pub const STREAM_VERSION: u32 = 1;

/// Arrays longer than this are shortened on standard error's readable lines.
const TEXT_ARRAY_LIMIT: usize = 6;

/// How serious an event is. `tracing`'s TRACE level isn't written anywhere.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub enum Severity {
    Debug,
    Info,
    Warning,
    Error,
}

impl Severity {
    fn of(level: &Level) -> Option<Severity> {
        match *level {
            Level::ERROR => Some(Severity::Error),
            Level::WARN => Some(Severity::Warning),
            Level::INFO => Some(Severity::Info),
            Level::DEBUG => Some(Severity::Debug),
            Level::TRACE => None,
        }
    }

    pub fn name(self) -> &'static str {
        match self {
            Severity::Debug => "debug",
            Severity::Info => "info",
            Severity::Warning => "warning",
            Severity::Error => "error",
        }
    }

    /// Read a level name, as structlog spells them.
    pub fn parse(name: &str) -> Result<Severity> {
        match name.to_ascii_lowercase().as_str() {
            "debug" => Ok(Severity::Debug),
            "info" | "msg" => Ok(Severity::Info),
            "warning" | "warn" => Ok(Severity::Warning),
            "error" | "exception" | "critical" | "fatal" => Ok(Severity::Error),
            _ => Err(Error::Input(format!("unknown log level {name:?}"))),
        }
    }
}

/// What standard error shows.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum StderrMode {
    /// Readable lines if a file is attached, so the file has the stream and a
    /// person sees progress. Otherwise the stream itself, as JSON, so nothing
    /// is lost.
    Auto,
    /// Readable lines, at info and above.
    Text,
    /// The stream as JSON lines, at info and above.
    Json,
    /// Nothing.
    Off,
}

impl StderrMode {
    pub fn name(self) -> &'static str {
        match self {
            StderrMode::Auto => "auto",
            StderrMode::Text => "text",
            StderrMode::Json => "json",
            StderrMode::Off => "off",
        }
    }

    pub fn parse(name: &str) -> Result<StderrMode> {
        match name {
            "auto" => Ok(StderrMode::Auto),
            "text" => Ok(StderrMode::Text),
            "json" => Ok(StderrMode::Json),
            "off" => Ok(StderrMode::Off),
            _ => Err(Error::Input(format!(
                "standard error mode {name:?}: use \"auto\", \"text\", \"json\" or \"off\""
            ))),
        }
    }
}

enum Target {
    File(File),
    Memory(Vec<String>),
}

struct Sink {
    id: u64,
    target: Target,
    /// Only take lines from this calculation.
    run_id: Option<String>,
}

struct State {
    sinks: Vec<Sink>,
    stderr: StderrMode,
}

static STATE: Mutex<State> = Mutex::new(State {
    sinks: Vec::new(),
    stderr: StderrMode::Auto,
});
static NEXT_SINK: AtomicU64 = AtomicU64::new(1);
static NEXT_RUN: AtomicU64 = AtomicU64::new(1);

fn state() -> std::sync::MutexGuard<'static, State> {
    // A panic while writing a line leaves nothing half-done that matters, so
    // keep going after one.
    STATE
        .lock()
        .unwrap_or_else(|poisoned| poisoned.into_inner())
}

/// Make this process's `tracing` events go to the stream. Call it once, at
/// start-up. If something else has already set a subscriber, keep that one.
pub fn install() {
    let subscriber = tracing_subscriber::registry()
        .with(tracing_subscriber::filter::LevelFilter::DEBUG)
        .with(StreamLayer);
    drop(tracing::subscriber::set_global_default(subscriber));
}

/// Choose what standard error shows. Returns what it showed before.
pub fn set_stderr(mode: StderrMode) -> StderrMode {
    std::mem::replace(&mut state().stderr, mode)
}

/// Detaches its sink when dropped.
#[must_use = "the sink is detached when this is dropped"]
pub struct SinkGuard {
    id: u64,
}

impl Drop for SinkGuard {
    fn drop(&mut self) {
        detach(self.id);
    }
}

impl SinkGuard {
    pub fn id(&self) -> u64 {
        self.id
    }

    /// Keep the sink attached until [`detach`] is called with its id.
    pub fn keep(self) -> u64 {
        let id = self.id;
        std::mem::forget(self);
        id
    }
}

fn attach(target: Target, run_id: Option<String>) -> SinkGuard {
    let id = NEXT_SINK.fetch_add(1, Ordering::Relaxed);
    state().sinks.push(Sink { id, target, run_id });
    SinkGuard { id }
}

/// Write the stream to a file, replacing anything in it. With a `run_id`,
/// only that calculation's lines go there.
pub fn attach_file(path: &Path, run_id: Option<String>) -> Result<SinkGuard> {
    let file = File::create(path)
        .map_err(|error| Error::Io(format!("can't write {}: {error}", path.display())))?;
    Ok(attach(Target::File(file), run_id))
}

/// Start keeping lines in memory; [`finish_capture`] returns them.
pub fn start_capture() -> SinkGuard {
    attach(Target::Memory(Vec::new()), None)
}

/// Detach a capture and return its lines.
pub fn finish_capture(guard: SinkGuard) -> Vec<String> {
    let id = guard.keep();
    take_capture(id)
}

/// Detach a capture by its id and return its lines.
pub fn take_capture(id: u64) -> Vec<String> {
    let mut state = state();
    let Some(index) = state.sinks.iter().position(|sink| sink.id == id) else {
        return Vec::new();
    };
    match state.sinks.remove(index).target {
        Target::Memory(lines) => lines,
        Target::File(_) => Vec::new(),
    }
}

/// Detach a sink. Detaching one that's already gone does nothing.
pub fn detach(id: u64) {
    state().sinks.retain(|sink| sink.id != id);
}

/// A new id for a calculation: unique within this process, and unlikely to
/// repeat across processes.
pub fn new_run_id() -> String {
    let nanos = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map_or(0, |elapsed| elapsed.as_nanos());
    let mixed = (nanos as u64) ^ (u64::from(std::process::id()) << 32);
    let count = NEXT_RUN.fetch_add(1, Ordering::Relaxed);
    format!("{:012x}-{count}", mixed & 0xffff_ffff_ffff)
}

/// This machine's name, or "" if it can't be read.
fn host_name() -> String {
    unsafe extern "C" {
        fn gethostname(name: *mut std::ffi::c_char, length: usize) -> std::ffi::c_int;
    }
    let mut buffer = [0u8; 256];
    // SAFETY: gethostname writes at most `length` bytes into the buffer.
    let status = unsafe { gethostname(buffer.as_mut_ptr().cast(), buffer.len() - 1) };
    if status != 0 {
        return String::new();
    }
    let end = buffer.iter().position(|&byte| byte == 0).unwrap_or(0);
    String::from_utf8_lossy(&buffer[..end]).into_owned()
}

/// The span of one calculation. Besides its `run_id`, it records which Delphi
/// and which machine ran it.
pub fn run_span(run_id: &str) -> tracing::Span {
    tracing::info_span!(
        "run",
        run_id,
        delphi_version = env!("CARGO_PKG_VERSION"),
        stream_version = STREAM_VERSION,
        host = host_name().as_str(),
        pid = std::process::id(),
    )
}

/// Emit an event from Python. `fields` is a JSON object.
pub fn emit_python(severity: Severity, event: &str, fields: &str) {
    let (python_event, python_fields) = (event, fields);
    match severity {
        Severity::Debug => {
            tracing::debug!(target: PYTHON_TARGET, python_event, python_fields, "python event")
        }
        Severity::Info => {
            tracing::info!(target: PYTHON_TARGET, python_event, python_fields, "python event")
        }
        Severity::Warning => {
            tracing::warn!(target: PYTHON_TARGET, python_event, python_fields, "python event")
        }
        Severity::Error => {
            tracing::error!(target: PYTHON_TARGET, python_event, python_fields, "python event")
        }
    }
}

/// Make a span for Python. `fields` is a JSON object.
pub fn python_span(severity: Severity, name: &str, fields: &str) -> tracing::Span {
    let (span_name, python_fields) = (name, fields);
    match severity {
        Severity::Debug => {
            tracing::debug_span!(target: PYTHON_TARGET, "python", span_name, python_fields)
        }
        Severity::Info => {
            tracing::info_span!(target: PYTHON_TARGET, "python", span_name, python_fields)
        }
        Severity::Warning => {
            tracing::warn_span!(target: PYTHON_TARGET, "python", span_name, python_fields)
        }
        Severity::Error => {
            tracing::error_span!(target: PYTHON_TARGET, "python", span_name, python_fields)
        }
    }
}

// Reading fields.

/// Collects an event's or a span's fields as JSON, in order.
#[derive(Default)]
struct Fields(Vec<(String, Value)>);

impl Fields {
    fn add(&mut self, field: &Field, value: Value) {
        self.0.push((field.name().to_string(), value));
    }

    fn take(&mut self, name: &str) -> Option<Value> {
        let index = self.0.iter().position(|(key, _)| key == name)?;
        Some(self.0.remove(index).1)
    }

    fn take_string(&mut self, name: &str) -> Option<String> {
        match self.take(name)? {
            Value::String(text) => Some(text),
            other => Some(other.to_string()),
        }
    }

    /// Replace the field `python_fields`, a JSON object from Python, with its
    /// entries.
    fn expand_python_fields(&mut self) {
        let Some(text) = self.take_string("python_fields") else {
            return;
        };
        match serde_json::from_str::<InOrder>(&text) {
            Ok(entries) => self.0.extend(entries.0),
            Err(_) => self
                .0
                .push(("python_fields".to_string(), Value::String(text))),
        }
    }

    fn set(&mut self, name: &str, value: Value) {
        match self.0.iter_mut().find(|(key, _)| key == name) {
            Some(entry) => entry.1 = value,
            None => self.0.push((name.to_string(), value)),
        }
    }
}

/// A JSON object's entries in the order they were written. (`serde_json`'s
/// own `Map` sorts them.)
struct InOrder(Vec<(String, Value)>);

impl<'de> serde::Deserialize<'de> for InOrder {
    fn deserialize<D: serde::Deserializer<'de>>(
        deserializer: D,
    ) -> std::result::Result<Self, D::Error> {
        struct Entries;

        impl<'de> serde::de::Visitor<'de> for Entries {
            type Value = InOrder;

            fn expecting(&self, formatter: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
                formatter.write_str("a JSON object")
            }

            fn visit_map<A: serde::de::MapAccess<'de>>(
                self,
                mut map: A,
            ) -> std::result::Result<InOrder, A::Error> {
                let mut entries = Vec::new();
                while let Some(entry) = map.next_entry::<String, Value>()? {
                    entries.push(entry);
                }
                Ok(InOrder(entries))
            }
        }

        deserializer.deserialize_map(Entries)
    }
}

fn float(value: f64) -> Value {
    Number::from_f64(value).map_or(Value::Null, Value::Number)
}

impl Visit for Fields {
    fn record_f64(&mut self, field: &Field, value: f64) {
        self.add(field, float(value));
    }

    fn record_i64(&mut self, field: &Field, value: i64) {
        self.add(field, value.into());
    }

    fn record_u64(&mut self, field: &Field, value: u64) {
        self.add(field, value.into());
    }

    fn record_bool(&mut self, field: &Field, value: bool) {
        self.add(field, value.into());
    }

    fn record_str(&mut self, field: &Field, value: &str) {
        self.add(field, value.into());
    }

    fn record_error(&mut self, field: &Field, value: &(dyn std::error::Error + 'static)) {
        self.add(field, value.to_string().into());
    }

    fn record_debug(&mut self, field: &Field, value: &dyn std::fmt::Debug) {
        self.add(field, format!("{value:?}").into());
    }

    fn record_value(&mut self, field: &Field, value: valuable::Value<'_>) {
        self.add(field, from_valuable(value));
    }
}

/// Turn a `valuable` value into JSON: lists become arrays, and maps and
/// structs become objects.
fn from_valuable(value: valuable::Value<'_>) -> Value {
    use valuable::Value as V;
    match value {
        V::Bool(value) => value.into(),
        V::Char(value) => value.to_string().into(),
        V::F32(value) => float(f64::from(value)),
        V::F64(value) => float(value),
        V::I8(value) => value.into(),
        V::I16(value) => value.into(),
        V::I32(value) => value.into(),
        V::I64(value) => value.into(),
        V::Isize(value) => value.into(),
        V::U8(value) => value.into(),
        V::U16(value) => value.into(),
        V::U32(value) => value.into(),
        V::U64(value) => value.into(),
        V::Usize(value) => value.into(),
        V::String(value) => value.into(),
        V::Unit => Value::Null,
        V::Listable(list) => {
            let mut items = Collector::default();
            list.visit(&mut items);
            Value::Array(items.list)
        }
        V::Tuplable(tuple) => {
            let mut items = Collector::default();
            tuple.visit(&mut items);
            Value::Array(items.list)
        }
        V::Mappable(map) => {
            let mut entries = Collector::default();
            map.visit(&mut entries);
            Value::Object(entries.map)
        }
        V::Structable(record) => {
            let mut entries = Collector::default();
            record.visit(&mut entries);
            if entries.map.is_empty() {
                Value::Array(entries.list)
            } else {
                Value::Object(entries.map)
            }
        }
        other => format!("{other:?}").into(),
    }
}

#[derive(Default)]
struct Collector {
    list: Vec<Value>,
    map: Map<String, Value>,
}

impl valuable::Visit for Collector {
    fn visit_value(&mut self, value: valuable::Value<'_>) {
        self.list.push(from_valuable(value));
    }

    fn visit_named_fields(&mut self, named_values: &valuable::NamedValues<'_>) {
        for (field, value) in named_values {
            self.map
                .insert(field.name().to_string(), from_valuable(*value));
        }
    }

    fn visit_unnamed_fields(&mut self, values: &[valuable::Value<'_>]) {
        self.list
            .extend(values.iter().map(|value| from_valuable(*value)));
    }

    fn visit_primitive_slice(&mut self, slice: valuable::Slice<'_>) {
        self.list.extend(slice.iter().map(from_valuable));
    }

    fn visit_entry(&mut self, key: valuable::Value<'_>, value: valuable::Value<'_>) {
        let key = match from_valuable(key) {
            Value::String(text) => text,
            other => other.to_string(),
        };
        self.map.insert(key, from_valuable(value));
    }
}

// The layer.

/// What the layer keeps for each open span.
struct SpanData {
    /// Unique in this process. (`tracing` reuses its own span ids.)
    id: u64,
    name: String,
    fields: Fields,
    start: Instant,
}

static NEXT_SPAN: AtomicU64 = AtomicU64::new(1);

/// The `tracing` layer that writes the stream.
pub struct StreamLayer;

fn source_of(metadata: &tracing::Metadata<'_>) -> &'static str {
    if metadata.target() == PYTHON_TARGET {
        "python"
    } else {
        "rust"
    }
}

/// The fields of a `span opened` or `span closed` event.
fn span_fields(
    data: &SpanData,
    parent_id: Option<u64>,
    elapsed_ms: Option<f64>,
) -> Vec<(String, Value)> {
    let mut fields = vec![("span".to_string(), Value::String(data.name.clone()))];
    if let Some(parent_id) = parent_id {
        fields.push(("parent_id".to_string(), parent_id.into()));
    }
    if let Some(elapsed_ms) = elapsed_ms {
        fields.push(("elapsed_ms".to_string(), float(elapsed_ms)));
    }
    fields.extend(
        data.fields
            .0
            .iter()
            .filter(|(key, _)| key != "run_id")
            .cloned(),
    );
    fields
}

impl<S> Layer<S> for StreamLayer
where
    S: Subscriber + for<'a> LookupSpan<'a>,
{
    fn on_new_span(&self, attributes: &Attributes<'_>, id: &Id, context: Context<'_, S>) {
        let mut fields = Fields::default();
        attributes.record(&mut fields);
        let metadata = attributes.metadata();
        let name = if metadata.target() == PYTHON_TARGET {
            fields.expand_python_fields();
            fields.take_string("span_name").unwrap_or_default()
        } else {
            metadata.name().to_string()
        };
        let Some(span) = context.span(id) else {
            return;
        };
        let data = SpanData {
            id: NEXT_SPAN.fetch_add(1, Ordering::Relaxed),
            name,
            fields,
            start: Instant::now(),
        };
        let place = describe(span.parent().map(|parent| parent.scope()));
        let run_id = match data.fields.0.iter().find(|(key, _)| key == "run_id") {
            Some((_, Value::String(id))) => Some(id.clone()),
            _ => place.run_id,
        };
        let line = Severity::of(metadata.level()).map(|severity| Line {
            severity,
            source: source_of(metadata),
            run_id,
            spans: place.names,
            span_id: Some(data.id),
            event: "span opened".to_string(),
            fields: span_fields(&data, place.innermost, None),
        });
        span.extensions_mut().insert(data);
        if let Some(line) = line {
            write(&line);
        }
    }

    fn on_record(&self, id: &Id, values: &Record<'_>, context: Context<'_, S>) {
        let mut recorded = Fields::default();
        values.record(&mut recorded);
        if let Some(span) = context.span(id)
            && let Some(data) = span.extensions_mut().get_mut::<SpanData>()
        {
            for (name, value) in recorded.0 {
                data.fields.set(&name, value);
            }
        }
    }

    fn on_event(&self, event: &Event<'_>, context: Context<'_, S>) {
        let metadata = event.metadata();
        let Some(severity) = Severity::of(metadata.level()) else {
            return;
        };
        let mut fields = Fields::default();
        event.record(&mut fields);
        let name = if metadata.target() == PYTHON_TARGET {
            let name = fields.take_string("python_event").unwrap_or_default();
            fields.take("message");
            fields.expand_python_fields();
            name
        } else {
            fields.take_string("message").unwrap_or_default()
        };
        let place = describe(context.event_scope(event));
        write(&Line {
            severity,
            source: source_of(metadata),
            run_id: place.run_id,
            spans: place.names,
            span_id: place.innermost,
            event: name,
            fields: fields.0,
        });
    }

    fn on_close(&self, id: Id, context: Context<'_, S>) {
        let Some(span) = context.span(&id) else {
            return;
        };
        let Some(severity) = Severity::of(span.metadata().level()) else {
            return;
        };
        let place = describe(span.parent().map(|parent| parent.scope()));
        let run_id = describe(Some(span.scope())).run_id;
        let extensions = span.extensions();
        let Some(data) = extensions.get::<SpanData>() else {
            return;
        };
        let elapsed_ms = data.start.elapsed().as_secs_f64() * 1000.0;
        write(&Line {
            severity,
            source: source_of(span.metadata()),
            run_id,
            spans: place.names,
            span_id: Some(data.id),
            event: "span closed".to_string(),
            fields: span_fields(data, place.innermost, Some(elapsed_ms)),
        });
    }
}

/// Where something happened: the names of the spans around it, outermost
/// first, the id of the innermost one, and the calculation they're part of.
struct Place {
    names: Vec<String>,
    innermost: Option<u64>,
    run_id: Option<String>,
}

fn describe<S>(scope: Option<Scope<'_, S>>) -> Place
where
    S: for<'a> LookupSpan<'a>,
{
    let mut place = Place {
        names: Vec::new(),
        innermost: None,
        run_id: None,
    };
    for span in scope.into_iter().flat_map(|scope| scope.from_root()) {
        let extensions = span.extensions();
        let Some(data) = extensions.get::<SpanData>() else {
            continue;
        };
        if let Some((_, Value::String(id))) = data.fields.0.iter().find(|(key, _)| key == "run_id")
        {
            place.run_id = Some(id.clone());
        }
        place.names.push(data.name.clone());
        place.innermost = Some(data.id);
    }
    place
}

// Writing lines.

struct Line {
    severity: Severity,
    source: &'static str,
    run_id: Option<String>,
    spans: Vec<String>,
    /// For `span opened` and `span closed`, the span itself. For other
    /// events, the innermost span around them.
    span_id: Option<u64>,
    event: String,
    fields: Vec<(String, Value)>,
}

fn now() -> String {
    let mut text = String::new();
    let _ = tracing_subscriber::fmt::time::SystemTime.format_time(&mut Writer::new(&mut text));
    text
}

fn quoted(text: &str) -> String {
    Value::String(text.to_string()).to_string()
}

impl Line {
    fn json(&self, time: &str) -> String {
        let mut text = format!(
            "{{\"time\":{},\"level\":{},\"source\":{}",
            quoted(time),
            quoted(self.severity.name()),
            quoted(self.source)
        );
        if let Some(run_id) = &self.run_id {
            text += &format!(",\"run_id\":{}", quoted(run_id));
        }
        let spans: Vec<Value> = self.spans.iter().cloned().map(Value::String).collect();
        text += &format!(",\"spans\":{}", Value::Array(spans));
        if let Some(span_id) = self.span_id {
            text += &format!(",\"span_id\":{span_id}");
        }
        text += &format!(",\"event\":{}", quoted(&self.event));
        // A JSON object can't have a key twice, so a field named like an
        // earlier key gets "_field" added.
        let mut used: Vec<String> = FIXED_KEYS.iter().map(|key| key.to_string()).collect();
        for (key, value) in &self.fields {
            let mut key = key.clone();
            while used.contains(&key) {
                key += "_field";
            }
            text += &format!(",{}:{}", quoted(&key), value);
            used.push(key);
        }
        text + "}"
    }

    /// A short line for a person: time, level, event, then key=value.
    fn text(&self, time: &str) -> String {
        let clock = time.get(11..19).unwrap_or(time);
        let mut text = format!("{clock} {:<7} {}", self.severity.name(), self.event);
        for (key, value) in &self.fields {
            if key == "parent_id" {
                continue;
            }
            let shown = match value {
                Value::String(text) => text.clone(),
                Value::Number(number) if number.is_f64() => {
                    short_float(number.as_f64().unwrap_or(f64::NAN))
                }
                Value::Array(items) if items.len() > TEXT_ARRAY_LIMIT => {
                    format!("[{} values]", items.len())
                }
                other => other.to_string(),
            };
            text += &format!(" {key}={shown}");
        }
        text
    }
}

/// A float to about ten significant digits, for a person to read.
fn short_float(value: f64) -> String {
    let magnitude = value.abs();
    if value == 0.0 || (1e-4..1e7).contains(&magnitude) {
        let rounded: f64 = format!("{value:.9e}").parse().unwrap_or(value);
        rounded.to_string()
    } else {
        format!("{value:.3e}")
    }
}

fn write(line: &Line) {
    let time = now();
    let json = line.json(&time);
    let mut state = state();
    let mut has_file = false;
    for sink in &mut state.sinks {
        let wanted = match (&sink.run_id, &line.run_id) {
            (None, _) => true,
            (Some(wanted), Some(actual)) => wanted == actual,
            (Some(_), None) => false,
        };
        match &mut sink.target {
            Target::File(file) => {
                has_file = true;
                if wanted {
                    // A line that can't be written is lost; the calculation
                    // goes on.
                    let _ = writeln!(file, "{json}");
                }
            }
            Target::Memory(lines) => {
                if wanted {
                    lines.push(json.clone());
                }
            }
        }
    }
    if line.severity < Severity::Info {
        return;
    }
    let shown = match (state.stderr, has_file) {
        (StderrMode::Off, _) => None,
        (StderrMode::Json, _) | (StderrMode::Auto, false) => Some(json),
        // The readable lines show each span once, when it closes.
        (StderrMode::Text, _) | (StderrMode::Auto, true) => {
            (line.event != "span opened").then(|| line.text(&time))
        }
    };
    drop(state);
    if let Some(text) = shown {
        let _ = writeln!(std::io::stderr().lock(), "{text}");
    }
}
