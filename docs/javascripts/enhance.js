/* Small enhancements: label the kinds of <details> blocks, caption figures,
   and keep a private progress tracker in the browser (localStorage only). */
(function () {
  var KEY = "mfair-progress-v1";
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  function dayId(href) {
    var m = (href || "").match(/weeks\/(week-\d\d)[^/]*\/(day-\d)-/);
    return m ? m[1] + "/" + m[2] : null;
  }
  function allDays() {
    var seen = {}, out = [];
    document.querySelectorAll(".md-nav__link[href]").forEach(function (a) {
      var id = dayId(a.getAttribute("href"));
      if (id && !seen[id]) { seen[id] = 1; out.push({ id: id, a: a }); }
    });
    return out;
  }
  function currentDay() { return dayId(location.pathname); }

  function enhance() {
    document.querySelectorAll("details > summary").forEach(function (s) {
      var t = s.textContent.trim().toLowerCase(), d = s.parentElement;
      if (t.indexOf("teacher") === 0) d.classList.add("mf-teacher");
      else if (t === "solution" || t === "answers" || t === "answer") d.classList.add("mf-solution");
    });
    document.querySelectorAll(".md-typeset p > em:only-child").forEach(function (e) {
      if (/^Figure\s/.test(e.textContent)) e.parentElement.classList.add("mf-caption");
    });
    var data = load(), days = allDays(), done = 0;
    days.forEach(function (d) {
      var ok = !!data[d.id];
      d.a.classList.toggle("mf-done", ok);
      if (ok) done++;
    });
    var cur = currentDay();
    var h1 = document.querySelector(".md-content h1");
    if (cur && h1 && !document.querySelector(".mf-complete")) {
      var b = document.createElement("button");
      b.className = "mf-complete"; b.type = "button";
      var paint = function () { b.textContent = data[cur] ? "Completed. Click to undo" : "Mark this day complete"; b.classList.toggle("on", !!data[cur]); };
      b.onclick = function () { if (data[cur]) delete data[cur]; else data[cur] = Date.now(); save(data); paint(); enhance(); };
      paint(); h1.insertAdjacentElement("afterend", b);
    }
    var bar = document.querySelector("[data-mf-progress]");
    if (bar && days.length) {
      bar.querySelector(".mf-bar > span").style.width = (100 * done / days.length) + "%";
      bar.querySelector(".mf-count").textContent = done + " of " + days.length + " days complete";
    }
    document.querySelectorAll("[data-mf-week]").forEach(function (el) {
      var w = el.getAttribute("data-mf-week"), n = 0, t = 0;
      days.forEach(function (d) { if (d.id.indexOf("week-" + w) === 0) { t++; if (data[d.id]) n++; } });
      if (t) el.textContent = n + "/" + t + " days";
    });
  }
  if (window.document$) document$.subscribe(enhance); else document.addEventListener("DOMContentLoaded", enhance);
})();
