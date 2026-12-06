/* 인포투데이 혜택 — 조건 조회기·검색 */
(function () {
  "use strict";

  var grid = document.getElementById("grid");
  if (!grid) {
    injectBlogLinks();
    return;
  }

  var cards = Array.prototype.slice.call(grid.querySelectorAll(".bcard"));
  var countEl = document.getElementById("result-count");
  var emptyEl = document.getElementById("empty");
  var searchEl = document.getElementById("q");
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip"));
  var resetBtn = document.getElementById("reset");
  var sideAds = Array.prototype.slice.call(document.querySelectorAll(".sidead[data-cat]"));

  var state = { age: "all", hh: "all", cat: "all", q: "" };

  /* 조회기에서 고른 분야에 따라 오른쪽 사이드바 맨 위 광고를 바꾼다. */
  function syncSideAd() {
    if (!sideAds.length) return;
    var want = state.cat === "all" ? "housing" : state.cat;
    sideAds.forEach(function (ad) {
      ad.hidden = ad.dataset.cat !== want;
    });
  }

  function readQuery() {
    var p = new URLSearchParams(window.location.search);
    var age = p.get("age");
    var hh = p.get("hh");
    var cat = p.get("cat");
    var q = p.get("q");
    if (["60", "65", "75"].indexOf(age) !== -1) state.age = age;
    if (["single", "couple", "low"].indexOf(hh) !== -1) state.hh = hh;
    if (["health", "dental", "living", "housing"].indexOf(cat) !== -1) state.cat = cat;
    if (q) state.q = q.toLowerCase();
    if (state.q && searchEl) searchEl.value = q;
  }

  function syncChips() {
    chips.forEach(function (b) {
      var g = b.dataset.group;
      var on = state[g] === b.dataset.value;
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  function matches(card) {
    var min = parseInt(card.dataset.min || "0", 10);
    if (state.age !== "all" && min > parseInt(state.age, 10)) return false;
    if (state.hh === "single" || state.hh === "couple") {
      if (card.dataset.low === "1") return false;
    }
    if (state.cat !== "all" && card.dataset.cat !== state.cat) return false;
    if (state.q) {
      var hay = card.dataset.text || "";
      var ok = state.q.split(/\s+/).every(function (w) {
        return w ? hay.indexOf(w) !== -1 : true;
      });
      if (!ok) return false;
    }
    return true;
  }

  function apply() {
    var shown = 0;
    cards.forEach(function (card) {
      var ok = matches(card);
      card.hidden = !ok;
      if (ok) shown++;
    });
    if (countEl) countEl.textContent = shown;
    if (emptyEl) emptyEl.classList.toggle("on", shown === 0);
    syncChips();
    syncSideAd();
  }

  chips.forEach(function (b) {
    b.addEventListener("click", function () {
      state[b.dataset.group] = b.dataset.value;
      apply();
    });
  });

  if (searchEl) {
    var t;
    searchEl.addEventListener("input", function () {
      clearTimeout(t);
      t = setTimeout(function () {
        state.q = searchEl.value.trim().toLowerCase();
        apply();
      }, 120);
    });
    var form = searchEl.closest("form");
    if (form) {
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        state.q = searchEl.value.trim().toLowerCase();
        apply();
        var bar = document.getElementById("result-bar");
        if (bar) bar.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    }
  }

  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      state = { age: "all", hh: "all", cat: "all", q: "" };
      if (searchEl) searchEl.value = "";
      apply();
    });
  }

  readQuery();
  apply();

  /* ---------- 상세 페이지: 블로그 링크 슬롯 ---------- */
  function injectBlogLinks() {
    var slot = document.querySelector(".blogslot");
    if (!slot) return;
    var slug = slot.dataset.slug;
    fetch("../data/benefits.json", { credentials: "same-origin" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!data || !data.items) return;
        var item = data.items.filter(function (i) { return i.slug === slug; })[0];
        if (!item) return;
        var made = [];
        if (item.blog_url) {
          made.push('<a class="btn-blog" href="' + item.blog_url + '" target="_blank" rel="noopener">네이버 블로그에서 신청 방법 보기 ↗</a>');
        }
        if (item.blogspot_url) {
          made.push('<a class="btn-blog" href="' + item.blogspot_url + '" target="_blank" rel="noopener">블로그스팟에서 자세히 보기 ↗</a>');
        }
        if (!made.length) return;
        slot.insertAdjacentHTML("beforeend", made.join(" "));
        slot.classList.add("on");
        var hint = slot.parentNode.querySelector(".blog-hint");
        if (hint) hint.hidden = false;
      })
      .catch(function () { /* 링크가 없으면 아무것도 표시하지 않음 */ });
  }

  if (document.querySelector(".blogslot")) injectBlogLinks();
})();
