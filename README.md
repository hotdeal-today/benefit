# benefit.infotoday.kr — 인포투데이 혜택

2026년 5060 시니어·부모님을 위한 지원금·감면·환급 36선을 정리한 정적 사이트입니다. GitHub Pages + Cloudflare DNS로 서비스합니다.

## 구조

```
index.html          메인 (검색 + 연령대/가구형태/분야 필터 + 36개 카드 정적 출력)
p/<slug>.html       지원금별 상세 페이지 36개 (자동 생성)
data/benefits.json  모든 데이터의 원본 (지원금 36개 · FAQ · 사이트 설정)
assets/site.css     공통 스타일
assets/site.js      조건 조회·검색·블로그 링크 슬롯
assets/og-benefit.png  공유 카드 이미지
build.py            index.html · p/*.html · sitemap.xml · robots.txt 생성기
make_og.py          og-benefit.png 생성기
sitemap.xml robots.txt ads.txt CNAME favicon.svg 404.html
```

## 고치는 방법

1. `data/benefits.json` 을 고칩니다. (금액·조건·문구·공식 링크·FAQ 모두 여기)
2. `python3 build.py` 를 실행합니다.
3. 바뀐 파일을 커밋·푸시하면 1~2분 뒤 사이트에 반영됩니다.

## 블로그 연계 (예나님 블로그 글 연결)

`data/benefits.json` 의 각 항목에 있는 두 필드에 주소를 넣으면, 상세 페이지의
`공식 신청·조회 바로가기` 아래에 버튼이 자동으로 나타납니다. 값이 비어 있으면
버튼은 표시되지 않습니다.

```json
"blog_url": "https://blog.naver.com/rkwhr83/2239....",
"blogspot_url": "https://all-withyou.blogspot.com/2026/12/....html"
```

`blog_url` → `네이버 블로그에서 신청 방법 보기`
`blogspot_url` → `블로그스팟에서 자세히 보기`

## 새 지원금 추가

`items` 배열에 항목을 하나 더 넣고 `python3 build.py` 를 실행하면
카드·상세 페이지·사이트맵이 함께 갱신됩니다. (slug 는 영문 소문자·하이픈)

## 배포

- 저장소: `hotdeal-today/benefit` (main 브랜치 루트를 그대로 배포)
- 도메인: `benefit.infotoday.kr` (CNAME 파일)
- `ads.txt` · 애드센스 스크립트: `pub-7295173736023787`
- GA4: `G-1MKV51FP6F`
