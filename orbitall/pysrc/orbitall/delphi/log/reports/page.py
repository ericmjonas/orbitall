"""The HTML renderer: one page, used live and saved.

`parts(session)` draws every section as a piece of HTML with its own id.
`page(session)` puts them in a page. The static report is that page, saved.
The live server sends the same parts again as they change, so the browser
needs no logic of its own.

Charts are plotly.js figures. Python makes each figure's data and layout
(`figure`), and a short script in the page draws them in the page's colours.
plotly.js comes from a CDN, pinned to the same build as the project log, so
charts need a network connection; every chart's numbers are also in a table.
The page is always light, whatever the browser's theme.
"""

import html
import json
from importlib import resources

from orbitall.delphi.log.reports import sections as report
from orbitall.delphi.log.reports import state

# The same build as log/_quarto.yml. To update it, see the note there.
PLOTLY = (
    '<script defer src="https://cdn.jsdelivr.net/npm/plotly.js-dist-min@4.3.1/plotly.min.js" '
    'integrity="sha384-2dY9TdhIWbG8s33TJPPNN2Yo8Bn2ix8Ju4MmH3wjMYGsISIpKhitUz5QB1NO15i4" '
    'crossorigin="anonymous"></script>'
)


def asset(name):
    return resources.files(__package__).joinpath("assets", name).read_text("utf-8")


def escape(text):
    return html.escape(str(text), quote=True)


# Blocks.


def fields_html(block):
    rows = "".join(
        f"<dt>{escape(label)}</dt><dd>{escape(value.strip())}</dd>"
        for label, value in block.items
    )
    return f'<dl class="fields">{rows}</dl>'


def progress_html(block):
    rows = "".join(
        f"<dt>{escape(label)}</dt><dd>{escape('running' if took is None else took)}</dd>"
        for label, took in block.items
    )
    return f'<dl class="fields">{rows}</dl>'


def table_html(block):
    def cells(tag, row):
        return "".join(
            f"<{tag}{' class="num"' if numeric else ''}>{escape(cell)}</{tag}>"
            for cell, numeric in zip(row, block.numeric)
        )

    head = f"<thead><tr>{cells('th', block.columns)}</tr></thead>"
    body = "".join(f"<tr>{cells('td', row)}</tr>" for row in block.rows)
    return f'<div class="scroll"><table>{head}<tbody>{body}</tbody></table></div>'


def tree_html(block):
    def node_html(node, path):
        classes = " ".join(
            name
            for name, on in (("running", node.running), ("minor", node.minor))
            if on
        )
        line = (
            f'<span class="label">{escape(node.label)}</span>'
            f'<span class="value">{escape(node.value)}</span>'
        )
        if not node.children:
            return f'<div class="leaf {classes}">{line}</div>'
        key = f"{path}/{node.label}"
        # Open, unless everything inside is a debug-level detail.
        is_open = "" if all(child.minor for child in node.children) else " open"
        inside = "".join(node_html(child, key) for child in node.children)
        return (
            f'<details data-key="{escape(key)}"{is_open}>'
            f'<summary class="{classes}">{line}</summary>{inside}</details>'
        )

    return f'<div class="tree">{"".join(node_html(node, "") for node in block.nodes)}</div>'


def messages_html(block):
    rows = "".join(
        f'<tr class="{escape(item.level)}"><td>{escape(item.time)}</td>'
        f'<td class="level">{escape(item.level)}</td>'
        f'<td class="text">{escape(item.text)}</td></tr>'
        for item in block.items
    )
    return f'<div class="scroll"><table class="messages"><tbody>{rows}</tbody></table></div>'


def figure(chart):
    """A chart as a plotly.js figure: its data and layout, without colours."""
    if chart.kind == "bar":
        data = [
            {
                "type": "bar",
                "name": series.name,
                "x": series.x,
                "y": series.y,
                "hovertemplate": (
                    f"%{{fullData.name}}: %{{y:.3g}} {chart.unit}<extra></extra>"
                    if chart.stacked
                    else f"%{{x}}: %{{y:.3g}} {chart.unit}<extra></extra>"
                ),
                # The page's script reads this to choose the colour.
                **({} if series.color is None else {"meta": {"color": series.color}}),
            }
            for series in chart.series
        ]
    else:
        data = [
            {
                "type": "scatter",
                "mode": "lines+markers",
                "name": series.name,
                "x": series.x,
                "y": series.y,
                "hovertemplate": "%{y:.3e}",
            }
            for series in chart.series
        ]
    layout = {
        "xaxis": {"title": {"text": chart.x_label}},
        "yaxis": {"title": {"text": chart.y_label}},
        "showlegend": len(chart.series) > 1,
        "hovermode": "x unified" if chart.kind == "line" else "closest",
    }
    if chart.kind == "bar":
        layout["bargap"] = 0.3 if chart.stacked else 0.5
    if chart.stacked:
        layout["barmode"] = "stack"
        layout["hovermode"] = "x unified"
        layout["xaxis"]["dtick"] = max(1, len(chart.series[0].x) // 12)
    if chart.log_y:
        layout["yaxis"]["type"] = "log"
        layout["yaxis"]["exponentformat"] = "power"
    if chart.kind == "line":
        layout["xaxis"]["dtick"] = max(1, len(chart.series[0].x) // 12)
    return {"data": data, "layout": layout}


def chart_html(chart):
    spec = json.dumps(figure(chart))
    names = ", ".join(series.name for series in chart.series)
    label = f"{chart.title}: {names} against {chart.x_label.lower()}"
    return (
        f'<figure class="chart" data-figure="{escape(spec)}">'
        f"<figcaption>{escape(chart.title)}</figcaption>"
        f'<div class="plot" role="img" aria-label="{escape(label)}"></div></figure>'
    )


def block_html(block):
    if isinstance(block, report.Fields):
        return fields_html(block)
    if isinstance(block, report.Progress):
        return progress_html(block)
    if isinstance(block, report.Table):
        return table_html(block)
    if isinstance(block, report.Tree):
        return tree_html(block)
    if isinstance(block, report.Messages):
        return messages_html(block)
    return chart_html(block)


# Parts and the page.


def group_head_html(group):
    status = ""
    if group.status:
        css_class = group.status.replace(" ", "-")
        status = f'<span class="status {css_class}">{escape(group.status)}</span>'
    run_id = ""
    if group.run is not None:
        run_id = f'<span class="run-id">run {escape(group.run.run_id)}</span>'
    return (
        f'<div class="group-head" id="{group.key}-head">'
        f"<h2>{escape(group.title)}</h2>{status}{run_id}</div>"
    )


def section_html(group, section):
    if section.blocks:
        inside = "".join(block_html(block) for block in section.blocks)
        body = f'<div class="blocks">{inside}</div>'
    else:
        body = '<p class="waiting">Not there yet.</p>'
    return (
        f'<section class="part" id="{group.key}-{section.key}">'
        f"<h3>{escape(section.title)}</h3>{body}</section>"
    )


def parts(session):
    """Every piece of the page, in order, as (id, HTML)."""
    pieces = []
    for group in report.build(session):
        pieces.append((f"{group.key}-head", group_head_html(group)))
        for section in group.sections:
            pieces.append((f"{group.key}-{section.key}", section_html(group, section)))
    return pieces


def title(session):
    if not session.runs:
        return "Delphi"
    names = [report.run_title(run).replace("  ", " ") for run in session.runs[:3]]
    more = "" if len(session.runs) <= 3 else f" and {len(session.runs) - 3} more"
    return "Delphi: " + ", ".join(names) + more


def page(session, *, source_name="", live=False):
    """The whole page. With `live`, it asks the server it came from for
    updates."""
    body = "".join(piece for _, piece in parts(session))
    scripts = f"<script>{asset('report.js')}</script>"
    status = ""
    if live:
        scripts += f"<script>{asset('live.js')}</script>"
        status = '<span id="live-status">Connecting</span>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title(session))}</title>
<style>{asset("report.css")}</style>
{PLOTLY}
</head>
<body>
<main>
<header class="page"><h1>Delphi</h1><span class="source">{escape(source_name)}</span>{status}</header>
<div id="report">{body}</div>
<footer>Made from a Delphi event stream by orbitall.delphi.log.reports.</footer>
</main>
{scripts}
</body>
</html>
"""


def html_report(path, out=None):
    """Write a stream file's static HTML report, and return where it went:
    `out`, or the stream's name with `.html`."""
    import os

    session = state.load(path)
    out = os.path.splitext(os.fspath(path))[0] + ".html" if out is None else out
    with open(out, "w", encoding="utf-8") as file:
        file.write(page(session, source_name=os.path.basename(os.fspath(path))))
    return out
