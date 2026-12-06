/* =========================================================
   Between Lines — static site behaviour (no rendering here)
   - theme toggle
   - reading progress (article pages)
   - tag filter (home)
   - copy link / copy fallback
   - live reload against serve.py
   ========================================================= */
(function () {
  "use strict";

  var root = document.documentElement;

  /* ---------------- theme ---------------- */
  var themeBtn = document.getElementById("themeBtn");

  function themeLabel() {
    if (!themeBtn) return "";
    return root.dataset.theme === "dark"
      ? themeBtn.dataset.labelLight || "Light"
      : themeBtn.dataset.labelDark || "Dark";
  }

  function paintTheme() {
    if (!themeBtn) return;
    themeBtn.textContent = root.dataset.theme === "dark" ? "☀" : "☾";
    var label = themeLabel();
    themeBtn.title = label;
    themeBtn.setAttribute("aria-label", label);
  }

  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem("bl-theme", root.dataset.theme); } catch (e) {}
      paintTheme();
    });
    paintTheme();
  }

  /* ---------------- mobile menu ---------------- */
  var burger = document.querySelector(".burger");
  var nav = document.getElementById("site-nav");

  if (burger && nav) {
    var setMenu = function (open) {
      nav.classList.toggle("is-open", open);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    };

    burger.addEventListener("click", function (e) {
      e.stopPropagation();
      setMenu(!nav.classList.contains("is-open"));
    });

    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });

    document.addEventListener("click", function (e) {
      if (!e.target.closest(".topbar")) setMenu(false);
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") setMenu(false);
    });
  }

  /* ---------------- reading progress ---------------- */
  var bar = document.getElementById("progress");
  var isArticle = !!document.querySelector(".post");

  function progress() {
    if (!bar || !isArticle) return;
    var doc = document.documentElement;
    var max = doc.scrollHeight - doc.clientHeight;
    bar.style.width = (max > 0 ? Math.min(100, (doc.scrollTop / max) * 100) : 0) + "%";
  }

  if (isArticle) {
    window.addEventListener("scroll", progress, { passive: true });
    window.addEventListener("resize", progress);
    progress();
  }

  /* ---------------- tag filter ---------------- */
  var chips = document.querySelectorAll("[data-filter]");
  var cards = document.querySelectorAll("[data-tags]");

  function applyFilter(value) {
    for (var i = 0; i < chips.length; i++) {
      chips[i].classList.toggle("active", (chips[i].dataset.filter || "") === value);
    }
    for (var j = 0; j < cards.length; j++) {
      var tags = (cards[j].dataset.tags || "").split(",");
      cards[j].hidden = !!value && tags.indexOf(value) === -1;
    }
  }

  for (var c = 0; c < chips.length; c++) {
    chips[c].addEventListener("click", function () {
      applyFilter(this.dataset.filter || "");
    });
  }

  /* ---------------- copy link ---------------- */
  function toast(message) {
    var el = document.createElement("div");
    el.className = "toast";
    el.textContent = message;
    document.body.appendChild(el);
    requestAnimationFrame(function () { el.classList.add("show"); });
    setTimeout(function () {
      el.classList.remove("show");
      setTimeout(function () { el.remove(); }, 300);
    }, 1600);
  }

  function legacyCopy(text) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.top = "-1000px";
    document.body.appendChild(area);
    area.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    area.remove();
    return ok;
  }

  var copyBtn = document.querySelector("[data-copy]");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var message = copyBtn.dataset.labelCopied || "Copied";
      var done = function () { toast(message); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(location.href).then(done, function () {
          if (legacyCopy(location.href)) done();
        });
      } else if (legacyCopy(location.href)) {
        done();
      }
    });
  }

  /* ---------------- live reload (dev server only) ---------------- */
  var endpoint = document.querySelector('meta[name="lr-endpoint"]');
  if (endpoint && (location.protocol === "http:" || location.protocol === "https:")) {
    (function poll() {
      var last = null;

      function tick() {
        fetch(endpoint.content, { cache: "no-store" })
          .then(function (res) { return res.ok ? res.text() : null; })
          .then(function (value) {
            if (value === null) return;
            if (last !== null && value !== last) { location.reload(); return; }
            last = value;
          })
          .catch(function () { /* static host / server stopped */ })
          .then(function () { setTimeout(tick, 900); });
      }

      tick();
    })();
  }
})();
