"""The terminal app: a stream file to browse, live or afterwards.

On the left, the tree of spans with their timings, to open and close. On the
right, the run's summary, the SCF steps, and the messages, with scrollback, a
level switch and a text filter. It follows the file as it grows.

It draws the same sections as the other renderers (see `sections`). It needs
the `textual` package, which only this module imports.
"""

import math

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import (
    DataTable,
    Footer,
    Header,
    Input,
    RichLog,
    Sparkline,
    Static,
    Tree,
)

from orbitall.delphi.log.reports import sections as report
from orbitall.delphi.log.reports import source, state

# The input fields the summary has room for.
SUMMARY_INPUT = ("Molecule", "Charge", "Multiplicity", "Method", "Basis")
LEVEL_STYLE = {
    "debug": "dim",
    "info": "",
    "warning": "bold yellow",
    "error": "bold red",
}


class StreamApp(App):
    """Shows one stream file."""

    TITLE = "Delphi"
    CSS = """
    #spans { width: 44; border: round $primary; }
    #right { width: 1fr; }
    #summary { height: auto; max-height: 13; border: round $primary; padding: 0 1; }
    #steps { height: 1fr; min-height: 6; border: round $primary; }
    #convergence { height: 3; margin: 0 1; }
    #messages { height: 1fr; min-height: 5; border: round $primary; }
    #filter { display: none; height: 3; }
    #filter.shown { display: block; }
    """
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("f", "toggle_follow", "Follow"),
        ("e", "expand_all", "Expand all"),
        ("c", "collapse_all", "Collapse"),
        ("d", "toggle_debug", "Debug"),
        ("slash", "filter", "Filter"),
        ("r", "next_run", "Next run"),
    ]

    def __init__(self, path, *, follow=True, interval=0.1):
        super().__init__()
        self.path = path
        self.following = follow
        self.interval = interval
        self.follower = source.Follower(path)
        self.session = state.Session()
        self.selected = 0  # which group is shown
        self.show_debug = False
        self.filter_text = ""
        self.drawn_group = None
        self.drawn_tree = None
        self.drawn_messages = None

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal():
            tree = Tree("spans", id="spans")
            tree.show_root = False
            tree.border_title = "Spans"
            yield tree
            with Vertical(id="right"):
                summary = Static(id="summary")
                summary.border_title = "Run"
                yield summary
                steps = DataTable(id="steps", zebra_stripes=True, cursor_type="row")
                steps.border_title = "SCF iterations"
                yield steps
                yield Sparkline([], id="convergence")
                messages = RichLog(
                    id="messages", wrap=True, highlight=False, markup=False
                )
                messages.border_title = "Messages"
                yield messages
                yield Input(placeholder="show messages that contain...", id="filter")
        yield Footer()

    def on_mount(self):
        self.read_stream()
        self.set_interval(self.interval, self.tick)

    # Reading the stream.

    def tick(self):
        if self.following:
            self.read_stream()

    def read_stream(self):
        events = self.follower.poll()
        if events or self.drawn_group is None:
            self.session.apply_all(events)
            self.draw()

    # Drawing.

    def groups(self):
        return report.build(self.session)

    def draw(self):
        groups = self.groups()
        if not groups:
            self.sub_title = f"waiting for {self.path}"
            self.drawn_group = ""
            return
        self.selected = min(self.selected, len(groups) - 1)
        group = groups[self.selected]
        if group.key != self.drawn_group:
            # A different run: start its table and messages again.
            self.query_one("#steps", DataTable).clear(columns=True)
            self.drawn_tree = None
            self.drawn_messages = None
            self.drawn_group = group.key
        by_key = {section.key: section for section in group.sections}
        position = f"  [{self.selected + 1}/{len(groups)}]" if len(groups) > 1 else ""
        status = f"  ({group.status})" if group.status else ""
        self.sub_title = f"{group.title}{status}{position}"
        self.draw_summary(by_key)
        self.draw_steps(by_key.get("scf"))
        self.draw_tree(by_key.get("timings"))
        self.draw_messages(group)

    def draw_summary(self, by_key):
        lines = []
        for key, wanted in (("input", SUMMARY_INPUT), ("result", None)):
            section = by_key.get(key)
            for block in [] if section is None else section.blocks:
                if isinstance(block, report.Fields):
                    lines += [
                        f"{label}: {value.strip()}"
                        for label, value in block.items
                        if wanted is None or label in wanted
                    ]
        if not lines and "run" in by_key:
            fields = by_key["run"].blocks[0]
            lines = [f"{label}: {value}" for label, value in fields.items]
        self.query_one("#summary", Static).update("\n".join(lines))

    def draw_steps(self, section):
        table = self.query_one("#steps", DataTable)
        spark = self.query_one("#convergence", Sparkline)
        if section is None or not section.blocks:
            spark.display = False
            return
        tables = [b for b in section.blocks if isinstance(b, report.Table)]
        if not tables:
            spark.display = False
            return
        [block] = tables
        [chart] = [b for b in section.blocks if isinstance(b, report.Chart)]
        if not table.columns:
            table.add_columns(*block.columns)
        for row in block.rows[table.row_count :]:
            table.add_row(*row)
        if self.following and block.rows:
            table.move_cursor(row=table.row_count - 1)
        # The error on a log scale, as heights above the smallest.
        errors = [math.log10(value) for value in chart.series[1].y if value > 0]
        spark.data = [value - min(errors) for value in errors]
        spark.display = len(errors) > 1  # one step has no trend to show

    def draw_tree(self, section):
        tree = self.query_one("#spans", Tree)
        nodes = [] if section is None or not section.blocks else section.blocks[0].nodes

        def signature(node):
            return (
                node.label,
                node.value,
                [signature(child) for child in node.children],
            )

        drawn = [signature(node) for node in nodes]
        if drawn == self.drawn_tree:
            return
        self.drawn_tree = drawn
        # Keep what the reader opened or closed.
        expanded = {}

        def remember(tree_node):
            for child in tree_node.children:
                expanded[child.data] = child.is_expanded
                remember(child)

        remember(tree.root)
        tree.clear()

        def add(parent, node, path):
            key = f"{path}/{node.label}"
            mark = "● " if node.running else ""
            label = f"{mark}{node.label}  {node.value}"
            if not node.children:
                parent.add_leaf(label, data=key)
                return
            by_default = not all(child.minor for child in node.children)
            branch = parent.add(label, data=key, expand=expanded.get(key, by_default))
            for child in node.children:
                add(branch, child, key)

        for node in nodes:
            add(tree.root, node, "")

    def message_lines(self, group):
        least = "debug" if self.show_debug else "info"
        if group.run is None:
            lines = report.message_lines(self.session.messages, least)
        else:
            lines = report.message_lines(group.run.messages, least)
        wanted = self.filter_text.lower()
        return [line for line in lines if wanted in line.text.lower()]

    def draw_messages(self, group):
        log = self.query_one("#messages", RichLog)
        lines = self.message_lines(group)
        key = (self.show_debug, self.filter_text)
        if self.drawn_messages is None or self.drawn_messages[0] != key:
            log.clear()
            written = 0
        else:
            written = self.drawn_messages[1]
        from rich.text import Text

        for line in lines[written:]:
            text = Text(f"{line.time}  {line.level:<7}  {line.text}")
            text.stylize(LEVEL_STYLE.get(line.level, ""))
            log.write(text)
        self.drawn_messages = (key, len(lines))
        shown = "debug and up" if self.show_debug else "info and up"
        extra = f', containing "{self.filter_text}"' if self.filter_text else ""
        log.border_title = f"Messages ({shown}{extra})"

    # Keys.

    def action_toggle_follow(self):
        self.following = not self.following
        self.notify("Following the file" if self.following else "Paused")
        if self.following:
            self.read_stream()

    def action_expand_all(self):
        self.query_one("#spans", Tree).root.expand_all()

    def action_collapse_all(self):
        for child in self.query_one("#spans", Tree).root.children:
            child.collapse_all()

    def action_toggle_debug(self):
        self.show_debug = not self.show_debug
        self.draw()

    def action_next_run(self):
        groups = self.groups()
        if groups:
            self.selected = (self.selected + 1) % len(groups)
            self.draw()

    def action_filter(self):
        box = self.query_one("#filter", Input)
        box.add_class("shown")
        box.focus()

    def on_input_submitted(self, event):
        self.filter_text = event.value
        box = self.query_one("#filter", Input)
        if not event.value:
            box.remove_class("shown")
        self.query_one("#messages", RichLog).focus()
        self.draw()


def tui(path, *, follow=True):
    """Open the terminal app on a stream file. Returns when it's closed."""
    StreamApp(path, follow=follow).run()
