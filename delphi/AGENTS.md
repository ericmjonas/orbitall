# Delphi

Delphi's code is in `orbitall/src/delphi/` (Rust) and
`orbitall/pysrc/orbitall/delphi/` (Python). This folder holds its examples,
data and scripts. Its design notes are in `research/delphi-NN/`.

When you add or change a method, a step of a calculation, or a result:

- **Emit it into the event stream.** Every step is a span, and every result is
  an event with fields, from both the Rust driver and the Python loop. They
  must emit the same events with the same fields; a test checks this. Never
  print results, and never write to standard output from library or Rust code.
- **Define a record once** in `orbitall/pysrc/orbitall/delphi/log/records.py`
  if a reader needs the event, and parse it in `log/reports/state.py`.
- **Report it.** Add or extend a section in `log/reports/sections.py`, so all
  four renderers (text, terminal app, web page, HTML report) show it. Don't
  add content to one renderer only.
- **Test it.** Add a recorded stream to `orbitall/tests/py/delphi/streams/`
  with `make_streams.py`, look at the new text output it writes, and check the
  section's values against the state.
- **Compare with PySCF.** New numbers need a reference in
  `delphi/data/reference/` and a test against it.

How the stream and the renderers work is in
`research/delphi-02/README.md`.
