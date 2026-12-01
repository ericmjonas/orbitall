# OrbitAll log

The project's central log, a Quarto website. Edit the `.qmd` files, not the
generated `_site/`. To build or preview it, see [Log](../README.md#log) in the
root README.

## Research pages

A research area's markdown can be published here without copying it. The files
stay in `research/<slug>/`, and `log/research/<slug>` is a symlink to that
folder. To add an area:

1. From `log/research/`, run `ln -s ../../research/<slug> <slug>`. Use a
   relative link like this one, so it works in every checkout and on Linux.
2. In `_quarto.yml`, add `research/<slug>/` and `research/<slug>/README.md`
   under `render:`. Quarto doesn't look inside a symlinked folder unless it's
   listed there, and patterns such as `research/**/*.md` don't follow the link
   (tested with Quarto 1.11.9). It also skips `README.md` unless it's listed by
   name.
3. Link the area from `index.qmd` and the Research menu in `_quarto.yml`.

Every `.md` and `.qmd` file in the area then becomes a page, including files in
subfolders. Link between them with relative paths that end in `.md`; Quarto
turns these into links to the built pages. Links to files outside the area
(such as `../../orbitall/README.md`) work on GitHub but not on the site.

## Figures

Use [plotly.js](https://plotly.com/javascript/) for figures by default. Every
page loads it (see `include-in-header` in `_quarto.yml`), so don't load it
again. It comes from a CDN and is about 4.8 MB, so figures need an internet
connection unless the browser has already saved it.

Put the figure code in a `<script type="module">`, which waits for plotly.js to
load. A plain `<script>` would run too early. Give each figure its own `id`:

````markdown
@fig-decay shows the signal falling over time.

::: {#fig-decay}

```{=html}
<div id="plot-decay" style="height: 24rem" role="img"
     aria-label="Line chart: the signal falls from 1 to almost 0 over 5 seconds."></div>
<script type="module">
  // Example data: a calculated curve, not measurements.
  const time = Array.from({ length: 101 }, (unused, i) => i * 0.05);
  const signal = time.map((t) => Math.exp(-t));
  const font = { family: "Instrument Sans, Helvetica Neue, Arial, sans-serif", size: 14, color: "#141B26" };

  Plotly.newPlot(
    "plot-decay",
    [{
      x: time, y: signal, mode: "lines", line: { color: "#075A55", width: 2 },
      hovertemplate: "%{y:.3f}<extra></extra>",
    }],
    {
      font,
      hovermode: "x unified",
      margin: { t: 16, r: 16, b: 56, l: 64 },
      xaxis: { title: { text: "Time (s)" }, hoverformat: ".2f", gridcolor: "#DDE2E9" },
      yaxis: { title: { text: "Signal (relative to start)" }, rangemode: "tozero", gridcolor: "#DDE2E9" },
    },
    { responsive: true, displaylogo: false },
  );
</script>
```

Example: exponential decay, calculated from $e^{-t}$.

:::
````

Use real data, and label example or simulated data clearly. Label axes with
units, use one y-axis per plot, and don't rely on color alone to tell data
apart. Describe the main result in the `aria-label`, and include a table or a
link to the data when readers need exact values. Build the page and check the
figure in a browser.
