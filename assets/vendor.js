// A vendor's page (vendor.html?id=V001): the name, its categories and how to reach each contact, laid out as a
// contract's page is in Marin Budget. assets/data.js loads the data.
(() => {
  const { make, start } = window.marinEmergency;
  const $ = (id) => document.getElementById(id);
  const id = new URLSearchParams(window.location.search).get("id");

  // A name and its value on each line, in one bordered box.
  const facts = (rows) => {
    const box = make("div", "facts");
    const dl = make("dl");
    rows.forEach(([name, value]) => {
      const row = make("div");
      const dd = make("dd");
      dd.append(value);
      row.append(make("dt", "", name), dd);
      dl.append(row);
    });
    box.append(dl);
    return box;
  };

  // A phone number or email address as a link to call or write; the shell adds the icon and the words for screen readers.
  // The link text is the number as people read it, and the address is +1 and ten digits.
  const link = (href, text) => Object.assign(make("a", "", text), { href });
  const phone = (value) => (value ? link(`tel:${value.replace(/[^+\d]/g, "")}`, value.replace(/^\+1-/, "")) : "Phone number not available");
  const email = (value) => (value ? link(`mailto:${value}`, value) : "Email address not available");

  start((data) => {
    const vendor = data["@graph"].find((item) => item.identifier === id);
    $("vendor-missing").hidden = Boolean(vendor);
    $("vendor-page").hidden = !vendor;
    if (!vendor) return;
    document.title = `${vendor.name} | Marin Emergency`;
    $("vendor-name").textContent = vendor.name;
    // Each category opens the list filtered to it (the filter column reads ?category=).
    const categories = make("span");
    vendor.keywords.forEach((category, index) => {
      if (index) categories.append(", ");
      categories.append(link(`vendors.html?category=${encodeURIComponent(category)}`, category));
    });
    $("vendor-facts").replaceChildren(facts([["Categories", categories]]));
    $("vendor-contacts").replaceChildren(...vendor.contactPoint.map((contact) =>
      facts([["Contact", contact.name], ["Phone", phone(contact.telephone)], ["Email", email(contact.email)]])));
  });
})();
