"""Turn a Google Doc into the LaTeX book's chapters.

The book is one tab of the doc, and each of its subtabs is a chapter. For the
command line, run `python -m orbitall.tools.gdoctex --help`. For how to write
in the doc, see convert.py and `docs/dftiaw2/README.md`.
"""

from orbitall.tools.gdoctex.book import Book, Chapter, convert_book, write_book
from orbitall.tools.gdoctex.convert import Converter, GdocError

__all__ = ["Book", "Chapter", "Converter", "GdocError", "convert_book", "write_book"]
