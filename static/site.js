/* Frequently Bayesian: small progressive enhancements. Everything degrades to plain HTML. */
(function () {
  var d = document;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Mission clock in the status bar (UTC) */
  var clock = d.getElementById("utc");
  if (clock) {
    var tick = function () { clock.textContent = new Date().toISOString().slice(11, 19); };
    tick();
    setInterval(tick, 1000);
  }

  /* Reveal rows as they scroll into view */
  var items = [].slice.call(d.querySelectorAll("[data-reveal]"));
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  /* Reading progress + contents rail scrollspy (post pages) */
  var article = d.getElementById("article");
  if (article) {
    var bar = d.querySelector(".progress i");
    var links = [].slice.call(d.querySelectorAll(".toc a"));
    var targets = links.map(function (a) { return d.getElementById(decodeURIComponent(a.hash.slice(1))); });
    var ticking = false;
    var update = function () {
      ticking = false;
      var r = article.getBoundingClientRect();
      var span = r.height - window.innerHeight * 0.6;
      var p = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 1;
      if (bar) bar.style.setProperty("--p", p.toFixed(4));
      if (links.length) {
        var cur = -1;
        targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top < 140) cur = i; });
        links.forEach(function (a, i) {
          var on = i === cur;
          a.classList.toggle("on", on);
          if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
        });
      }
    };
    var onScroll = function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    update();
  }

  /* Copy link */
  [].forEach.call(d.querySelectorAll("[data-copy]"), function (btn) {
    btn.addEventListener("click", function () {
      var label = btn.textContent;
      var done = function () { btn.textContent = "Copied"; setTimeout(function () { btn.textContent = label; }, 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(btn.getAttribute("data-copy")).then(done);
    });
  });

  /* Press "/" anywhere to jump to search */
  d.addEventListener("keydown", function (e) {
    var t = e.target, tag = t && t.tagName;
    if (e.key === "/" && !e.metaKey && !e.ctrlKey && !e.altKey && tag !== "INPUT" && tag !== "TEXTAREA" && !(t && t.isContentEditable)) {
      e.preventDefault();
      location.href = "/search";
    }
  });
})();
