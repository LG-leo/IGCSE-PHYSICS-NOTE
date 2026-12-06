/* site.js — theme, sidebar, in-page TOC spy, full-text search (substring, CJK friendly) */
(function () {
  var root = document.documentElement;
  var KEY = "igcse-theme";
  var saved = localStorage.getItem(KEY);
  if (saved) root.setAttribute("data-theme", saved);
  else root.setAttribute("data-theme", "dark");

  var t = document.getElementById("themeToggle");
  if (t) t.addEventListener("click", function () {
    var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    localStorage.setItem(KEY, next);
  });

  var nav = document.getElementById("navToggle");
  if (nav) nav.addEventListener("click", function () {
    document.body.classList.toggle("navopen");
  });

  document.addEventListener("click", function (e) {
    if (document.body.classList.contains("navopen") &&
        !e.target.closest("#sidebar") && !e.target.closest("#navToggle")) {
      document.body.classList.remove("navopen");
    }
  });

  /* TOC scroll spy */
  var tocLinks = [].slice.call(document.querySelectorAll(".toc a"));
  if (tocLinks.length) {
    var heads = tocLinks.map(function (a) {
      return document.getElementById(decodeURIComponent(a.getAttribute("href").slice(1)));
    });
    var spy = function () {
      var y = window.scrollY + 120, idx = 0;
      for (var i = 0; i < heads.length; i++) {
        if (heads[i] && heads[i].offsetTop <= y) idx = i;
      }
      tocLinks.forEach(function (a, i) { a.classList.toggle("active", i === idx); });
    };
    window.addEventListener("scroll", spy, { passive: true });
    spy();
  }

  /* search */
  var q = document.getElementById("q"), box = document.getElementById("results");
  if (!q || !box) return;
  var data = null, loading = false, sel = -1;

  function load(cb) {
    if (data) return cb();
    if (loading) return;
    loading = true;
    fetch("search.json").then(function (r) { return r.json(); }).then(function (j) {
      data = j; loading = false; cb();
    }).catch(function () { loading = false; });
  }

  function esc(s) {
    return s.replace(/[&<>]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]; });
  }

  function mark(text, needle) {
    var i = text.toLowerCase().indexOf(needle);
    if (i < 0) return esc(text);
    return esc(text.slice(0, i)) + "<mark>" + esc(text.slice(i, i + needle.length)) + "</mark>" +
           esc(text.slice(i + needle.length));
  }

  function run() {
    var needle = q.value.trim().toLowerCase();
    sel = -1;
    if (needle.length < 1) { box.hidden = true; return; }
    load(function () {
      var hits = [], seen = {};
      for (var i = 0; i < data.length; i++) {
        var d = data[i];
        var hay = (d.t + " " + d.h + " " + d.x).toLowerCase();
        if (hay.indexOf(needle) < 0) continue;
        var k = d.u + "|" + d.h;
        if (seen[k]) continue;
        seen[k] = 1;
        hits.push(d);
        if (hits.length >= 40) break;
      }
      if (!hits.length) {
        box.innerHTML = '<div class="r-x" style="padding:10px">无结果：' + esc(q.value) + "</div>";
        box.hidden = false;
        return;
      }
      box.innerHTML = hits.slice(0, 25).map(function (d) {
        return '<a href="' + d.u + '"><div class="r-t">' + mark(d.t, needle) +
               '</div><div class="r-h">' + mark(d.h, needle) + '</div><div class="r-x">' +
               mark(d.x, needle) + "</div></a>";
      }).join("");
      box.hidden = false;
      box.querySelectorAll("a").forEach(function (a) {
        a.addEventListener("click", function () { box.hidden = true; q.value = ""; });
      });
    });
  }

  q.addEventListener("focus", function () { load(function () { }); });
  q.addEventListener("input", run);
  q.addEventListener("keydown", function (e) {
    var links = [].slice.call(box.querySelectorAll("a"));
    if (e.key === "Escape") { box.hidden = true; q.blur(); return; }
    if (!links.length) return;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      sel += e.key === "ArrowDown" ? 1 : -1;
      if (sel < 0) sel = links.length - 1;
      if (sel >= links.length) sel = 0;
      links.forEach(function (a, i) { a.classList.toggle("sel", i === sel); });
      links[sel].scrollIntoView({ block: "nearest" });
    }
    if (e.key === "Enter") {
      e.preventDefault();
      (links[sel] || links[0]).click();
    }
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".searchbox")) box.hidden = true;
  });
})();
