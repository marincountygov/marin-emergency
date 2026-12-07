// The home page. Its cards are written into index.html from home.json, so there is nothing to draw here.
// Saving the app for offline use starts here, so a visit to the home page is enough (sw.js).
document.addEventListener("DOMContentLoaded", () => {
  navigator.serviceWorker?.register("sw.js").catch(() => {});
});
