# profhlab.com 성장 기획서: 검색, AI 추천, 유튜브 (매일 갱신)

작성 2026-12-30 23:15 KST. owner 요청(2026-12-30 22:52 KST): "바로 진행하고, 인기 사이트를 심층분석해서 검색이나 AI 추천으로 이어지는 방안을 적용, 매일 새벽 분석·개선 루틴, 유튜브 채널 연계".
앞선 기획서: `rebuild_2026-12-30.md`(전면 개편), `growth_revenue_strategy_2026-12-29.md`(수익 전략). 이 문서가 최신 실행 기준이다.

## 1. 출발점 (2026-12-30 측정)
| 항목 | 값 | 출처 |
|---|---|---|
| Google AI 답변 화면(AI Overviews, AI Mode)에서 온 클릭 | 3개월 241회, 노출 18,300회, 클릭률 1.3% | Search Console "Generative AI features" (9/29~12/28) |
| AI 노출 상위 | samsung-tv 2,125 / outlook 1,844 / what-does-25-travel 1,220 / youtube 685 / iphone-photos 676 / kindle 577 / google-maps 558 | 같은 보고서 |
| 10/1 이후 검색 방문 | DuckDuckGo 1,223 / Google 924 / Bing 248 / ChatGPT 37 / Perplexity 8 / Gemini 4 | GA4 |
| 12월 방문 상위 글 | google-maps 480 / grok-in-tesla 229 / samsung-tv 224 / spotify 208 | GA4 |
| 개편 뒤 초록 버튼(Verdict Picks) 클릭 | 0회 (12/30 02~20시) | GA4 |
| 유튜브 | 구독 6명, 공개 영상 57편, 쇼츠 49편 합계 7,860회. 설명에 profhlab.com 링크 0편 | YouTube |
| 애드센스 | 승인 전 (owner가 재신청 버튼을 눌러야 함) | AdSense |

## 2. 인기 사이트와 AI 인용 연구에서 배운 것
| 배운 것 | 근거 | 우리 적용 |
|---|---|---|
| 질문 제목 바로 아래 20~25단어의 답이 있는 글이 ChatGPT 인용의 72.4%, 직접 만든 자료가 있는 글이 52.2% | Search Engine Land 분석 | 비교 페이지 10개에 "지금 살 만한 것", "적정 가격" 질문·답 추가. 가격표에서 자동으로 만들어짐 |
| 순위·비교 목록이 AI 인용의 63% | Evertune 후원 연구(후원 자료라 참고만) | 비교표 유지, 새 비교 페이지 우선 |
| Google AI 답변은 일반 검색 기준과 같다. llms.txt나 특별한 마크업은 필요 없다. 비슷한 글 대량 생산은 금지 | Google AI optimization guide | 새 글 양보다 기존 글 개선. llms.txt는 다른 AI용으로만 켬 |
| AI가 인용하는 유튜브의 94%는 긴 영상, 쇼츠는 5.7% | Digiday / OtterlyAI | 쇼츠는 알리는 용도, 긴 영상은 인용되는 용도로 나눔 |
| 쇼츠 설명과 댓글의 링크는 눌리지 않는다. 채널 프로필 링크와 긴 영상 설명은 눌린다 | YouTube 고객센터 | 채널 첫 링크를 profhlab.com/watch로 |
| ChatGPT 검색에 나오려면 OAI-SearchBot을 막지 않아야 한다 | OpenAI 봇 안내 | 막지 않음 확인(200 응답) |

## 3. 적용한 것 (2026-12-30 22:55~23:13 KST)
1. 방문 많은 글 85편("AI 끄기" 글과 Alexa, 로봇청소기 글 등)에 사진·설명·초록 버튼이 있는 비교 안내 카드(`div.cmp-card`)를 두 번째 소제목 앞에 넣음. 예전 작은 링크 상자(`cmp-link`)와 `vp-bridge` 상자는 카드 하나로 합침. 제목과 주소는 그대로.
   연결: TV·영상 앱 → /compare/tvs/, 스피커·음악 → /compare/smart-speakers/, 킨들 → /compare/e-readers/, 초인종 → /compare/video-doorbells/, 쇼핑 앱 → /compare/prices/, 나머지 → /compare/ai-ads-fees/
2. 비교 페이지 10개에 질문·답 구간, 그중 7개에 유튜브 영상과 영상 정보(VideoObject).
3. 새 페이지 https://profhlab.com/watch/ (id 15373): 쇼츠 35편의 질문, 글 답변, 비교 페이지 연결. 긴 영상 6편. 메뉴 More와 첫 화면에서 연결.
4. 유튜브 채널 첫 링크 = profhlab.com/watch, 채널 소개에 두 주소 추가.
   긴 영상 5편(시즌 1, 2, 4, 5, 6) 설명 맨 위에 눌리는 링크 두 줄, 로봇청소기 쇼츠 2편에 비교 주소를 넣음. 나머지 10편은 유튜브 하루 한도 때문에 12/31 22:45 KST에 이어서 함.
5. llms.txt 켬(AIOSEO). 사이트 한 줄 소개의 "tested" 표현을 사실에 맞게 고침.
6. IndexNow 자동 알림(WPCode 15361): 공개 글·페이지를 고치면 약 5분 뒤 Bing 쪽에 알림. 첫 101개 접수(응답 200). 상태: `GET /wp-json/profhlab/v1/indexnow` (로그인 필요).
7. Search Console의 "Search generative AI" 설정은 상위 속성에서 물려받는 상태이고 AI 노출이 실제로 잡히므로 바꾸지 않음.

되돌리기: 글은 WordPress 리비전, 페이지는 `compare/site_r4.js`로 다시 만들기, 자동 알림은 WPCode 15361 끄기.

## 4. 유튜브와 사이트를 잇는 구조
쇼츠(실수 하나를 만화로) → 채널 첫 링크 → /watch/에서 글 답변 → 비교 페이지 → Verdict Picks 구매 글.
반대 방향: 비교 페이지의 영상 → 채널. 시청자 질문은 /ask/에서 글로 답하고, 좋은 질문은 다음 쇼츠 소재로 쓴다.
다음 단계: 사이트에서 이미 검색이 증명된 주제("AI 끄기")로 쇼츠와 6~8분 영상을 만든다. 첫 소재는 방문 1위인 Google Maps(대본: `daily_growth/short_script_google_maps.md`).

## 5. 매일 새벽 루틴 (05:17 KST)
**매일 하는 것**
1. 숫자 읽기: 방문(출처별, 글별), Search Console 웹 검색과 AI 답변 보고서, 카드 → 비교 페이지 → Verdict Picks 클릭, /watch/ 방문, AI 서비스 유입.
2. 상태 확인: 첫 화면, 비교 페이지, /watch/, llms.txt가 열리는지, 자동 알림 기록.
3. 효과가 가장 클 개선 1건(많아야 3건)을 골라 실제로 적용하고 로그아웃 화면으로 확인.
4. `daily_growth/log.md`에 날짜·시각, 숫자, 바꾼 것, 이유, 되돌리는 법을 적음. 21일 뒤 효과를 다시 봄.

**요일별 중점**
| 요일 | 중점 |
|---|---|
| 월 | AI 노출은 많고 클릭은 적은 글 1편: 첫 답과 다음 단계 연결 개선 |
| 화 | 인기 사이트 한 곳 분석(RTINGS, Wirecutter, CNET, TechGearLab, Consumer Reports, Slickdeals 등), 배울 점 하나 적용 |
| 수 | 구매 질문 5개를 검색해 누가 추천되는지 확인, 빠진 답을 비교 페이지에 보충 |
| 목 | 유튜브: 새로 공개된 쇼츠를 /watch/와 비교 페이지에 추가, 다음 영상 소재 정리 |
| 금 | 새 비교 페이지 후보 조사와 제작(한 주에 많아야 1개) |
| 토 | 글끼리의 연결과 카드 문구 점검, 클릭 없는 카드 교체 |
| 일 | 한 주 요약: 방문, AI 유입, 클릭, 다음 주 계획 |

**다른 작업과 겹치지 않는 규칙**
- PC 작업이 고치는 페이지는 건드리지 않음: /turn-off-ai/(13725), /ai-scam-watch/, /ai-deals/, 가격 추적, 채용 관련 1228·1821과 Jobs 글, /ask/, /faculty-search-tracker/, /labs-recruiting/.
- 월·수·일 20:10 PC 작업은 "AI 끄기" 글 중 노출이 가장 많은 1편을 고침. 새벽 루틴이 "AI 끄기" 글을 고치면 PC의 `D:\Claude_Work\미국블로그\_assets\refresh_lock.json`에 21일 잠금을 남김. 남길 수 없으면 그 글은 고치지 않고 비교 페이지나 /watch/를 고름.
- 저장 직전에 글을 다시 읽고 그 위에 고침. `cmp-card`와 `next-switch` 상자는 지우지 않음.
- 2027-01-12 전에는 제목을 측정 중인 13편의 제목을 바꾸지 않음. 주소는 절대 바꾸지 않음.
- 첫 화면은 20:30~22:00 KST에 고치지 않음. 가격은 월요일 14:43 점검이 맡음.
- 아마존 가격·평점·후기·사진 금지, amazon.com 열지 않음, "직접 테스트했다"고 쓰지 않음, 제휴 링크는 Verdict Picks에만.
- 하루 3건까지. 새 플러그인, 광고 코드, 결제, 외부 메시지는 하지 않음.

예약 이름: "profhlab.com 매일 새벽 분석과 개선" (첫 실행 2026-12-31 05:17 KST). 함께 도는 것: 월요일 14:43 가격 점검.

## 6. 점검 날짜와 목표
- 2027-01-12: 제목 바꾼 13편과 이번 변경의 효과 측정(예약됨). 비교 페이지 방문, 카드 클릭, Verdict Picks 클릭이 기준.
- 카드 클릭이 21일 동안 방문의 0.5%에 못 미치는 글은 카드 문구나 위치를 바꿈.
- 목표(약속이 아니라 방향): AI 답변 클릭 월 80회 → 150회, 비교 페이지 방문 하루 20회, Verdict Picks 클릭 하루 3회.

## 7. owner만 할 수 있는 것
- AdSense 재신청 버튼: https://adsense.google.com/adsense/u/2/
- Bing 웹마스터 도구 로그인(지금 로그아웃 상태): https://www.bing.com/webmasters/ . ChatGPT와 DuckDuckGo가 Bing 자료를 많이 써서, 연결하면 어떤 질문에 우리 글이 인용되는지 볼 수 있음.
