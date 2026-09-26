/* ============================================================
   CheapEC2.com — shared interactions
   Vanilla JS, no dependencies.
   - Hourly / Monthly price toggle (monthly = hourly x 730 est.)
   - Sortable pricing tables (click column headers)
   - Sticky nav: mobile menu, dropdowns, outside-click, Esc
   - Scroll reveal (respects prefers-reduced-motion)
   - Footer year
   ============================================================ */
(function () {
  "use strict";

  var $ = function (sel, ctx) { return (ctx || document).querySelectorAll(sel); };

  function fmtUSD(n, dp) {
    return "$" + n.toFixed(dp).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }

  /* ---------- Hourly / Monthly toggle ---------- */
  function initToggles() {
    $(".switch").forEach(function (sw) {
      var targetSel = sw.getAttribute("data-target");
      if (!targetSel) return;
      var table = document.querySelector(targetSel);
      if (!table) return;
      var note = document.querySelector('[data-unit-note="' + targetSel + '"]');

      sw.addEventListener("click", function (e) {
        var btn = e.target.closest("button");
        if (!btn || !sw.contains(btn)) return;
        var unit = btn.getAttribute("data-unit");
        if (!unit) return;
        $("button", sw).forEach(function (b) {
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        var monthly = unit === "m";
        table.querySelectorAll("tr").forEach(function (tr) {
          tr.querySelectorAll("[data-od]").forEach(function (td) {
            var v = parseFloat(td.getAttribute("data-od"));
            td.textContent = monthly ? fmtUSD(v * 730, 2) : fmtUSD(v, 4);
          });
          tr.querySelectorAll("[data-h]").forEach(function (td) {
            var v = parseFloat(td.getAttribute("data-h"));
            td.textContent = monthly ? fmtUSD(v * 730, 2) : fmtUSD(v, 4);
          });
        });
        if (note) note.textContent = monthly
          ? "per month (est. 730 hours)"
          : "per hour (on-demand)";
      });
    });
  }

  /* ---------- Sortable tables ---------- */
  function initSortable() {
    $("table[data-sortable]").forEach(function (table) {
      var thead = table.querySelector("thead");
      if (!thead) return;
      thead.querySelectorAll("th[data-key]").forEach(function (th) {
        var key = th.getAttribute("data-key");
        var type = th.getAttribute("data-type") || "str";
        th.classList.add("sortable");
        th.setAttribute("tabindex", "0");
        th.setAttribute("role", "button");
        th.setAttribute("aria-label", "Sort by " + th.textContent.trim());

        var apply = function (dir) {
          var tbody = table.querySelector("tbody");
          var rows = Array.prototype.slice.call(tbody.querySelectorAll("tr"));
          rows.sort(function (a, b) {
            var ta = a.querySelector('[data-sort="' + key + '"]');
            var tb = b.querySelector('[data-sort="' + key + '"]');
            var va = ta ? ta.getAttribute("data-sort") : a.cells[th.cellIndex] ? a.cells[th.cellIndex].textContent.trim() : "";
            var vb = tb ? tb.getAttribute("data-sort") : b.cells[th.cellIndex] ? b.cells[th.cellIndex].textContent.trim() : "";
            var res;
            if (type === "num") {
              res = (parseFloat(va) || 0) - (parseFloat(vb) || 0);
            } else {
              res = String(va).localeCompare(String(vb), undefined, { numeric: true });
            }
            return dir === "desc" ? -res : res;
          });
          rows.forEach(function (r) { tbody.appendChild(r); });
          thead.querySelectorAll("th[data-key]").forEach(function (h) {
            h.setAttribute("aria-sort", h === th ? (dir === "asc" ? "ascending" : "descending") : "none");
          });
        };

        var cycle = function () {
          var cur = th.getAttribute("aria-sort");
          if (cur === "ascending") apply("desc");
          else apply("asc");
        };
        th.addEventListener("click", cycle);
        th.addEventListener("keydown", function (e) {
          if (e.key === "Enter" || e.key === " ") { e.preventDefault(); cycle(); }
        });
      });
    });
  }

  /* ---------- Nav: burger, dropdowns, outside click ---------- */
  function initNav() {
    var burger = document.querySelector(".nav-burger");
    var links = document.querySelector(".nav-links");
    if (burger && links) {
      burger.addEventListener("click", function () {
        var open = links.classList.toggle("open");
        burger.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }
    document.querySelectorAll(".nav-item > .nav-link").forEach(function (link) {
      link.addEventListener("click", function () {
        var item = link.parentElement;
        if (item) item.classList.toggle("open");
      });
    });
    document.addEventListener("click", function (e) {
      var inNav = e.target.closest(".nav");
      if (inNav) return;
      document.querySelectorAll(".nav-item.open").forEach(function (n) { n.classList.remove("open"); });
      if (links) links.classList.remove("open");
      if (burger) burger.setAttribute("aria-expanded", "false");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        document.querySelectorAll(".nav-item.open").forEach(function (n) { n.classList.remove("open"); });
        if (links) links.classList.remove("open");
        if (burger) burger.setAttribute("aria-expanded", "false");
      }
    });
    // hash links close the mobile menu after navigation
    links && links.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        links.classList.remove("open");
        if (burger) burger.setAttribute("aria-expanded", "false");
        document.querySelectorAll(".nav-item.open").forEach(function (n) { n.classList.remove("open"); });
      });
    });
  }

  /* ---------- Scroll reveal ---------- */
  function initReveal() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var els = $(".reveal");
    if (!els.length || !("IntersectionObserver" in window)) {
      els.forEach(function (el) { el.classList.add("in"); });
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    els.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Footer year ---------- */
  function initYear() {
    $("[data-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initToggles();
    initSortable();
    initNav();
    initReveal();
    initYear();
  });
})();
