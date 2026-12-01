// Privacy page: shows whether analytics is on for this browser and lets the visitor turn it off or on.
// The flag is the same one assets/analytics.js reads.
(function () {
  "use strict";
  var KEY = "llmeter-analytics-optout";
  var status = document.getElementById("analytics-status");
  var reason = document.getElementById("analytics-reason");
  var btn = document.getElementById("analytics-toggle");
  if (!status || !btn) return;

  function flag() { try { return localStorage.getItem(KEY) === "1"; } catch (e) { return false; } }
  function signal() { return navigator.doNotTrack === "1" || !!navigator.globalPrivacyControl; }
  function render() {
    var off = flag(), sig = signal();
    status.textContent = (off || sig) ? "off" : "on";
    reason.textContent = sig ? "Your browser sends Do Not Track or Global Privacy Control, so analytics does not load." : "";
    btn.textContent = off ? "Turn analytics on" : "Turn analytics off";
  }
  btn.addEventListener("click", function () {
    try {
      if (flag()) localStorage.removeItem(KEY); else localStorage.setItem(KEY, "1");
    } catch (e) { reason.textContent = "Your browser blocks local storage, so the choice cannot be saved. Use the other ways to opt out below."; return; }
    render();
  });
  render();
})();
