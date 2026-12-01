# OrbitAll log

The project's central log, a Quarto website. Edit the `.qmd` files, not the
generated `_site/`. To build or preview it, see [Log](../README.md#log) in the
root README.

## Figures

Use [plotly.js](https://plotly.com/javascript/) for figures by default. Every
page loads it through `plotly.html`, so don't load it again. It comes from a
CDN and is about 4.8 MB, so figures need an internet connection unless the
browser has already saved it.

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
