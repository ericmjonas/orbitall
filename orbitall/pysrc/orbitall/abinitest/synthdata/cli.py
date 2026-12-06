"""Command line for writing simulated abinitest data."""

import click

from orbitall.abinitest.synthdata import generate


@click.command()
@click.option(
    "--root",
    default="data",
    show_default=True,
    envvar="ABINITEST_ROOT",
    help="Where the files go: a folder, or a URL such as s3://bucket/prefix.",
)
@click.option("--seed", default=0, show_default=True, help="For the random numbers.")
def main(root, seed):
    """Write simulated examples of every kind of abinitest file.

    Everything it writes is simulated: nothing is a real calculation. It writes
    datasets, benchmarks and predictions; `abinitest evaluate` then makes the
    evaluations.

    To write to S3, s3fs must be installed, and it finds your AWS credentials
    the way other AWS tools do.
    """
    written = generate.write_all(root, seed)
    click.echo(f"Wrote {len(written)} simulated files under {root}:")
    for path in written:
        click.echo(f"  {path[len(root.rstrip('/')) + 1 :]}")


if __name__ == "__main__":
    main()
