// The vendor list (vendors.html). The shell draws the filter column (filters.json), the Sort buttons and the page's action buttons;
// this file draws one card for each vendor, which opens the vendor's page, and says what the list shows.
// assets/data.js loads the data.
(() => {
  const { make, start } = window.marinEmergency;
  const column = document.querySelector("[data-filter-column]");
  const list = document.getElementById("vendor-list");
  // One entry for each card: what the column matches against, and the card itself.
  let vendors = [];
  let filtering = false;

  const card = (vendor) => {
    const item = make("li", "app-card mm-card");
    item.dataset.sortName = vendor.name;
    const body = make("div", "mm-card__body");
    const title = make("h3", "mm-card__title");
    const link = make("a", "", vendor.name);
    link.href = `vendor.html?id=${encodeURIComponent(vendor.identifier)}`;
    title.append(link);
    body.append(title, make("p", "mm-card__text", vendor.keywords.join(", ")));
    item.append(body);
    return item;
  };

  const apply = () => {
    if (!column.setResults || !vendors.length) return;
    const matching = new Set(column.filter(vendors));
    vendors.forEach((vendor) => { vendor.card.hidden = !matching.has(vendor); });
    column.updateCounts(vendors);

    const state = column.filterState;
    const chosen = [...(state.groups.category || [])].sort((a, b) => a.localeCompare(b));
    const search = state.search.trim();
    const line = window.marinResultsLine;
    document.getElementById("vendor-none").hidden = matching.size > 0;
    column.setResults(matching.size, line({
      count: line.count(matching.size, "vendor", "vendors"),
      filters: [search && `“${search}”`, line.values(chosen)],
    }));
  };

  column.addEventListener("marin-filter-change", apply);

  start((data) => {
    vendors = data["@graph"]
      .map((vendor) => ({ name: vendor.name, keywords: vendor.keywords, contacts: vendor.contactPoint.map((c) => c.name), card: card(vendor) }))
      .sort((a, b) => a.name.localeCompare(b.name));
    list.replaceChildren(...vendors.map((vendor) => vendor.card));
    document.getElementById("vendor-lookup").hidden = false;
    // The Sort buttons order the cards from data-sort-name; ask again now that there are cards to order.
    window.marinSort(document.getElementById("vendor-sort"), {});
    // The column is drawn once its own file has loaded, which can be before or after the data arrives.
    if (column.setResults) apply();
    else if (!filtering) column.addEventListener("marin-filter-ready", apply, { once: true });
    filtering = true;
  });
})();
