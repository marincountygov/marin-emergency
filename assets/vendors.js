// The vendor lookup (vendors.html): the list, and each vendor's page (?vendor=V001). The shell draws the filter column (filters.json),
// the Sort and action buttons, the cards (marinCards) and the page (marinRecordPage); this file says what is on them.
// assets/data.js loads the data.
(() => {
  const { start, updatedText } = window.marinEmergency;
  const $ = (id) => document.getElementById(id);
  const column = document.querySelector("[data-filter-column]");
  const list = $("vendor-list");
  let vendors = [];
  let updated = "";
  let pages = null; // the vendor's page, once the data has loaded

  const cardOf = (vendor) => ({
    id: vendor.id,
    name: vendor.name,
    href: `?vendor=${encodeURIComponent(vendor.id)}`,
    text: vendor.keywords.join(", "),
    sort: { name: vendor.name },
  });

  // A phone number or email address as a link to call or write; the shell adds the icon and the words for screen readers.
  // The link text is the number as people read it, and the address is +1 and ten digits.
  const link = (href, text) => Object.assign(document.createElement("a"), { href, textContent: text });
  const phone = (value) => (value ? link(`tel:${value.replace(/[^+\d]/g, "")}`, value.replace(/^\+1-/, "")) : "Phone number not available");
  const email = (value) => (value ? link(`mailto:${value}`, value) : "Email address not available");

  const contactOf = (contact) => {
    const facts = document.createElement("dl");
    facts.className = "details";
    [["Contact", contact.name], ["Phone", phone(contact.telephone)], ["Email", email(contact.email)]].forEach(([label, value]) => {
      const dd = document.createElement("dd");
      dd.append(value);
      facts.append(Object.assign(document.createElement("dt"), { textContent: label }), dd);
    });
    return facts;
  };

  const pageOf = (vendor) => ({
    name: vendor.name,
    facts: [
      // Each category opens the list filtered to it (the filter column reads ?category=).
      ["Categories", vendor.keywords.flatMap((category, index) => [index ? ", " : "", { text: category, href: `vendors.html?category=${encodeURIComponent(category)}` }])],
      ["Last updated", updated],
    ],
    sections: [{ heading: "Contacts", content: vendor.contactPoint.map(contactOf) }],
    fileName: `marin-emergency-vendor-${vendor.id}`,
  });

  const apply = () => {
    if (!column.setResults || !vendors.length) return;
    const matching = new Set(column.filter(vendors).map((vendor) => vendor.id));
    [...list.children].forEach((card) => { card.hidden = !matching.has(card.dataset.card); });
    column.updateCounts(vendors);

    const state = column.filterState;
    const chosen = [...(state.groups.category || [])].sort((a, b) => a.localeCompare(b));
    const search = state.search.trim();
    const line = window.marinResultsLine;
    $("vendor-none").hidden = matching.size > 0;
    column.setResults(matching.size, line({
      count: line.count(matching.size, "vendor", "vendors"),
      filters: [search && `“${search}”`, line.values(chosen)],
    }));
  };

  column.addEventListener("marin-filter-change", apply);

  start((data) => {
    vendors = data["@graph"]
      .map((vendor) => ({ ...vendor, id: vendor.identifier, contacts: vendor.contactPoint.map((contact) => contact.name) }))
      .sort((a, b) => a.name.localeCompare(b.name));
    updated = updatedText(data.dateModified);
    $("vendor-updated").textContent = `Last updated: ${updated}`;
    list.innerHTML = window.marinCards(vendors.map(cardOf));
    // The Sort buttons order the cards from data-sort-name; ask again now that there are cards to order.
    window.marinSort($("vendor-sort"), {});
    if (pages) {
      // Newer data (assets/data.js).
      apply();
      pages.refresh();
      return;
    }
    // The column is drawn once its own file has loaded, which can be before or after the data arrives.
    if (column.setResults) apply();
    else column.addEventListener("marin-filter-ready", apply, { once: true });
    pages = window.marinRecordPage({
      list: "#vendor-lookup",
      page: "#vendor-page",
      param: "vendor",
      noun: ["vendor", "vendors"],
      find: (id) => vendors.find((vendor) => vendor.id === id),
      draw: pageOf,
    });
  });
})();
