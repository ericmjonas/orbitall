"""Checks that the reorgo package is installed and importable."""

import reorgo


def test_version():
    assert reorgo.__version__ == "0.1.0"
