# Abinitest

Where we run [abinitest](../orbitall/docs/ABINITEST.md), which evaluates methods
(neural network potentials, quantum chemistry programs, our own DFT code)
against benchmarks. The code is the `orbitall.abinitest` package, in
`orbitall/pysrc/orbitall/abinitest/`. The data model, with every file and
column, is in [`orbitall/docs/ABINITEST.md`](../orbitall/docs/ABINITEST.md).

This folder holds:

- `methods.yaml`: which kinds of benchmark each method is evaluated as. Edit it
  when you add a method.
- `data/`: local data. Git ignores it.

**So far there is only simulated data.** No real benchmark has been loaded.

## Run it

Use the `orbitall` env, with the package
[built](../orbitall/README.md#build-and-test). Run these from this folder, so
that `data/` and `methods.yaml` are found:

```sh
abinitest synthdata    # write simulated datasets, benchmarks and predictions
abinitest evaluate     # write every evaluation, and remove stale ones
```

Everything `abinitest synthdata` writes is simulated: nothing is a real
calculation.

Both commands take `--root`, a folder or a URL, and `evaluate` takes
`--methods`. You can also set them with the `ABINITEST_ROOT` and
`ABINITEST_METHODS` environment variables.

## Use S3

Give a URL as the root:

```sh
abinitest synthdata --root s3://some-bucket/some/prefix
abinitest evaluate --root s3://some-bucket/some/prefix
```

It finds your AWS credentials the way other AWS tools do. The bucket must
exist already.

**This hasn't been tested against S3 yet.** The same code is tested on local
folders and on fsspec's in-memory filesystem.

## Read the evaluations

```python
from orbitall.abinitest import store

table = store.load_evaluations("data", "relative_energy")
```

That gives every evaluation of one kind as one pyarrow table. The root can be
an S3 URL here too.
