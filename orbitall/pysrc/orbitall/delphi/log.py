"""Logging for Delphi.

Delphi never writes to standard output. Its Python code logs through structlog,
and its Rust code logs through `tracing`, whose events are passed on to
structlog, so everything comes out in one place.

structlog's own default is to print to standard output. So if nothing has
configured structlog when `orbitall.delphi` is imported, we point it at
standard error. To send the log somewhere else, configure structlog yourself,
before or after importing Delphi.
"""

import sys

import structlog

LOGGER_NAME = "orbitall.delphi"


def get_logger():
    """Return Delphi's logger."""
    return structlog.get_logger(LOGGER_NAME)


def configure_default():
    """Send structlog's output to standard error, unless it's already configured."""
    if not structlog.is_configured():
        structlog.configure(
            logger_factory=structlog.PrintLoggerFactory(file=sys.stderr)
        )
