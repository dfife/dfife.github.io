const state = { era: "all", category: "all", status: "all", search: "" };

function setActiveButton(groupId, attr, value) {
  document.getElementById(groupId)?.querySelectorAll(".filter-button").forEach((button) => {
    const isActive = button.dataset[attr] === value;
    button.classList.toggle("active", isActive);
    button.setAttribute("aria-pressed", isActive ? "true" : "false");
  });
}

function applyFilters() {
  const cards = [...document.querySelectorAll(".grqm-unified-card")];
  const query = state.search.toLowerCase();
  let shown = 0;

  cards.forEach((card) => {
    const matchEra = state.era === "all" || card.dataset.era === state.era;
    const matchCategory = state.category === "all" || card.dataset.category === state.category;
    const matchStatus = state.status === "all" || card.dataset.status === state.status;
    const matchSearch = !query || card.textContent.toLowerCase().includes(query);
    const visible = matchEra && matchCategory && matchStatus && matchSearch;
    card.hidden = !visible;
    if (visible) shown += 1;
  });

  const counter = document.getElementById("grqm-count-banner");
  if (counter) {
    counter.textContent = `Showing ${shown} of ${cards.length} validated General Relativity ↔ Quantum Mechanics connections`;
  }
  const empty = document.getElementById("grqm-empty-state");
  if (empty) {
    empty.hidden = shown > 0;
  }
}

function wireFilters() {
  document.querySelectorAll("#era-filters .filter-button").forEach((button) => {
    button.addEventListener("click", () => {
      state.era = button.dataset.era || "all";
      setActiveButton("era-filters", "era", state.era);
      applyFilters();
    });
  });

  document.querySelectorAll("#category-filters .filter-button").forEach((button) => {
    button.addEventListener("click", () => {
      state.category = button.dataset.category || "all";
      setActiveButton("category-filters", "category", state.category);
      applyFilters();
    });
  });

  document.querySelectorAll("#status-filters .filter-button").forEach((button) => {
    button.addEventListener("click", () => {
      state.status = button.dataset.status || "all";
      setActiveButton("status-filters", "status", state.status);
      applyFilters();
    });
  });

  const search = document.getElementById("bridge-search");
  if (search) {
    search.addEventListener("input", () => {
      state.search = search.value.trim();
      applyFilters();
    });
  }
}

wireFilters();
applyFilters();
