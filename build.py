#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""benefit.infotoday.kr 정적 사이트 생성기.

data/benefits.json 하나만 고치고 이 파일을 실행하면
index.html, p/*.html, sitemap.xml, robots.txt, ads.txt, CNAME 이 다시 만들어집니다.

    python3 build.py
"""
import json
import os
import re
import shutil
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = ROOT
DATA_PATH = os.path.join(SITE_DIR, "data", "benefits.json")
P_DIR = os.path.join(SITE_DIR, "p")

with open(DATA_PATH, encoding="utf-8") as f:
    DATA = json.load(f)

SITE = DATA["site"]
HOST = SITE["host"]
NAME = SITE["name"]
UPDATED = SITE["updated"]
UPDATED_DOT = UPDATED.replace("-", ".")
CSS_VER = "20261206g"
GA = SITE["ga"]
ADSENSE = SITE["adsenseClient"]
CATS = {c["key"]: c for c in DATA["categories"]}
ITEMS = DATA["items"]

NAV = [
    ("/", "지원금 전체", False),
    ("/?cat=health", "병원비·건강", True),
    ("/?cat=living", "생활비·연금", True),
    ("/?cat=housing", "주거·이사", True),
]

# 메인·상세 공통 3단 시니어 배너
PROMOS = [
    {
        "cls": "p1",
        "brand": "더리본",
        "title": "가전결합상조",
        "line": "가전 교체 시기와 상조 준비를 함께 확인하십시오",
        "domain": "dbdbdeep.com",
        "cta": "안내 보기",
        "href": "https://dbdbdeep.com/ma/link.php?lncd=S00282606BC06119165J",
    },
    {
        "cls": "p2",
        "brand": "텔몬",
        "title": "파크골프홈",
        "line": "가까운 파크골프장과 용품 정보 보기",
        "domain": "dbdbdeep.com",
        "cta": "둘러보기",
        "href": "https://dbdbdeep.com/ma/link.php?lncd=S00282504RC06119176C",
    },
    {
        "cls": "p3",
        "brand": "쿠팡",
        "title": "시니어 효도템",
        "line": "부모님 건강 선물, 침향환 모아 보기",
        "domain": "link.coupang.com",
        "cta": "구경하기",
        "href": "https://link.coupang.com/a/je0xUfPtcW",
    },
]

# 오른쪽 사이드바 맨 위 — 조회기에서 고른 분야에 따라 바뀌는 광고
SIDE_ADS = [
    {
        "cat": "health",
        "kicker": "병원비·건강 분야",
        "title": "무릎 보호대",
        "line": "계단 오르내릴 때 무릎이 불편하다면",
        "domain": "link.coupang.com",
        "cta": "쿠팡에서 보기",
        "href": "https://link.coupang.com/a/je0xUigW1A",
    },
    {
        "cat": "dental",
        "kicker": "치과·보청기 분야",
        "title": "임플란트 급여 안내",
        "line": "만 65세 이상 평생 2개, 본인부담 30%",
        "domain": "nhis.or.kr",
        "cta": "공단에서 확인",
        "href": "https://www.nhis.or.kr",
    },
    {
        "cat": "living",
        "kicker": "생활비·연금 분야",
        "title": "텔몬 파크골프홈",
        "line": "가까운 파크골프장과 용품 정보",
        "domain": "dbdbdeep.com",
        "cta": "둘러보기",
        "href": "https://dbdbdeep.com/ma/link.php?lncd=S00282504RC06119176C",
    },
    {
        "cat": "housing",
        "kicker": "주거·이사 분야",
        "title": "더리본 가전결합상조",
        "line": "이사·가전 교체 시기와 상조 준비",
        "domain": "dbdbdeep.com",
        "cta": "안내 보기",
        "href": "https://dbdbdeep.com/ma/link.php?lncd=S00282606BC06119165J",
    },
]

SENT_SPLIT = re.compile(r"(?<=[.!?])\s+")


def sent_lines(text):
    """마침표로 끝나는 문장마다 줄을 바꾼다. (숫자 사이 마침표는 띄어쓰기가 없어 걸리지 않음)

    각 문장을 block span(.sl)으로 감싸 문장 사이에 여백을 둔다. 모바일에서 한 문장씩
    끊어 읽기 쉽게 하기 위한 처리이며, 줄바꿈 위치는 기존과 같다.
    """
    t = escape(text).strip()
    parts = [p for p in SENT_SPLIT.split(t) if p]
    return "".join('<span class="sl">%s</span>' % p for p in parts)


def promo_block(extra_class=""):
    cards = "\n".join(
        """      <a class="pbanner %s" href="%s" target="_blank" rel="noopener sponsored">
        <span class="pb-ad">광고</span>
        <span class="pb-brand">%s</span>
        <strong class="pb-title">%s</strong>
        <span class="pb-line">%s</span>
        <span class="pb-foot"><span class="pb-url">%s</span><span class="pb-cta">%s</span></span>
      </a>"""
        % (p["cls"], p["href"], escape(p["brand"]), escape(p["title"]), escape(p["line"]), p["domain"], escape(p["cta"]))
        for p in PROMOS
    )
    return """<section class="promos%s" aria-label="시니어 생활 제안">
  <div class="promos-head">
    <h2>함께 보면 좋은 시니어 생활 정보</h2>
    <span class="promos-sub">아래 배너는 광고·제휴 링크입니다</span>
  </div>
  <div class="pgrid">
%s
  </div>
  <p class="promos-note">위 배너는 광고·제휴 링크입니다. 배너를 통해 상품을 구매하거나 상담을 신청하면 일정액의 수수료를 받을 수 있습니다.<br> 상품 조건과 계약 내용은 해당 판매처에서 확인하십시오.</p>
</section>""" % ((" " + extra_class) if extra_class else "", cards)


def sidebar():
    ads = "\n".join(
        """    <a class="sidead" data-cat="%s"%s href="%s" target="_blank" rel="noopener sponsored">
      <span class="ad-tag">AD</span>
      <span class="ad-kicker">%s</span>
      <span class="ad-title">%s</span>
      <span class="ad-line">%s</span>
      <span class="ad-foot">%s<span class="ad-cta">%s</span></span>
    </a>"""
        % (
            a["cat"],
            "" if a["cat"] == "housing" else " hidden",
            a["href"],
            escape(a["kicker"]),
            escape(a["title"]),
            escape(a["line"]),
            a["domain"],
            escape(a["cta"]),
        )
        for a in SIDE_ADS
    )
    return """  <aside class="side" aria-label="추천 정보">
    <div class="sblock">
      <div class="shead"><b>관심 분야 광고</b><span>분야를 고르면 바뀝니다</span></div>
%s
    </div>

    <a class="slink" href="https://www.infotoday.kr/" target="_blank" rel="noopener">
      <span class="top"><span class="ico">📰</span>인포투데이 경제</span>
      <span class="line">매일 아침 경제 지표와 생활 금융을 정리한 블로그스팟입니다.</span>
      <span class="url">www.infotoday.kr</span>
    </a>

    <a class="slink" href="https://blog.naver.com/all-withyou" target="_blank" rel="noopener">
      <span class="top"><span class="ico">✍️</span>네이버 경제 블로그</span>
      <span class="line">지원금·연말정산·앱테크를 직접 써 본 기록을 정리합니다.</span>
      <span class="url">blog.naver.com/all-withyou</span>
    </a>

    <div class="sblock aff">
      <div class="shead"><b>오늘의 제휴</b></div>
      <a href="https://hotdeal-today.github.io/hotdeal/" target="_blank" rel="noopener">
        <span class="a-top"><span aria-hidden="true">🔥</span>오늘의 핫딜</span>
        <span class="a-url">hotdeal-today.github.io/hotdeal</span>
      </a>
      <a href="https://link.coupang.com/a/AF7540170" target="_blank" rel="noopener sponsored">
        <span class="a-top"><span aria-hidden="true">🧺</span>쿠팡 생활가전</span>
        <span class="a-url">link.coupang.com</span>
      </a>
      <p class="note">쿠팡 파트너스·제휴 마케팅 활동의 일환으로 일정액의 수수료를 받을 수 있습니다.</p>
    </div>
  </aside>""" % ads


def age_label(min_age):
    if min_age < 30:
        return "연령 제한 없음"
    return "만 %d세 이상 대상" % min_age


def head(title, description, canonical, og_image=True, jsonld=None, rel=""):
    og = ""
    if og_image:
        og = (
            '<meta property="og:image" content="%s/assets/og-benefit.png">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            '<meta property="og:image:alt" content="%s">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            '<meta name="twitter:image" content="%s/assets/og-benefit.png">\n'
            % (HOST, escape(NAME + " — " + SITE["tagline"]), HOST)
        )
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(
            jsonld, ensure_ascii=False, indent=1
        )
    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="naver-site-verification" content="7047118089cc7a68fd8d11f83127279084f29031" />
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#FAF7F0">
<meta name="google-adsense-account" content="{adsense}">
<meta name="format-detection" content="telephone=no">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{name}">
<meta property="og:locale" content="ko_KR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
{og}<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="preload" as="style" href="{rel}assets/site.css?v={cssv}">
<link rel="stylesheet" href="{rel}assets/site.css?v={cssv}">
<script async src="https://www.googletagmanager.com/gtag/js?id={ga}"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
gtag('js',new Date());gtag('config','{ga}');
</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={adsense}" crossorigin="anonymous"></script>
{ld}</head>
<body>
<a class="skip" href="#main">본문으로 바로가기</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="{home}"><span class="mark">혜</span><span>{name}<small>5060 부모님 지원금</small></span></a>
    <nav class="site-nav" aria-label="주요 메뉴">
      {nav}
    </nav>
  </div>
</header>
""".format(
        title=escape(title),
        desc=escape(description),
        rel=rel,
        home=rel if rel else "./",
        canonical=canonical,
        og=og,
        ld=ld,
        adsense=ADSENSE,
        ga=GA,
        cssv=CSS_VER,
        name=NAME,
        nav="\n      ".join(
            '<a href="%s"%s>%s</a>' % ((rel or "./") if h == "/" else rel + h.lstrip("/"), ' class="hide-sm"' if hide else "", escape(t))
            for h, t, hide in NAV
        ),
    )


def footer(rel=""):
    return """
<footer>
  <div class="wrap">
    <span>© 2026 {name}</span>
    <span>업데이트 {upd}</span>
    <a href="https://trip.infotoday.kr/">인포투데이 트래블</a>
    <a href="https://news.infotoday.kr/">인포투데이 뉴스</a>
    <a href="https://coupon.infotoday.kr/">여행 할인쿠폰</a>
    <span class="copy">정부 공식 사이트가 아닌 정보 안내 사이트입니다.</span>
  </div>
</footer>
<script src="{rel}assets/site.js" defer></script>
</body>
</html>
""".format(name=NAME, upd=UPDATED_DOT, rel=rel)


def card_html(item, idx, prefix=""):
    return """      <article class="bcard" data-min="{minage}" data-low="{low}" data-cat="{cat}"
        data-text="{text}">
        <div class="bcard-top">
          <span class="bcat">{catlabel}</span>
          <span class="badge {badgeclass}">{badge}</span>
        </div>
        <h3><a href="{prefix}p/{slug}.html">{title}</a></h3>
        <p class="bcard-sum">{summary}</p>
        <div class="bcard-benefit"><span>지원 내용</span><strong>{benefit}</strong></div>
        <p class="bcard-who">대상 · {who}</p>
        <a class="bcard-more" href="{prefix}p/{slug}.html">자세히 보기</a>
      </article>""".format(
        prefix=prefix,
        slug=item["slug"],
        title=escape(item["title"]),
        summary=sent_lines(item["summary"]),
        benefit=escape(item["benefit"]),
        who=escape(item["who"]),
        badge=escape(item["badge"]),
        badgeclass=item.get("badgeClass", ""),
        cat=item["cat"],
        catlabel=CATS[item["cat"]]["label"],
        minage=item["minAge"],
        low="1" if item.get("lowOnly") else "0",
        text=escape(
            " ".join(
                [item["title"], item["summary"], item["who"], item["benefit"]]
                + item.get("keywords", [])
            ).lower()
        ),
    )


def build_index():
    url = HOST + "/"
    n = len(ITEMS)
    title = "2026 시니어·생활 지원금 %d개 총정리 | 5060 부모님 지원금·감면·환급" % n
    desc = (
        "2026년 기준 기초연금, 건강보험 본인부담상한제 환급금, 노인장기요양, 치매치료관리비, "
        "임플란트·틀니, 보청기, 전기·가스·통신비 감면, 근로장려금, 국민내일배움카드, "
        "에너지바우처, 주거급여, 주택연금까지 %d개 지원금을 한 화면에서 확인할 수 있습니다. "
        "조건을 고르면 해당 항목만 표시되고, 공식 신청처로 바로 이동합니다." % n
    )
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": NAME,
                "url": url,
                "inLanguage": "ko-KR",
                "description": SITE["description"],
                "publisher": {"@type": "Organization", "name": NAME, "url": url},
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": {"@type": "EntryPoint", "urlTemplate": url + "?q={search_term_string}"},
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "ItemList",
                "name": "2026 시니어·생활 지원금 %d선" % len(ITEMS),
                "numberOfItems": len(ITEMS),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i + 1,
                        "name": it["title"],
                        "url": "%s/p/%s.html" % (HOST, it["slug"]),
                        "description": it["summary"],
                    }
                    for i, it in enumerate(ITEMS)
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                    }
                    for f in DATA["faq"]
                ],
            },
        ],
    }

    age_chips = [("all", "전체"), ("60", "만 60세 이상"), ("65", "만 65세 이상"), ("75", "만 75세 이상")]
    hh_chips = [("all", "전체"), ("single", "1인 단독"), ("couple", "부부 가구"), ("low", "기초·차상위·의료급여")]
    cat_chips = [("all", "전체")] + [(c["key"], "%s %s" % (c["icon"], c["label"])) for c in DATA["categories"]]

    def chips(group, pairs):
        return "\n".join(
            '<button type="button" class="chip" data-group="%s" data-value="%s" aria-pressed="%s">%s</button>'
            % (group, v, "true" if i == 0 else "false", escape(t))
            for i, (v, t) in enumerate(pairs)
        )

    cards = "\n".join(card_html(it, i) for i, it in enumerate(ITEMS))

    faq_html = "\n".join(
        """    <details>
      <summary>%s</summary>
      <div class="a"><p>%s</p></div>
    </details>""" % (escape(f["q"]), sent_lines(f["a"]))
        for f in DATA["faq"]
    )

    body = """<main id="main">
<section class="hero">
  <div class="wrap">
    <p class="eyebrow">2026 5060 시니어·부모님 지원금</p>
    <h1>몰라서 못 받는<br><em>지원금·환급금</em> {n}가지</h1>
    <p class="lede">{lede}</p>
    <ul class="meta"><li>지원금 {n}개</li><li>2026년 공식 기준</li><li>개인정보 입력 없음</li></ul>
    <form class="searchbar" role="search" action="./" method="get">
      <div class="field">
        <span aria-hidden="true">🔍</span>
        <label class="sr-only" for="q">지원금 검색</label>
        <input id="q" name="q" type="search" placeholder="예: 기초연금, 임플란트, 월세" autocomplete="off">
      </div>
      <button type="submit">검색</button>
    </form>
  </div>
</section>

<div class="wrap layout">
  <div class="content">
<section class="finder" aria-labelledby="finder-title">
  <div class="panel">
    <div class="panel-head">
      <span class="tag">1분 조건 조회</span>
      <h2 id="finder-title">내 조건만 고르면 됩니다</h2>
      <p class="note">고른 내용은 서버로 보내지 않고 이 화면 안에서만 계산합니다.</p>
    </div>
    <div class="frow">
      <div class="flabel">연령대</div>
      <div class="chips" role="group" aria-label="연령대 선택">
        {age}
      </div>
    </div>
    <div class="frow">
      <div class="flabel">가구 형태</div>
      <div class="chips" role="group" aria-label="가구 형태 선택">
        {hh}
      </div>
    </div>
    <div class="frow">
      <div class="flabel">분야</div>
      <div class="chips" role="group" aria-label="분야 선택">
        {cat}
      </div>
    </div>
  </div>
</section>

<section aria-labelledby="list-title">
  <div class="resultbar" id="result-bar">
    <h2 id="list-title">2026 지원금 {n}선</h2>
    <span class="count" aria-live="polite">{n}개 중 <b id="result-count">{n}</b>개 표시</span>
    <button type="button" class="reset" id="reset">조건 초기화</button>
  </div>

  <div class="grid" id="grid">
{cards}
  </div>

  <div class="empty" id="empty">
    <b>조건에 맞는 지원금이 없습니다</b>
    <p>연령대나 분야를 넓히거나 검색어를 짧게 바꿔 다시 확인하십시오.</p>
  </div>
</section>

{promos}

<div class="infostrip">
  <div>
    <h3>내가 받을 수 있는 복지서비스를 한 번에 찾으려면</h3>
    <p>{infostrip}</p>
  </div>
  <a class="btn" href="https://www.bokjiro.go.kr" target="_blank" rel="noopener">복지로에서 확인하기 ↗</a>
</div>

<section class="faq" aria-labelledby="faq-title">
  <h2 id="faq-title">자주 묻는 질문</h2>
  <p class="sub">조회 전에 가장 많이 헷갈리는 다섯 가지를 정리했습니다.</p>
{faq}
</section>

<div class="disclaimer">
  <p><b>기준 안내</b> {disclaimer1}</p>
  <p>{disclaimer2}</p>
</div>
  </div>
{side}
</div>
</main>
""".format(
        n=len(ITEMS),
        age=chips("age", age_chips),
        hh=chips("hh", hh_chips),
        cat=chips("cat", cat_chips),
        cards=cards,
        faq=faq_html,
        promos=promo_block(),
        side=sidebar(),
        lede=sent_lines(
            "기초연금부터 노인장기요양, 치매치료관리비, 전기·가스·통신비 감면, 근로장려금, "
            "국민내일배움카드, 전세보증료 지원까지 %d개 제도를 2026년 기준으로 정리했습니다. "
            "부모님 것과 내 것을 함께 확인하고, 조건을 고르면 해당되는 항목만 표시됩니다." % n
        ),
        infostrip=sent_lines(
            "복지로의 ‘복지멤버십’에 신청해 두면 소득·재산 기준으로 받을 수 있는 복지서비스를 모아서 안내받을 수 있습니다."
        ),
        disclaimer1=sent_lines(
            "이 사이트의 금액과 조건은 2026년 12월 기준 보건복지부, 국민건강보험공단, 복지로, "
            "한국주택금융공사, 한국에너지공단의 공개 자료를 정리한 것입니다. 실제 수급 여부와 금액은 개인의 "
            "소득·재산·건강 상태와 지자체 조례에 따라 달라지므로 최종 확인은 각 기관에 문의하십시오."
        ),
        disclaimer2=sent_lines(
            "이 사이트는 정부 공식 사이트가 아닌 정보 안내 사이트이며, 어떤 지원금도 대신 신청하지 않습니다. "
            "개인정보를 받지 않고, 조회 내용은 브라우저 안에서만 계산됩니다."
        ),
    )

    out = head(title, desc, url, jsonld=jsonld, rel="") + body + footer("")
    with open(os.path.join(SITE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    return url


def build_detail(item):
    url = "%s/p/%s.html" % (HOST, item["slug"])
    title = "%s | 2026 신청 조건·금액·방법 | %s" % (item["title"], NAME)
    desc = (item["summary"] + " " + item["benefit"] + " 2026년 기준 대상, 신청 방법, 공식 신청처를 정리했습니다.")[:180]

    cat_label = CATS[item["cat"]]["label"]
    others = [i for i in ITEMS if i["slug"] != item["slug"]]
    same = [i for i in others if i["cat"] == item["cat"]]
    rest = [i for i in others if i["cat"] != item["cat"]]
    related = (same + rest)[:3]

    checks = "\n".join("          <li>%s</li>" % sent_lines(c) for c in item["checks"])
    sections = "\n".join(
        """      <section>
        <h2>%s</h2>
%s
      </section>"""
        % (
            escape(s["h"]),
            "\n".join(
                '        <p class="step">%s</p>' % sent_lines(p)
                if p.lstrip()[:1] in "①②③④⑤⑥⑦⑧⑨⑩"
                else "        <p>%s</p>" % sent_lines(p)
                for p in s["p"]
            ),
        )
        for s in item["sections"]
    )
    tips_html = ""
    if item.get("tips"):
        tips_html = """      <section>
        <h2>놓치기 쉬운 점</h2>
        <p>%s</p>
      </section>
""" % sent_lines(item["tips"])

    official = "\n".join(
        '        <a class="btn-official" href="%s" target="_blank" rel="noopener noreferrer">%s</a>'
        % (l["url"], escape(l["label"]))
        for l in item["links"]
    )
    faq_html = "\n".join(
        """        <div class="qa">
          <p class="q">Q. %s</p>
          <p class="a">%s</p>
        </div>""" % (escape(f["q"]), sent_lines(f["a"]))
        for f in item["faq"]
    )
    rel_html = "\n".join(
        """        <a class="rlink" href="../p/%s.html"><b>%s</b><span>%s</span></a>"""
        % (r["slug"], escape(r["title"]), escape(r["benefit"]))
        for r in related
    )

    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": item["title"],
                "description": item["summary"],
                "inLanguage": "ko-KR",
                "datePublished": UPDATED,
                "dateModified": UPDATED,
                "mainEntityOfPage": {"@type": "WebPage", "@id": url},
                "author": {"@type": "Organization", "name": NAME, "url": HOST + "/"},
                "publisher": {
                    "@type": "Organization",
                    "name": NAME,
                    "url": HOST + "/",
                    "logo": {"@type": "ImageObject", "url": HOST + "/assets/og-benefit.png"},
                },
                "about": {"@type": "Thing", "name": item["title"]},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "지원금 전체", "item": HOST + "/"},
                    {"@type": "ListItem", "position": 2, "name": cat_label,
                     "item": "%s/?cat=%s" % (HOST, item["cat"])},
                    {"@type": "ListItem", "position": 3, "name": item["title"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                    }
                    for f in item["faq"]
                ],
            },
        ],
    }

    body = """<main id="main">
<div class="wrap">
  <nav class="crumb" aria-label="위치">
    <a href="../">지원금 전체</a><span>›</span><a href="../?cat={cat}">{catlabel}</a><span>›</span>{short}
  </nav>

  <article class="article">
    <header class="article-head">
      <div class="kicker">
        <span class="badge {badgeclass}" style="margin-left:0">{badge}</span>
        <span class="bcat">{catlabel}</span>
        <span class="bcat">· {agelabel}</span>
      </div>
      <h1>{title}</h1>
      <p class="lede">{lede}</p>
      <ul class="metaline">
        <li>2026년 기준</li>
        <li>업데이트 {upd}</li>
        <li>공식 신청처 연결</li>
      </ul>
    </header>

    <div class="factbox">
      <span class="lbl">지원 내용</span>
      <strong class="val">{benefit}</strong>
      <ul>
{checks}
      </ul>
    </div>

    <div class="bodycopy">
{sections}
{tips}
    </div>

    {promos}

    <div class="actionbox">
      <h2>공식 신청·조회 바로가기</h2>
      <div class="btns">
{official}
      </div>
      <div class="blogslot" data-slug="{slug}"></div>
      <p class="blog-hint" hidden style="margin:12px 0 0; font-size:13px; color:#6E6A60">신청 방법을 단계별 사진과 함께 정리한 글입니다.</p>
    </div>

    <div class="note-box"><b>알아둘 사항.</b> {note}</div>

    <section class="dfaq">
      <h2>자주 묻는 질문</h2>
{faq}
    </section>

    <section class="related">
      <h2>함께 확인하면 좋은 지원금</h2>
      <div class="rgrid">
{related}
      </div>
    </section>

    <div class="disclaimer">
      <p><b>기준 안내</b> 이 페이지의 금액과 조건은 2026년 12월 기준 공공기관 공개 자료를 정리한 것입니다. 실제 수급 여부와 금액은 개인의 소득·재산·건강 상태와 지자체 조례에 따라 달라지므로 최종 확인은 각 기관에 문의하십시오.</p>
      <p>이 사이트는 정부 공식 사이트가 아닌 정보 안내 사이트이며, 어떤 지원금도 대신 신청하지 않습니다.</p>
    </div>
  </article>
</div>
</main>
""".format(
        cat=item["cat"],
        catlabel=cat_label,
        short=escape(item["title"]),
        title=escape(item["title"]),
        lede=sent_lines(item["summary"]),
        badge=escape(item["badge"]),
        badgeclass=item.get("badgeClass", ""),
        agelabel=age_label(item["minAge"]),
        upd=UPDATED_DOT,
        benefit=escape(item["benefit"]),
        checks=checks,
        sections=sections,
        tips=tips_html,
        official=official,
        slug=item["slug"],
        note=sent_lines(item["note"]),
        faq=faq_html,
        related=rel_html,
        promos=promo_block("in-article"),
    )

    out = head(title, desc, url, jsonld=jsonld, rel="../") + body + footer("../")
    fn = os.path.join(P_DIR, item["slug"] + ".html")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(out)
    return url


def build_sitemap(urls):
    rows = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>"
        % (u, UPDATED, "daily" if u == HOST + "/" else "weekly", "1.0" if u == HOST + "/" else "0.8")
        for u in urls
    )
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' % rows
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


def build_static():
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % HOST)
    with open(os.path.join(SITE_DIR, "ads.txt"), "w", encoding="utf-8") as f:
        f.write("google.com, pub-7295173736023787, DIRECT, f08c47fec0942fa0\n")
    with open(os.path.join(SITE_DIR, "CNAME"), "w", encoding="utf-8") as f:
        f.write("benefit.infotoday.kr\n")
    with open(os.path.join(SITE_DIR, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            '<rect width="64" height="64" rx="16" fill="#1F5A46"/>'
            '<text x="32" y="43" font-family="Noto Sans CJK KR,Malgun Gothic,sans-serif" '
            'font-size="32" font-weight="700" fill="#FFFFFF" text-anchor="middle">혜</text></svg>'
        )
    notfound = head(
        "페이지를 찾을 수 없습니다 | " + NAME,
        "요청하신 페이지를 찾을 수 없습니다. 지원금 전체 목록에서 다시 확인하십시오.",
        HOST + "/404.html",
        og_image=True,
    ) + """<main id="main"><div class="wrap" style="padding:70px 0 40px; max-width:640px">
  <h1 style="font-size:30px; margin-bottom:12px">페이지를 찾을 수 없습니다</h1>
  <p style="margin:0 0 22px; color:#4A4C44">주소가 바뀌었거나 삭제된 페이지입니다. 지원금 전체 목록에서 다시 찾아보십시오.</p>
  <a class="btn-official" href="./">지원금 전체 보기 ↗</a>
</div></main>""" + footer("")
    with open(os.path.join(SITE_DIR, "404.html"), "w", encoding="utf-8") as f:
        f.write(notfound)


def main():
    if os.path.isdir(P_DIR):
        shutil.rmtree(P_DIR)
    os.makedirs(P_DIR)
    urls = [build_index()]
    for item in ITEMS:
        urls.append(build_detail(item))
    build_static()
    build_sitemap(urls)
    print("index + %d detail pages, %d sitemap urls" % (len(ITEMS), len(urls)))


if __name__ == "__main__":
    main()
