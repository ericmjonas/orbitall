"""Command line for abinitest."""

import click

from orbitall.abinitest import evaluate as evaluation
from orbitall.abinitest.synthdata import cli as synthdata


@click.group()
def main():
    """Evaluate methods against benchmarks.

    The files are described in orbitall/docs/ABINITEST.md.
    """


@main.command()
@click.option(
    "--root",
    default="data",
    show_default=True,
    envvar="ABINITEST_ROOT",
    help="Where the files are: a folder, or a URL such as s3://bucket/prefix.",
)
@click.option(
    "--methods",
    default="methods.yaml",
    show_default=True,
    envvar="ABINITEST_METHODS",
    help="The file that says which kinds of benchmark each method is evaluated as.",
)
def evaluate(root, methods):
    """Set every prediction against every benchmark it can answer.

    It makes every evaluation again each time, and removes evaluation files
    that no longer have a benchmark and a prediction behind them.
    """
    evaluation.run(root, methods, say=click.echo)


main.add_command(synthdata.main, "synthdata")


if __name__ == "__main__":
    main()
