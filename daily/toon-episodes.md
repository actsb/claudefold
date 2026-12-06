# Verdict Picks Toon: episode list

Art: Google Gemini (gemini-2.5-flash-image) from our scripts, via `scripts/toon_art.py`; lettering and facts by `scripts/webtoon.py`. Recurring cast: Vera (host), Sam and Biscuit (beagle puppy), Jo and her grandmother June.

| Ep | Title | Guide | Panels | Published |
|---|---|---|---|---|
| 1 | The Robot That Can't See You | posts/2026-11-robot-vacuums-without-a-camera | 14 | 2026-11-23 (redrawn 11-24) |
| 2 | A Warm Room for Grandma June | posts/2026-10-dreo-space-heater | 13 | 2026-11-23 (redrawn 11-24) |
| 3 | Who's at the Door, Grandma? | posts/2026-11-video-doorbells-without-a-subscription | 12 | 2026-11-23 (redrawn 11-24) |
| 4 | The Biggest Number on the Box | posts/2026-09-best-robot-vacuums | 13 | 2026-11-24 (improve day); Short 2026-12-05 |
| 5 | Grandma June's Bath Book (Short first) | posts/2026-11-kindle-vs-paperwhite-vs-colorsoft-vs-kobo | 8 | Short 2026-11-25 |
| 6 | Grandma June's Present (Short first) | posts/2026-09-noco-boost-plus-gb40-jump-starter | 9 | Short 2026-11-25 |
| 7 | Grandma June's All-Day Stew (Short first) | posts/2026-10-instant-pot-duo-6-quart | 8 | Short 2026-11-25 |
| 8 | The Number on the Bottom | posts/2026-11-rechargeable-hand-warmer-recalls-2026 | 12 | 2026-11-25 (renumbered from 5 on 11-25: 5–7 went to the Shorts made the same day) |
| 9 | Which Phone, Grandma? | posts/2026-09-best-wireless-earbuds | 12 | 2026-11-26 (improve day) |
| 10 | Twelve Dozen Cookies | posts/2026-11-kitchenaid-classic-vs-artisan-vs-artisan-mini | 12 | 2026-11-27 |
| 11 | Forty Tabs, One Cart | posts/2026-11-black-friday-2026-best-sellers | 9 | 2026-11-27 |
| 12 | Three Kinds of Glasses | posts/2026-09-best-smart-glasses | 12 | 2026-11-29 (improve day) |
| 13 | The Pint That Didn't Fit | posts/2026-11-ninja-creami-vs-deluxe-vs-swirl | 12 | 2026-11-30 |
| 14 | Trackers Pick a Side | posts/2026-09-apple-airtag-2 | 12 | 2026-12-01 (improve day) |
| 15 | Grandma's Snowy Bookshelf | posts/2026-12-humidifier-distilled-water-monthly-cost | 12 | 2026-12-02 |
| 16 | The Ring Under the Lid | posts/2026-09-owala-freesip | 12 | 2026-12-03 (improve day) |
| 17 | Ten Thousand Lux, From Where? | posts/2026-12-sad-lamp-10000-lux-distance | 12 | 2026-12-04 |
| 18 | Biscuit and the Good Couch | posts/2026-09-bissell-little-green | 12 | 2026-12-06 (improve day); Short 2026-12-06 |

Videos (shorts/): ep1.mp4, ep2.mp4, ep3.mp4, ep5.mp4, ep6.mp4, ep7.mp4, ep8.mp4 to ep13.mp4 (built 2026-11-30), ep14.mp4 (built 2026-12-01), ep15.mp4 (built 2026-12-02), ep16.mp4 (built 2026-12-03), ep17.mp4 (built 2026-12-04), ep18.mp4 (built 2026-12-06; YouTube IDs in shorts/youtube-ids.json) (YouTube Shorts, 1080x1920) season1.mp4 (episodes 1-3, 1920x1080, 4:13, chapters) and season2.mp4 (episodes 8-13, 1920x1080, 18:43, chapters, built 2026-11-30; upload request in daily/youtube-upload-2026-11-30.md), each with 11-language subtitles and metadata; Blogger page "Verdict Picks Toon" (brand/pages/toon.html, scripts/toon_page.py).

## 규칙 (운영자 지시, 2026-11-24)
- 쇼츠는 세로(1080×1920), 롱폼은 가로(1920×1080)로 따로 만든다.
- **쇼츠를 롱폼에 그대로 쓰는 것은 금지.** 쇼츠를 이어 붙이거나, 늘리거나, 가로로 옮기기만 한 롱폼은 만들지 않는다. 롱폼은 자체 기획과 대본, 새 16:9 그림, 챕터, 쇼츠에 없는 설명 구간(비교표, 비용, 체크리스트, 살 사람·기다릴 사람·건너뛸 사람과 출처)을 가진다.

2026-11-24: all panels redrawn with Gemini 3 Pro Image and the cast sheets (brand/toon-cast/). Shorts ep1-3 (vertical) rebuilt. Season 1 long-form (landscape, 5:58) built from its own plan, shorts/season1.json, with scripts/toon_season.py.

## 쇼츠 기획 원칙 v2 (2026-12-06, 채널 데이터 진단: `research/youtube-retention-2026-12-06.md`)
쇼츠의 성패는 "피드에서 넘기지 않고 보느냐"로 정해집니다. 조회의 90%가 Shorts 피드에서 나오고, 썸네일과 제목은 거의 보이지 않습니다. 지금까지의 Toon 쇼츠(v1) 수치는 다음과 같습니다.
- 평균 시청 비율 21~44%, 4~12초 구간에서 이탈합니다.
- 업로드 이틀 뒤 노출이 0이 됩니다.
- 1,142회 조회에 공유 0, 구독 0입니다.
- 미국 조회는 4%뿐입니다(인도네시아·우즈베키스탄·카자흐스탄·브라질이 더 많음).

**1. 쇼츠 전용 대본 (블로그 웹툰을 줄이지 않는다)**
- 쇼츠 전용으로 기획한 8~9컷 회차(ep6, ep7)는 길이 20% 지점 유지율이 68~71%였습니다. 블로그 웹툰 12~13컷을 그대로 옮긴 회차(ep2, ep3)는 30~42%였습니다.
- 그래서 쇼츠는 웹툰에서 고른 7~9컷, 25~35초로 만듭니다. 수치 카드는 1장만 씁니다. 나머지 수치는 글로 보냅니다.

**2. 첫 3초**
- 0초에 갈등 장면을 보여 주고 질문 한 줄을 띄웁니다(예: "GRANDMA, NO!", "NOT AN IPHONE?!").
- 첫 대사는 문제 한가운데에서 시작합니다.
- "Saturday at the park", "Thanksgiving night" 같은 배경 설명은 첫 세 컷에 넣지 않습니다.
- 표지 다음 컷도 긴장을 이어 갑니다. 차분한 풍경 컷이 오면 이탈합니다.

**3. 화면 (`toon_shorts.py` v2)**
- 그림은 폭 전체로 씁니다.
- 대사는 3~4단어씩 큰 자막으로 넣습니다. 영어가 모국어가 아닌 시청자도 따라갈 수 있게 하기 위해서입니다.
- 위아래 글자 띠는 넣지 않습니다.
- 컷은 2~3초마다 바꿉니다.

**4. 끝과 반복**
- 마지막 대사는 첫 장면의 질문으로 다시 이어집니다. 그러면 반복 재생이 쌓입니다.
- 끝에 공유 유도 한 줄을 넣습니다(예: "Send this to whoever buys Grandma's gifts"). 지금까지 공유가 0이었습니다.

**5. 주제**
- 채널은 Verdict Picks(구매 함정, 리콜, 가격)만 다룹니다. 8~9월의 AI 영상 13편은 2026-12-06에 일부 공개로 돌렸습니다. 되돌릴 수 있습니다.
- 할인 행사에 묶인 회차(예: ep11 블랙프라이데이)는 그 시기에만 냅니다.

**6. 업로드**
- 하루 2편, 뉴욕 오전 11시와 오후 6시에 올립니다.
- 한 번에 여러 편을 몰아 올리지 않습니다. 11/24에 3~4편을 한꺼번에 올렸을 때 ep1·ep5는 Shorts 피드 노출이 0이었습니다.

**7. 매주 확인 (API로 확인할 수 있음)**
- 공개 48시간 뒤 다음 수치를 `research/`에 기록합니다.
  - `engagedViews/views`
  - `averageViewPercentage`
  - 길이 20% 지점 유지율
  - 공유 수와 구독 증가
  - 미국 비중
- 목표는 평균 시청 비율 60% 이상, 20% 지점 유지율 70% 이상, 공유 1% 이상입니다.
- 미국 비중이 계속 10% 미만이면 운영자와 상의합니다. 11개 언어 제목 가운데 hi/id/vi를 빼 보는 실험이 후보입니다(번역 제목이 영어 음성을 못 알아듣는 지역에 테스트 노출을 유도할 수 있음).
