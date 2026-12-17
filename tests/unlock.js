// For vendor/marinos/browser-pwa.py: opens the password screen (assets/gate.js) in every page of the shared test.
try { sessionStorage.setItem("marin-emergency-unlocked", "1"); } catch (e) { /* the test then fails at the password screen */ }
