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

  /* ---------------- modals + timer + mindset ---------------- */
  var dialogs = {
    timer: document.getElementById("timerModal"),
    mindset: document.getElementById("mindsetModal"),
    checkout: document.getElementById("checkoutModal")
  };

  function openDialog(name) {
    var d = dialogs[name];
    if (d && typeof d.showModal === "function") d.showModal();
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-open]"), function (btn) {
    btn.addEventListener("click", function () {
      openDialog(btn.dataset.open);
    });
  });

  function chime() {
    try {
      var Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      var ctx = new Ctx();
      var osc = ctx.createOscillator();
      var gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.value = 528;
      gain.gain.value = 0.0001;
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      gain.gain.exponentialRampToValueAtTime(0.08, ctx.currentTime + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 1.6);
      osc.stop(ctx.currentTime + 1.7);
    } catch (e) { /* audio is a nice-to-have */ }
  }

  var RING_LEN = 2 * Math.PI * 54;

  function startTimer(timer, num, ring, chimeBox) {
    if (timer.dataset.running === "1") return;
    timer.dataset.running = "1";
    var remaining = 10;
    num.textContent = remaining;
    if (ring) ring.style.strokeDashoffset = "0";

    var tick = setInterval(function () {
      remaining -= 1;
      if (remaining < 0) {
        clearInterval(tick);
        timer.dataset.running = "0";
        num.textContent = "0";
        if (chimeBox && chimeBox.checked) chime();
        setTimeout(function () {
          remaining = 10;
          num.textContent = "10";
          if (ring) ring.style.strokeDashoffset = "0";
        }, 1200);
        return;
      }
      num.textContent = String(remaining);
      if (ring) ring.style.strokeDashoffset = String(RING_LEN * (1 - remaining / 10));
    }, 1000);
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-timer-start]"), function (btn) {
    btn.addEventListener("click", function () {
      var scope = btn.closest(".tool-card") || btn.closest(".modal-inner") || document;
      var timer = scope.querySelector("[data-timer]");
      if (!timer) return;
      startTimer(timer, scope.querySelector("[data-timer-num]"),
        scope.querySelector(".ring-fg"), scope.querySelector("[data-chime]"));
    });
  });

  var msRun = document.querySelector("[data-ms-run]");
  if (msRun) {
    msRun.addEventListener("click", function () {
      var inputs = document.querySelectorAll("[data-ms]");
      var vals = Array.prototype.map.call(inputs, function (i) { return Number(i.value); });
      if (vals.length < 5) return;
      var total = vals[0] + vals[4] + (6 - vals[1]) + (6 - vals[2]) + (6 - vals[3]);
      var score = Math.round((total / 25) * 100);
      var box = document.querySelector("[data-ms-result]");
      var scoreEl = document.querySelector("[data-ms-score]");
      var adviceEl = document.querySelector("[data-ms-advice]");
      var labels = window.__msLabels || { score: "Readiness", ready: "Ready", caution: "Reduce size", stop: "Step away" };
      scoreEl.textContent = labels.score + ": " + score + "%";
      adviceEl.textContent = score >= 70 ? labels.ready : (score >= 40 ? labels.caution : labels.stop);
      box.hidden = false;
    });
  }

  /* ---------------- article search ---------------- */
  var searchInput = document.querySelector("[data-search]");
  if (searchInput) {
    var grid = document.querySelector("[data-grid]");
    var cards = grid ? grid.querySelectorAll(".card") : [];
    var count = document.querySelector("[data-search-count]");
    var empty = document.querySelector("[data-empty]");

    var runSearch = function () {
      var q = searchInput.value.trim().toLowerCase();
      var shown = 0;
      for (var i = 0; i < cards.length; i++) {
        var match = !q || cards[i].textContent.toLowerCase().indexOf(q) !== -1;
        cards[i].hidden = !match;
        if (match) shown++;
      }
      if (count) count.textContent = q ? shown + " / " + cards.length : "";
      if (empty) empty.hidden = shown > 0;
    };

    var debounce;
    searchInput.addEventListener("input", function () {
      clearTimeout(debounce);
      debounce = setTimeout(runSearch, 160);
    });
  }

  /* ---------------- demo forms ---------------- */
  Array.prototype.forEach.call(document.querySelectorAll("[data-contact], [data-newsletter]"), function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var email = form.querySelector('input[type="email"]');
      if (email && !email.checkValidity()) {
        email.focus();
        return;
      }
      var ok = form.querySelector(".form-success");
      if (ok) ok.hidden = false;
      form.reset();
    });
  });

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
      var value = this.dataset.filter || "";
      applyFilter(value);
      if (window.history && history.replaceState) {
        var q = value ? "?tag=" + encodeURIComponent(value) : location.pathname;
        history.replaceState(null, "", q);
      }
    });
  }

  /* deep link: /articles/?tag=stoic */
  var preset = "";
  try { preset = new URLSearchParams(location.search).get("tag") || ""; } catch (e) { preset = ""; }
  if (preset) {
    applyFilter(preset);
    var grid = document.querySelector("[data-grid]");
    if (grid) {
      grid.setAttribute("tabindex", "-1");
      grid.scrollIntoView({ block: "start" });
    }
  }

  /* ---------------- print buttons (checklist) ---------------- */
  Array.prototype.forEach.call(document.querySelectorAll("[data-print]"), function (btn) {
    btn.addEventListener("click", function () { window.print(); });
  });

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
