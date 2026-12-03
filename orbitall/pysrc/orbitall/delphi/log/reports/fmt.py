"""How numbers, times and names are written, the same in every renderer."""

from datetime import datetime

HARTREE_TO_EV = 27.211386245988  # CODATA 2018


def energy(hartree):
    """An energy in Hartree, to ten decimal places."""
    return f"{hartree:.10f}"


def electron_volts(hartree):
    """An energy given in Hartree, written in eV."""
    return f"{hartree * HARTREE_TO_EV:.4f}"


def scientific(value):
    return f"{value:.3e}"


def duration(milliseconds):
    """A length of time, in the unit that suits its size."""
    if milliseconds < 1:
        return f"{milliseconds:.2f} ms"
    if milliseconds < 1000:
        return f"{milliseconds:.1f} ms"
    seconds = milliseconds / 1000
    if seconds < 60:
        return f"{seconds:.2f} s"
    minutes, seconds = divmod(round(seconds), 60)
    if minutes < 60:
        return f"{minutes} min {seconds} s"
    hours, minutes = divmod(minutes, 60)
    return f"{hours} h {minutes} min"


def clock(time):
    """A stream timestamp as a date and time: 2026-12-03 17:17:18 UTC."""
    if len(time) < 19:
        return time
    return f"{time[:10]} {time[11:19]} UTC"


def seconds_between(earlier, later):
    """The seconds from one stream timestamp to another, or None if either
    isn't a timestamp."""
    if not (isinstance(earlier, str) and isinstance(later, str)):
        return None
    try:
        start = datetime.fromisoformat(earlier)
        end = datetime.fromisoformat(later)
    except ValueError:
        return None
    return (end - start).total_seconds()


def seconds(value):
    """A number of seconds, to the millisecond. Empty if there is none."""
    return "" if value is None else f"{value:.3f}"


def time_of_day(time):
    return time[11:19] if len(time) >= 19 else time


def formula(symbols):
    """A molecule's formula in Hill order: C, then H, then the rest by name.
    Without carbon, every element by name."""
    counts = {}
    for symbol in symbols:
        counts[symbol] = counts.get(symbol, 0) + 1
    order = sorted(counts)
    if "C" in counts:
        order = ["C"] + (["H"] if "H" in counts else [])
        order += sorted(symbol for symbol in counts if symbol not in ("C", "H"))
    return "".join(
        symbol + (str(counts[symbol]) if counts[symbol] > 1 else "") for symbol in order
    )


def value(item):
    """Any field value, short enough for one line."""
    if isinstance(item, bool) or item is None:
        return str(item).lower() if isinstance(item, bool) else "none"
    if isinstance(item, float):
        magnitude = abs(item)
        if item == 0 or 1e-4 <= magnitude < 1e7:
            return f"{item:.10g}"
        return f"{item:.3e}"
    if isinstance(item, list):
        if len(item) > 6:
            return f"[{len(item)} values]"
        return "[" + ", ".join(value(entry) for entry in item) + "]"
    if isinstance(item, dict):
        return (
            "{"
            + ", ".join(f"{key}={value(entry)}" for key, entry in item.items())
            + "}"
        )
    return str(item)


def message_text(event, fields):
    """An event and its fields on one line: `energy went up iteration=2`."""
    parts = [event] + [f"{key}={value(entry)}" for key, entry in fields.items()]
    return " ".join(parts)
