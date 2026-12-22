# 운영자님이 직접 하실 일 (2026-12-05, 전문가 10명 검토 결과)

API로는 할 수 없는 일만 모았습니다. 위에서부터 급한 순서입니다.

## 1. 지금 바로 (아마존 정책 위반이 공개 중)
Blogger 편집기 → 각 글 → 오른쪽 "검색 설명"에 아래 문구를 붙여 넣고 업데이트. 지금 공개된 검색 설명에 아마존 별점·리뷰 수·가격이 들어 있습니다.
- Levoit Core 300P (https://acts39.blogspot.com/2026/09/levoit-core-300p-review-2026.html): `Levoit Core 300-P review: who it suits, owner complaints, the six-step setup, the real filter cost, and where to buy it for under $100.`
- AirTag 2 (https://acts39.blogspot.com/2026/09/apple-airtag-2-review-2026.html): `AirTag 2 4-pack review: 85 dB loud, $89.99 at Target Dec 1 vs $99 list. When to buy, 3-year cost, what fails first, and Android alternatives.`
- Pet picks (https://acts39.blogspot.com/2026/09/best-pet-products-on-amazon-2026.html): `Our pet picks at three prices: ChomChom Roller, Neakasa P1 Pro grooming vacuum, Litter-Robot 4, with owner themes, returns and how to spot fakes.`
- Owala FreeSip (https://acts39.blogspot.com/2026/09/owala-freesip-review-2026.html): `Owala FreeSip review: $23.99 at Target Dec 3 vs $29.99 at Owala. Which size fits a cup holder, what breaks first, and the weekly gasket fix for mold.`
- 나머지 36편도 검색 설명이 비어 있습니다: `daily/search-descriptions.md`에 글마다 문구가 있습니다(오늘 제목을 바꾼 8편 포함).

## 2. 이번 주
1. **Blogger 설정 → 메타 태그 → 검색 설명(블로그 전체)**: "thousands of Amazon reviews" 문구를 지우고 `Verdict Picks compares published lab tests, CPSC recalls and real 3-year costs, and tells you which exact model to buy and the price worth paying.` 로 교체.
2. **Blogger 프로필 표시 이름 "Ubuntu" → "Prof. H"**: 모든 글의 작성자 정보가 "Ubuntu"로 나옵니다. 테마의 publisher "Blogger"도 "Verdict Picks"로.
3. **YouTube Studio**: 시즌 1 롱폼의 Prof H Lab 댓글 고정. 업로드되는 쇼츠의 "관련 동영상"을 시즌 2(LIigQEAgJ8s)로 지정, 재생목록 "Verdict Picks Toon"에 추가 (목록: `daily/chrome-tasks.md`).
4. **AdSense** (하이브리드 배치, 2026-12-05):
   - 사이트 상태(준비 중/준비됨/주의 필요) 확인.
   - 자동 광고: 인페이지 켜기(빈도 중간), 앵커 하단만, 전면(Vignette) 켜기·낮은 빈도, 사이드 레일 끄기, 페이지 제외는 About·개인정보처리방침·Contact.
   - 수동 광고: 넣지 않음 (운영자 결정, 2026-12-05). 자동 광고만 운영.
   - 본인 광고 클릭 금지.
5. **Bing Webmaster**: Search Console에서 사이트 가져오기 → API 키를 GitHub 저장소 Secrets에 `BING_WEBMASTER_API_KEY`로 저장 → bing-submit 워크플로를 mode `all`로 한 번 실행. 지금은 매일 "성공"으로 보이지만 제출된 주소가 0개입니다.
6. **Search Console**: 설정에서 "생성형 AI 기능"에 사이트가 포함되어 있는지 확인. 로그인한 상태로 https://www.google.com/preferences/favorites?q=acts39.blogspot.com 을 열어 즐겨찾기 화면이 뜨는지 확인.

## 3. 가입·결정 (선택)
- **Kit(무료) 가입** 후 구독 양식(이중 확인)의 embed 주소를 알려 주세요. 발신 주소는 Gmail 대신 profhlab.com 하위 도메인으로 인증하면 스팸함에 덜 갑니다. 양식을 달기 전에 개인정보처리방침의 "이메일을 수집하지 않습니다" 문장을 바꿉니다(초안 준비됨).
- **GA4** 측정 ID를 Blogger 설정에 입력: 재방문자 측정.
- **아마존 추적 ID 추가**: 어소시에이트 → 추적 ID 관리에서 `verdictpicks-box-20`(요약 박스용) 같은 ID를 만들어 알려 주시면, 박스 클릭만 따로 셀 수 있습니다.
- **글 검토 방식**: About 페이지는 이제 "AI 워크플로가 작성하고 자동 점검 후 발행"이라고 사실대로 씁니다. 발행 전에 직접 승인하고 싶으시면 알려 주세요(루틴이 "빌드"에서 멈추게 바꿉니다).
- **독립 도메인**: 전략 전문가 추천은 `picks.profhlab.com`(이미 가진 도메인의 하위 주소, 추가 비용 없음). 12월 15일까지 결정하면 1월 초에 전환.
- **유튜브 채널 정리**: 예전 AI 도구 쇼츠 11편, 롱폼 2편, 재생목록 4개를 일부 공개로 돌릴지.
- **쇼츠 자막 언어**: 지금 6개(en id vi pt es ko) / 11개로 복귀 / 2주간 영어·스페인어만 시험.
- **핀터레스트**: 피드에서 핀이 실제로 만들어지고 있는지 Pinterest 계정에서 확인. 되고 있으면 겨울 글 10편용 새 핀 24개(전문가 초안 준비됨)를 만듭니다.
- **레딧**: `daily/reddit-drafts-2026-12.md` (서브레딧 규칙에 맞게 다시 씀; 게시 당일 각 서브레딧 규칙 재확인).

## 완료 기록
- 2026-12-05: 네이버 서치어드바이저 등록(https://acts39.blogspot.com 사이트로만 등록, 수집 요청 20건: daily/naver-submit-urls.txt). 테마 <head>에 소유확인 메타 태그 반영 확인(라이브: `<meta content='1be1773aefda7b956ec727c46dfdf1fad519716e' name='naver-site-verification'/>`), 사이트맵(sitemap.xml, sitemap-pages.xml)과 RSS(rss.xml) 제출. 테마 저장을 막던 AdSense1·AdSense2 가젯의 깨진 widget-settings 블록 삭제(가젯은 이미 꺼져 있었음, 자동 광고 코드는 그대로). 12월 12일 비교 때 네이버 수집 현황도 확인.
- 2026-12-12: Bing Webmaster API 키 발급(운영자). 클라우드 세션이 그 키로 전체 제출을 한 번 실행: 60개 URL 제출 성공(할당량 하루 100 / 월 2,000). GitHub Secret 저장은 이 환경의 프록시가 GitHub Actions 경로를 막아 실패 → 매일 자동 제출을 켜려면 운영자가 GitHub 웹에서 `BING_WEBMASTER_API_KEY`를 저장해야 함(키는 저장소·채팅에 남기지 않음).
- 2026-12-12: 운영자가 GitHub Secret `BING_WEBMASTER_API_KEY` 저장. 확인: bing-submit 워크플로를 수동 실행(run 48983707857) → 성공, "quota today / this month: 40 / 1940", 새 URL 3개 제출(power-bank-recalls-and-airline-rules, dog-food-price-per-pound-2026, best-pet-products-on-amazon-2026). 이제 매일 자동 제출이 켜진 상태.
- 2026-12-14 (PC 세션): 새 PC 폴더 점검. `publish_blogger.py --check`와 `youtube_upload.py --check` 정상, ffmpeg 8.1.1 인코딩 정상, Playwright로 글 렌더링 정상, sharp·Pillow 정상. ImageMagick은 없음: Windows의 `convert.exe`는 디스크 변환 도구라서, PC에서 만화·쇼츠·썸네일 스크립트(`convert` 호출)는 ImageMagick 설치와 경로 처리 전에는 돌지 않음.
- 2026-12-14 (PC 세션): YouTube Studio에서 Prof H Lab 댓글 13개 고정. 모두 "Comment pinned" 표시 확인: ep8 VkU4TCJnXkc, ep9 GEEk9U4Z7QQ, ep10 6Kfjjnqk-ME, ep12 2Yn9TEoW_o0, ep13 t1Vaft_hZCc, ep14 ik_gU0cMJOA, ep15 fDooYKKhqss, ep16 uldH1SML-AM, ep17 rix41TkD4uw, ep4 rnDGqxQQ50g, ep18 CXsMdMASIFQ, 시즌 2 LIigQEAgJ8s, 시즌 1 VXqBhjOERLk. 요청문에 없던 ep19(s-MVc6-x9Gk)와 시즌 3(N7AyF8upJF8)은 아직 고정 전.
- 2026-12-14 (PC 세션): Blogger 블로그 설명 교체, 새로고침 후 확인: `Researched buying guides: published lab tests, CPSC recalls and real 3-year costs, then one clear verdict on which model to buy.`
- 2026-12-14 (PC 세션): Search Console 토큰 준비: API 사용 설정, `webmasters.readonly` 범위, OAuth Playground 리디렉션 URI 모두 이미 되어 있음. 앱은 "In production". 속성 이름 `https://acts39.blogspot.com/`. GSC_REFRESH_TOKEN saved: yes (운영자가 PC 환경 변수와 cloudfold 환경 변수에 저장). PC에 저장된 값으로 조회 시험 성공: 권한은 읽기 전용, 속성 소유자 계정, 최근 28일 노출 16회·클릭 0회·평균 순위 9.6. cloudfold에 저장된 값은 다음 클라우드 실행에서 확인 필요. 이 토큰은 `scripts/gsc_report.py`가 씀: 매주 토요일 노출·클릭·검색어·페이지를 지난주와 비교해 `daily/metrics/search-console.md`에 남김(운영자 승인, 12/14).
- PC 크롬 메모: 이 프로젝트의 Google 계정은 크롬의 세 번째 로그인 계정. Blogger는 `https://www.blogger.com/u/2/blog/settings/9072207571822466986`, Studio는 주소 끝에 `?authuser=2`. 이 번호 없이 열면 Blogger가 다른 블로그의 설정 화면으로 넘어가므로, 수정 전에 블로그 이름을 확인할 것.
- 2026-12-14 (PC 세션): 구글 색인 조회: 글 51편 중 1편만 색인, 38편은 구글이 한 번도 읽지 않음. Search Console에서 색인 생성 요청 13건 접수, 리디렉션 오류 12건 재확인 시작. 목록과 원인: `daily/metrics/index-status-2026-12-14.md`. 요청한 13개 주소는 다시 요청하지 말 것.
- 2026-12-17 (PC 세션): 토요일 주간 보고에 구글 색인 현황 추가(운영자 승인): `scripts/gsc_report.py`가 색인된 글 수, 새로 색인된 글, 빠진 글을 지난주 조회와 비교함. 첫 비교(12/14 → 12/17): 색인된 글 1편 그대로, 페이지 7 → 8개(`/p/best-sellers.html`). 12/14에 요청한 13개 주소는 구글이 모두 12/14에 읽었고, 1개만 색인되고 12개는 "읽었지만 색인 안 함". 클라우드에서 `searchconsole.googleapis.com` 접속이 되는지는 12/19 토요일 실행에서 확인 필요.
- 2026-12-17 (PC 세션): 색인 안 되는 원인 조사(변경 없음): 글 단위 차이는 없고, 사이트 전체 신뢰 부족이 가장 유력. 외부 링크 0개, 수동 조치·보안 문제 없음. GitHub Pages에 글 사본이 공개된 것을 발견. 제안 6가지는 승인 대기: `research/index-diagnosis-2026-12-17.md`.
- 2026-12-19 (PC 세션): 색인 대책 1~3번 적용(운영자 "적용해줘"): ① 1/9까지 새 제품 글 중단을 `daily/README.md`에 적음(루틴 트리거 문구는 그대로, README가 우선). ② 색인 안 된 5편을 약 2,000단어로 줄여 쓰고 재발행, 색인 요청 1회씩 접수, 비교용 5편과 함께 1/16까지 손대지 않음(`research/index-test-2026-12.md`). ③ GitHub Pages를 이미지·영상·피드만 공개하는 방식으로 바꿀 `scripts/pages_site.py`와 `.github/workflows/pages.yml` 준비. 워크플로 파일은 gh 토큰에 `workflow` 권한이 없어 push 못 함, Pages는 기존 방식 그대로.
- 2026-12-22 (PC 세션): GitHub Pages를 이미지·영상·자막·Pinterest 피드만 공개하도록 전환(운영자 승인, gh 토큰에 `workflow` 권한 추가): `.github/workflows/pages.yml`이 push 때와 Pinterest 피드 작업 뒤에 `scripts/pages_site.py`로 배포. 확인: 블로그 글·페이지 69개가 쓰는 Pages 주소 537개 중 534개 정상(200), 3개는 원래 저장소에 없던 `thumb.svg`(Best Sellers 허브, 전환 전부터 깨짐). `post.html`, `CLAUDE.md`, `daily/`, `research/`, 스크립트, JSON은 404.
