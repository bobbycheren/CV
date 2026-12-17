// Filter the entries on the Briefs & Comments page as the reader types.
(function () {
  var q = document.getElementById("q");
  if (!q) return;
  var items = Array.prototype.slice.call(document.querySelectorAll("main article.matter"));
  var sections = Array.prototype.slice.call(document.querySelectorAll("main section"));
  var count = document.getElementById("count");
  function run() {
    var words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;
    items.forEach(function (li) {
      var text = li.textContent.toLowerCase();
      var ok = words.every(function (w) { return text.indexOf(w) !== -1; });
      li.hidden = !ok;
      if (ok) shown++;
    });
    sections.forEach(function (s) {
      s.hidden = !s.querySelector("article:not([hidden])");
    });
    count.textContent = words.length ? shown + (shown === 1 ? " match" : " matches") : "";
  }
  q.addEventListener("input", run);
})();

// Count video plays: when a video starts playing for the first time on this page,
// tell the site's play counter which video it was. Only the video's name is sent.
(function () {
  var END = "https://video-plays.bobbycheren.workers.dev/play?v=";
  document.querySelectorAll("video").forEach(function (v) {
    v.addEventListener("play", function () {
      var src = v.currentSrc || (v.querySelector("source") || {}).src || "";
      var name = src ? new URL(src, location.href).pathname.replace(/^\/+/, "").replace(/\.[a-z0-9]+$/i, "") : "";
      if (!name) return;
      try {
        if (navigator.sendBeacon) navigator.sendBeacon(END + encodeURIComponent(name));
        else fetch(END + encodeURIComponent(name), { method: "POST", mode: "no-cors", keepalive: true });
      } catch (e) {}
    }, { once: true });
  });
})();
