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
