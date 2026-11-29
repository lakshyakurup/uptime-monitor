/**
 * Dashboard frontend
 * Tries the local Python API first, falls back to static demo data.
 */

const statusGrid = document.getElementById("statusGrid");
const lastUpdated = document.getElementById("lastUpdated");
const refreshBtn = document.getElementById("refreshBtn");

const DEMO_DATA = {
  results: [
    { name: "GitHub", url: "https://github.com", online: true, status_code: 200, latency_ms: 142 },
    { name: "Google", url: "https://google.com", online: true, status_code: 200, latency_ms: 89 },
    { name: "HTTPBin", url: "https://httpbin.org/status/200", online: true, status_code: 200, latency_ms: 210 },
    { name: "Example API", url: "https://httpbin.org/get", online: true, status_code: 200, latency_ms: 175 },
  ],
};

function renderCards(results) {
  statusGrid.innerHTML = "";

  results.forEach((r) => {
    const card = document.createElement("div");
    card.className = "card";

    const statusClass = r.online ? "online" : "offline";
    const statusText = r.online ? "Online" : "Offline";
    const latency = r.latency_ms != null ? `${r.latency_ms} ms` : "—";
    const code = r.status_code != null ? r.status_code : "—";

    card.innerHTML = `
      <div class="card-header">
        <span class="card-name">${r.name}</span>
        <span class="badge ${statusClass}">${statusText}</span>
      </div>
      <div class="card-url">${r.url}</div>
      <div class="metrics">
        <div>
          <span class="metric-label">Status</span>
          <strong>${code}</strong>
        </div>
        <div>
          <span class="metric-label">Latency</span>
          <strong>${latency}</strong>
        </div>
      </div>
    `;

    statusGrid.appendChild(card);
  });

  lastUpdated.textContent = `Updated ${new Date().toLocaleTime()}`;
}

async function fetchStatus() {
  statusGrid.innerHTML = `<div class="loading">Checking services…</div>`;

  try {
    const res = await fetch("/api/status");
    if (!res.ok) throw new Error("API not available");
    const data = await res.json();
    renderCards(data.results);
  } catch {
    // Fallback to demo data when running as static file
    renderCards(DEMO_DATA.results);
  }
}

refreshBtn.addEventListener("click", fetchStatus);

// Initial load
fetchStatus();

// Auto-refresh every 60s
setInterval(fetchStatus, 60000);
