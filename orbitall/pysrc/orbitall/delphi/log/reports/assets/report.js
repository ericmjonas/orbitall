// Draw every chart on the page with plotly.js, in the page's own colours.
// The figures' numbers and titles come from Python, as JSON on each element.
function drawCharts(root) {
  if (!window.Plotly) return;
  const style = getComputedStyle(document.documentElement);
  const token = (name) => style.getPropertyValue(name).trim();
  const series = [1, 2, 3, 4].map((slot) => token(`--series-${slot}`));
  for (const element of root.querySelectorAll("figure.chart")) {
    const figure = JSON.parse(element.dataset.figure);
    const plot = element.querySelector(".plot");
    const data = figure.data.map((trace, index) => {
      // A series can name one of the page's colours; the rest take the
      // palette's slots in order.
      const named = trace.meta && trace.meta.color;
      const color = named ? token(`--${named}`) : series[index % series.length];
      return trace.type === "bar"
        ? { ...trace, marker: { color, line: { color: token("--surface"), width: 2 } } }
        : { ...trace, line: { color, width: 2 }, marker: { color, size: 8 } };
    });
    const axis = {
      gridcolor: token("--line"),
      linecolor: token("--axis"),
      zerolinecolor: token("--axis"),
      tickfont: { color: token("--ink-2") },
    };
    const layout = {
      ...figure.layout,
      paper_bgcolor: "rgba(0,0,0,0)",
      plot_bgcolor: "rgba(0,0,0,0)",
      font: { family: token("--sans"), color: token("--ink"), size: 13 },
      margin: { t: 16, r: 16, b: 56, l: 72 },
      legend: { orientation: "h", y: 1.12, x: 0 },
      xaxis: { ...figure.layout.xaxis, ...axis },
      yaxis: { ...figure.layout.yaxis, ...axis },
    };
    Plotly.react(plot, data, layout, { displayModeBar: false, responsive: true });
  }
}
window.addEventListener("load", () => drawCharts(document));
