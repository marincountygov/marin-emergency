// Offline use: keeps a copy of this app's own files and vendor data on the device.
//
// The network comes first, so a connected device always gets the published files. The saved copy is used only when the
// network fails, answers with a server error or does not answer in time, however old it is. Requests to other sites are left alone.
// A page that had to be opened that way gets the rest of its files from the saved copy at once, so a weak connection is
// waited for once, not for every file. Its vendor data still tries the network first.
//
// MarinOS apps share one web address, so every cache name here starts with "marin-emergency-" and no other is touched.
const PREFIX = "marin-emergency-";
const CACHE = `${PREFIX}v1`;
// How long a weak connection may take before the saved copy is shown.
const TIMEOUT_MS = 5000;
// The one file that is always worth waiting for, because newer vendor data matters.
const DATA_FILE = "data/vendors.json";
// Everything the page needs to open. tests/browser_offline.py fails when the page asks for a file that is not here.
const FILES = [
  "./",
  "vendors.html",
  "vendor.html",
  "assets/app.css",
  "assets/app.js",
  "assets/data.js",
  "assets/gate.js",
  "assets/results-line.js",
  "assets/vendor.js",
  "assets/vendors.js",
  DATA_FILE,
  "filters.json",
  "marin.yml",
  "security.json",
  "vendor/fonts/Jost-wght.ttf",
  "vendor/fonts/open-sans/OpenSans-VariableFont_wdth,wght.woff2",
  "vendor/marinos/marinos.css",
  "vendor/marinos/marinos.js",
];

self.addEventListener("install", (event) => {
  // reload: save what the server has now, not what the browser happened to keep.
  event.waitUntil(caches.open(CACHE)
    .then((cache) => cache.addAll(FILES.map((file) => new Request(file, { cache: "reload" }))))
    .then(() => self.skipWaiting()));
});

self.addEventListener("activate", (event) => {
  event.waitUntil(caches.keys()
    .then((names) => Promise.all(names.filter((name) => name.startsWith(PREFIX) && name !== CACHE).map((name) => caches.delete(name))))
    .then(() => self.clients.claim()));
});

// A saved response is marked, so the page can say that it is showing a saved copy.
const marked = (response) => {
  const headers = new Headers(response.headers);
  headers.set("X-Saved-Copy", "1");
  return new Response(response.body, { status: response.status, statusText: response.statusText, headers });
};

// Pages that were opened from the saved copy. The list is lost when the browser stops the worker, which only means the
// network is tried first again.
const savedPages = new Set();

const answer = async (event) => {
  const { request } = event;
  const cache = await caches.open(CACHE);
  // One saved page and file answers any query string, such as a filtered list's address.
  const saved = () => cache.match(request, { ignoreSearch: true });
  const network = fetch(request, { cache: "no-cache" }).then(async (response) => {
    if (response.ok) {
      const key = new URL(request.url);
      key.search = "";
      await cache.put(key.href, response.clone()).catch(() => {});
    }
    return response;
  });
  // A slow answer still gets saved after the saved copy has been shown.
  event.waitUntil(network.catch(() => {}));
  const fallBack = (copy) => {
    if (request.mode === "navigate") savedPages.add(event.resultingClientId);
    return marked(copy);
  };
  // Never for a new page (a link or reload from a saved page): it tries the network first, like any other.
  if (request.mode !== "navigate" && savedPages.has(event.clientId) && !new URL(request.url).pathname.endsWith(`/${DATA_FILE}`)) {
    const copy = await saved();
    if (copy) return marked(copy);
  }
  const slow = new Promise((resolve) => setTimeout(resolve, TIMEOUT_MS));
  try {
    const first = await Promise.race([network, slow]);
    // A server error is no better than no answer.
    if (first && first.status < 500) return first;
    const copy = await saved();
    return copy ? fallBack(copy) : await network;
  } catch (error) {
    const copy = await saved();
    return copy ? fallBack(copy) : Response.error();
  }
};

self.addEventListener("fetch", (event) => {
  const { request } = event;
  if (request.method !== "GET" || !request.url.startsWith(self.registration.scope)) return;
  event.respondWith(answer(event));
});
