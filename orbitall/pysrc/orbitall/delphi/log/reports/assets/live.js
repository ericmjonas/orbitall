// Keep the page up to date while a calculation runs. The server sends the
// parts of the page that changed, already drawn as HTML; this swaps them in.
function applyUpdate(update) {
  const report = document.getElementById("report");
  let previous = null;
  for (const id of update.order) {
    let part = document.getElementById(id);
    if (id in update.html) {
      const holder = document.createElement("template");
      holder.innerHTML = update.html[id];
      const fresh = holder.content.firstElementChild;
      if (part) {
        // Keep what the reader opened or closed.
        for (const old of part.querySelectorAll("details[data-key]")) {
          const twin = fresh.querySelector(`details[data-key="${CSS.escape(old.dataset.key)}"]`);
          if (twin) twin.open = old.open;
        }
        part.replaceWith(fresh);
      } else if (previous) {
        previous.after(fresh);
      } else {
        report.prepend(fresh);
      }
      part = fresh;
      drawCharts(part);
    }
    previous = part || previous;
  }
  for (const part of [...report.children]) {
    if (!update.order.includes(part.id)) part.remove();
  }
  document.title = update.title;
}

const liveStatus = document.getElementById("live-status");
const updates = new EventSource("events");
updates.onopen = () => { liveStatus.textContent = "Live: updating as the file grows"; };
updates.onmessage = (message) => applyUpdate(JSON.parse(message.data));
updates.onerror = () => { liveStatus.textContent = "Not connected: the server has stopped"; };
