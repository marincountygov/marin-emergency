// The vendor data, for the list and for a vendor's page: loads data/vendors.json, says when the page shows a copy saved
// on the device (sw.js), and gets newer data when the connection returns. A page gives the function that draws it.
(() => {
  const DATA_URL = "data/vendors.json";
  const $ = (id) => document.getElementById(id);
  const say = (id, visible) => { $(id).hidden = !visible; };

  const make = (tag, className, text) => {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;
    return element;
  };

  const updatedText = (value) => new Intl.DateTimeFormat("en-US", {
    dateStyle: "long", timeStyle: "short", timeZone: "America/Los_Angeles",
  }).format(new Date(value));

  const start = (draw) => {
    // The data on the page, as text, so a refresh that brings nothing new leaves the page (and the reader's place) alone.
    let shown = "";
    // Whether the data on the page came from the copy saved on the device.
    let savedCopy = false;

    const connection = () => say("vendor-offline", Boolean(shown) && (savedCopy || !navigator.onLine));

    const load = async () => {
      try {
        // no-cache: ask the server whether the file changed, so a connected phone shows the newest published data.
        const response = await fetch(DATA_URL, { cache: "no-cache" });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        savedCopy = response.headers.has("X-Saved-Copy");
        const text = await response.text();
        if (text !== shown) {
          const data = JSON.parse(text);
          draw(data);
          $("vendor-updated").textContent = `Last updated: ${updatedText(data.dateModified)}`;
          shown = text;
        }
        say("vendor-error", false);
        say("vendor-unsaved", false);
      } catch (error) {
        // With data already on the page, keep showing it.
        if (shown) savedCopy = true;
        // A TypeError is a request that got no answer: no connection and nothing saved.
        else say(error instanceof TypeError ? "vendor-unsaved" : "vendor-error", true);
      }
      say("vendor-loading", false);
      connection();
    };

    window.addEventListener("offline", connection);
    window.addEventListener("online", load);
    // A phone put away and taken out again may have missed the connection returning.
    document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible" && shown) load(); });

    // The shell's script runs first, but its setup finishes with the page.
    document.addEventListener("DOMContentLoaded", () => {
      load();
      // Without a service worker (an old or private browser) the app works, but only while connected.
      navigator.serviceWorker?.register("sw.js").catch(() => {});
    });
  };

  window.marinEmergency = { make, start };
})();
