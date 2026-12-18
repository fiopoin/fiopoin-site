// Google Analytics 4 bootstrap. Kept in its own file because the content security policy blocks inline scripts.
(function () {
  var s = document.currentScript, id = s && s.getAttribute("data-id");
  if (!id) return;
  // Our own browsers (owner and scheduled site checks) set localStorage skipgc = "t",
  // the same switch GoatCounter uses on the sister sites, so they are not counted as readers.
  try { if (localStorage.getItem("skipgc") === "t") window["ga-disable-" + id] = true; } catch (e) {}
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("js", new Date());
  gtag("config", id);
})();
