const CHANNEL_META = {
  static: { label: "Geometry connections", className: "static", summary: "Links built from geometry, gauge structure, or algebra." },
  dynamic: { label: "Thermal and time-dependent connections", className: "dynamic", summary: "Links that also require a chosen state, clock, horizon, or thermal condition." },
  mixed: { label: "Sources and transport", className: "mixed", summary: "Links involving matter sources, transport, formation history, or several stages." },
  fermionic: { label: "Matter near extreme density", className: "fermionic", summary: "Links involving spinor matter or torsion near the deepest-density regime." },
  quantum: { label: "Quantum foundations", className: "dynamic", summary: "Links centered on quantum states, information, or measurement structure." },
  quantum_gauge: { label: "Quantum gauge structure", className: "static", summary: "Links centered on gauge-invariant quantum fields and their allowed readouts." },
  quantum_gravity: { label: "Quantum-gravity structure", className: "fermionic", summary: "Links that directly compare quantum and gravitational structures." },
  outside: { label: "Outside the tested domain", className: "outside", summary: "Negative results or cases outside the scope of the proposed connection." }
};
const CHANNEL_ORDER = ["static", "dynamic", "mixed", "fermionic", "quantum", "quantum_gauge", "quantum_gravity", "outside"];
const state = { crossings: [], channel: "all", status: "all", search: "", selected: "" };

function escapeHtml(value) {
  return String(value ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

function statusMeta(status) {
  const upper = String(status).toUpperCase();
  if (upper.includes("NO-GO")) return { key: "no-go", label: "Route ruled out in scope", technical: "NO-GO" };
  if (upper.includes("THEOREM")) return { key: "theorem", label: "Mathematically proved in scope", technical: "THEOREM" };
  if (upper.includes("DERIVED") && upper.includes("SCOPED")) return { key: "derived-scoped", label: "Derived in a limited scope", technical: "DERIVED/SCOPED" };
  if (upper.includes("CONDITIONAL")) return { key: "conditional", label: "Conditional result", technical: "CONDITIONAL" };
  if (upper.includes("CONTEXT") || upper.includes("DIAGNOSTIC")) return { key: "conditional", label: "Useful comparison, not evidence for a particular branch", technical: upper };
  if (upper.includes("OPEN")) return { key: "conditional", label: "Open problem", technical: upper };
  if (upper.includes("REPORT_ONLY")) return { key: "conditional", label: "Report only; not a banked result", technical: upper };
  if (upper.includes("QUARANTINED")) return { key: "conditional", label: "Historical projection; not current", technical: upper };
  if (upper.includes("DERIVED")) return { key: "derived", label: "Calculated in the historical model", technical: "DERIVED" };
  return { key: "derived", label: "Historical result with stated limits", technical: upper };
}

function normalizeStatus(status) {
  const key = statusMeta(status).key;
  if (key === "no-go") return "no-go";
  if (key === "conditional") return "conditional";
  return "derived";
}

function plainFinding(item) {
  const status = statusMeta(item.status);
  if (status.key === "no-go") return `For ${item.name}, the archived analysis rules out the proposed connection within the assumptions it tested.`;
  if (status.key === "theorem") return `For ${item.name}, the historical work proves a structural General Relativity–Quantum Mechanics connection inside its declared mathematical model.`;
  if (status.label.startsWith("Calculated")) return `For ${item.name}, the historical calculation derives a General Relativity–Quantum Mechanics connection inside its original model.`;
  if (status.label.startsWith("Context")) return `For ${item.name}, the archive preserves a comparison that is useful context but not a current finding.`;
  if (status.label === "Open problem") return `For ${item.name}, the proposed General Relativity–Quantum Mechanics connection remains open.`;
  return `For ${item.name}, the archive records a conditional General Relativity–Quantum Mechanics connection whose assumptions must remain attached.`;
}

function limitationFor(item) {
  const status = statusMeta(item.status);
  if (status.key === "no-go") return "The negative conclusion is limited to the route and assumptions tested in the original work.";
  if (status.key === "conditional") return "At least one premise remains conditional. The original status must travel with any quotation.";
  if (status.key === "theorem") return "The proof is structural and scoped; it is not automatically an observation or a test of the three universe models.";
  return "The calculation belongs to the historical IO Framework model and does not automatically transfer to the current three-branch comparison.";
}

function matchesFilters(item) {
  if (state.channel !== "all" && item.channel !== state.channel) return false;
  if (state.status !== "all" && normalizeStatus(item.status) !== state.status) return false;
  if (!state.search) return true;
  return [item.name, item.quantum_input, item.classical_output, item.constants.join(" "), item.summary, item.status, item.prediction, item.formula || "", item.formula_class || "", item.observation, item.papers.join(" ")].join(" ").toLowerCase().includes(state.search.toLowerCase());
}

function selectedFromUrl() {
  const params = new URLSearchParams(window.location.search);
  const hashParams = new URLSearchParams(window.location.hash.replace(/^#/, ""));
  state.selected = hashParams.get("crossing") || params.get("crossing") || state.selected;
  state.search = hashParams.get("search") || params.get("search") || state.search;
}

function syncUrl() {
  const params = new URLSearchParams();
  if (state.selected) params.set("crossing", state.selected);
  if (state.search) params.set("search", state.search);
  const fragment = params.toString();
  window.history.replaceState({}, "", fragment ? `${window.location.pathname}#${fragment}` : window.location.pathname);
}

function renderUnifiedBoxes(item, compact = false) {
  const bridgeFormula = item.formula || `${item.quantum_input} → ${item.classical_output}`;
  const pad = compact ? "0.55rem 0.7rem" : "0.75rem 0.9rem";
  const fontSize = compact ? "0.84rem" : "0.92rem";
  const kickerSize = compact ? "0.68rem" : "0.72rem";
  const gap = compact ? "0.5rem" : "0.75rem";
  return `<div class="grqm-formula-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));gap:${gap};margin:0.65rem 0;width:100%;max-width:100%;min-width:0;box-sizing:border-box;">
    <div style="padding:${pad};border-radius:8px;background:rgba(96,165,250,0.07);border:1px solid rgba(96,165,250,0.25);min-width:0;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere;word-break:break-word;">
      <p class="section-kicker" style="margin:0 0 0.25rem 0;font-size:${kickerSize};color:#93c5fd;">General Relativity (GR) Side</p>
      <div style="font-size:${fontSize};line-height:1.45;overflow-wrap:anywhere;word-break:break-word;">${escapeHtml(item.classical_output)}</div>
    </div>
    <div style="padding:${pad};border-radius:8px;background:rgba(167,139,250,0.07);border:1px solid rgba(167,139,250,0.25);min-width:0;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere;word-break:break-word;">
      <p class="section-kicker" style="margin:0 0 0.25rem 0;font-size:${kickerSize};color:#c4b5fd;">Quantum Mechanics (QM) Side</p>
      <div style="font-size:${fontSize};line-height:1.45;overflow-wrap:anywhere;word-break:break-word;">${escapeHtml(item.quantum_input)}</div>
    </div>
  </div>
  <div style="padding:${pad};margin:0 0 ${compact ? "0.55rem" : "0.85rem"} 0;border-radius:8px;background:rgba(52,211,153,0.08);border:1px solid rgba(52,211,153,0.32);width:100%;max-width:100%;min-width:0;box-sizing:border-box;overflow-wrap:anywhere;word-break:break-word;">
    <p class="section-kicker" style="margin:0 0 0.25rem 0;font-size:${kickerSize};color:#6ee7b7;">Exact Mathematical Connection (GR ↔ QM Bridge)</p>
    <div style="font-family:'IBM Plex Mono',monospace;font-size:${compact ? "0.8rem" : "0.88rem"};line-height:1.45;white-space:normal;overflow-wrap:anywhere;word-break:break-word;">${escapeHtml(bridgeFormula)}</div>
    ${compact ? "" : `<p class="card-note" style="margin:0.45rem 0 0 0;font-size:0.88rem;overflow-wrap:anywhere;word-break:break-word;"><strong>How GR plugs into QM:</strong> ${escapeHtml(item.summary)}</p>`}
  </div>`;
}

function renderDetail(item) {
  const panel = document.getElementById("detail-panel");
  if (!item) {
    panel.innerHTML = `<div class="detail-header"><span class="badge outside">No results</span><h2 class="detail-title">No connection matches the filters</h2><p class="detail-summary">Try clearing the search or choosing a different category.</p></div>`;
    return;
  }
  const meta = CHANNEL_META[item.channel] || CHANNEL_META.outside;
  const status = statusMeta(item.status);
  const papers = item.papers.map((paper) => `Paper ${paper}`).join(", ");
  const zenodo = item.zenodo ? `<a class="button button-small button-outline" href="${escapeHtml(item.zenodo)}" target="_blank" rel="noreferrer">Open the public Zenodo record</a>` : "";
  panel.innerHTML = `<div class="detail-header" style="min-width:0;max-width:100%;overflow-wrap:anywhere;">
      <p class="section-kicker" style="margin-bottom:0.35rem;">Historical Archive · ${escapeHtml(status.technical)} · ${escapeHtml(papers)}</p>
      <span class="badge ${meta.className}" style="margin-bottom:0.45rem;">${escapeHtml(meta.label)}</span>
      <h2 class="detail-title" style="margin-top:0.35rem;">${escapeHtml(item.name)}</h2>
    </div>
    ${renderUnifiedBoxes(item, false)}
    <p class="card-note" style="overflow-wrap:anywhere;"><strong>1. What connection is this entry testing?</strong> ${escapeHtml(item.summary)}</p>
    <p class="card-note" style="overflow-wrap:anywhere;"><strong>2. What was actually found?</strong> ${escapeHtml(plainFinding(item))} (${escapeHtml(status.label)}; historical prediction: ${escapeHtml(item.prediction)}).</p>
    <p class="card-note" style="overflow-wrap:anywhere;"><strong>3. Which assumptions does it need?</strong> ${escapeHtml(limitationFor(item))} Constants used: ${escapeHtml(item.constants.length ? item.constants.join(", ") : "none")}.</p>
    <p class="card-note" style="overflow-wrap:anywhere;"><strong>4. What remains open / historical boundary?</strong> Historical comparison: ${escapeHtml(item.observation)} (Residual: ${escapeHtml(item.residual)}). Preserved historical entry; not a bound-versus-unbound vote or universe selector.</p>
    <details class="technical-details bridge-technical" style="margin-top:0.75rem;"><summary>Technical details: inputs, outputs, formula, comparison, and original label</summary>
      <div class="detail-block"><div class="detail-label">Quantum input</div><div class="detail-value" style="overflow-wrap:anywhere;">${escapeHtml(item.quantum_input)}</div></div>
      <div class="detail-block"><div class="detail-label">Original archive summary</div><div class="detail-value" style="overflow-wrap:anywhere;">${escapeHtml(item.summary)}</div></div>
      <div class="detail-block"><div class="detail-label">Classical output</div><div class="detail-value" style="overflow-wrap:anywhere;">${escapeHtml(item.classical_output)}</div></div>
      <div class="detail-block"><div class="detail-label">Constants</div><div class="detail-value" style="overflow-wrap:anywhere;">${escapeHtml(item.constants.length ? item.constants.join(", ") : "none")}</div></div>
      ${item.formula ? `<div class="detail-block"><div class="detail-label">Formula</div><div class="detail-value" style="overflow-wrap:anywhere;"><code style="white-space:normal;overflow-wrap:anywhere;word-break:break-word;">${escapeHtml(item.formula)}</code></div><div class="detail-note">Formula class: <code>${escapeHtml(item.formula_class || "not declared")}</code></div></div>` : ""}
      <div class="detail-block"><div class="detail-label">Historical prediction</div><div class="detail-value" style="overflow-wrap:anywhere;">${escapeHtml(item.prediction)}</div></div>
      <div class="detail-block"><div class="detail-label">Historical comparison</div><div class="detail-value" style="overflow-wrap:anywhere;">${escapeHtml(item.observation)}</div><div class="detail-note">Residual: ${escapeHtml(item.residual)}</div></div>
      <div class="detail-block"><div class="detail-label">Original archive status</div><div class="detail-value"><code>${escapeHtml(item.status)}</code></div></div>
      <div class="detail-block"><div class="detail-label">Source papers</div><div class="detail-value">${escapeHtml(papers)}</div></div>
    </details>
    <div class="detail-actions" style="margin-top:0.85rem;">${zenodo}<a class="button button-small button-outline" href="papers.html">Browse the paper archive</a></div>`;
}

function renderBoard() {
  const board = document.getElementById("bridge-board");
  const filtered = state.crossings.filter(matchesFilters);
  if (!new Set(filtered.map((item) => item.name)).has(state.selected)) state.selected = filtered[0]?.name || "";
  renderDetail(filtered.find((item) => item.name === state.selected) || null);
  syncUrl();
  if (!filtered.length) { board.innerHTML = `<div class="empty-state">No connections match this filter combination.</div>`; return; }
  board.innerHTML = "";
  CHANNEL_ORDER.forEach((channel) => {
    if (state.channel !== "all" && state.channel !== channel) return;
    const items = filtered.filter((item) => item.channel === channel);
    if (!items.length) return;
    const meta = CHANNEL_META[channel];
    const lane = document.createElement("section");
    lane.className = "lane-card";
    lane.innerHTML = `<div class="lane-head"><div class="lane-title-wrap"><p class="lane-kicker">Historical Connection Family</p><h2 class="lane-title">${escapeHtml(meta.label)}</h2><p class="lane-summary">${escapeHtml(meta.summary)}</p></div><div class="lane-count">${items.length} entr${items.length === 1 ? "y" : "ies"}</div></div>`;
    const grid = document.createElement("div"); grid.className = "node-grid";
    items.slice().sort((a, b) => a.papers[0] - b.papers[0]).forEach((item) => {
      const status = statusMeta(item.status);
      const button = document.createElement("button");
      button.type = "button";
      button.className = `node ${meta.className}${item.name === state.selected ? " active" : ""}`;
      button.style.textAlign = "left";
      button.style.minWidth = "0";
      button.style.maxWidth = "100%";
      button.setAttribute("aria-pressed", item.name === state.selected ? "true" : "false");
      button.innerHTML = `<div class="node-top" style="min-width:0;max-width:100%;overflow-wrap:anywhere;"><h3 class="node-name">${escapeHtml(item.name)}</h3><span class="badge status-badge status-${status.key}">${escapeHtml(status.label)}</span></div>
        ${renderUnifiedBoxes(item, true)}
        <p class="node-reader-hint" style="margin-top:0.35rem;">Select for numbered breakdown, assumptions, and Zenodo/paper links →</p>`;
      button.addEventListener("click", () => { state.selected = item.name; renderBoard(); });
      grid.appendChild(button);
    });
    lane.appendChild(grid); board.appendChild(lane);
  });
}

function setActiveButton(groupId, attr, value) {
  document.getElementById(groupId)?.querySelectorAll(".filter-button").forEach((button) => button.classList.toggle("active", button.dataset[attr] === value));
}

function wireFilters() {
  document.querySelectorAll("#channel-filters .filter-button").forEach((button) => button.addEventListener("click", () => { state.channel = button.dataset.channel; setActiveButton("channel-filters", "channel", state.channel); renderBoard(); }));
  document.querySelectorAll("#status-filters .filter-button").forEach((button) => button.addEventListener("click", () => { state.status = button.dataset.status; setActiveButton("status-filters", "status", state.status); renderBoard(); }));
  const search = document.getElementById("bridge-search");
  if (search) { search.value = state.search; search.addEventListener("input", () => { state.search = search.value.trim(); renderBoard(); }); }
}

async function init() {
  selectedFromUrl(); wireFilters();
  try {
    const response = await fetch("data/crossings.json", { cache: "no-cache" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    state.crossings = await response.json(); renderBoard();
  } catch (error) {
    document.getElementById("bridge-board").innerHTML = `<div class="empty-state">The historical crossing data could not be loaded. No result is inferred.</div>`;
  }
}
init();
