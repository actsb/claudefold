# Verdict Picks Toon 쇼츠: 유튜브 업로드 안내

파일 위치: `shorts/` (GitHub Pages: https://actsb.github.io/claudefold/shorts/)
- `ep1.mp4`, `ep2.mp4`, `ep3.mp4`: 1080×1920, 60초 미만, 음악 포함
- `epN-thumb.jpg`: 미리보기 이미지
- `epN.<언어>.srt`: 11개 언어 자막 (en, es, pt, fr, de, ja, ko, zh-Hans, hi, id, vi)
- `epN-youtube.json`: 11개 언어 제목·설명과 업로드 설정
- `season1.mp4`: 시즌 1 롱폼, 가로 1920×1080, 5분 58초. 쇼츠를 이어 붙인 것이 아니라 별도 기획입니다(화별 새 오프닝 그림, 웹툰 스토리, Vera의 칠판 해설 4장씩, 챕터 6개). 자막·메타는 `season1.<언어>.srt`, `season1-youtube.json`. 설명란의 챕터로 YouTube가 챕터를 자동으로 만듭니다.

## 블로그 ↔ 유튜브 상호 연결 (운영자 지시, 2026-11-25)
쇼츠 설명란·댓글의 링크는 YouTube가 클릭되지 않게 막습니다([YouTube 고객센터](https://support.google.com/youtube/answer/13748639), 2023-08-31부터). 그래서 아래처럼 연결합니다.

**유튜브 → 블로그 (업로드할 때마다 Studio에서)**
1. **설명 첫 줄:** 블로그 글 전체 주소 (`epN-youtube.json`의 설명에 이미 들어 있음). 10개 번역 설명에도 주소가 그대로 들어 있습니다.
2. **관련 동영상:** 쇼츠 세부정보 → "관련 동영상"에 그 시즌 롱폼(시즌 1은 `VXqBhjOERLk`)을 지정합니다. 롱폼 설명의 블로그 링크는 클릭됩니다.
3. **고정 댓글:** Prof H Lab 계정으로 "Full review, today's price and the safety check: <글 주소>"를 달고 고정합니다.
4. **재생목록:** "Verdict Picks Toon" 재생목록에 쇼츠와 롱폼을 모두 넣습니다.
5. **채널 링크:** Studio → 맞춤설정 → 기본 정보 → 링크에 "Verdict Picks reviews" → `https://acts39.blogspot.com` (한 번만).
6. **화면:** 쇼츠 하단 띠에 "Full review & today's price: acts39.blogspot.com"이 나오고, 마지막 컷이 Verdict Picks와 주제를 말합니다(`toon_shorts.py`).

**블로그 → 유튜브 (자동)**
- 업로드하면 영상 ID를 `shorts/youtube-ids.json`에 기록합니다(`id`, `title`, `caption`, `uploaded`, `seconds`, `post`).
- 그 글만 다시 게시하면 `publish_blogger.py`가 글 맨 앞에 쇼츠, VideoObject 구조화 데이터, "Watch on YouTube"·Prof H Lab 구독·전체 에피소드 링크를 넣습니다.
- `python3 scripts/toon_page.py` 후 `--page "Verdict Picks Toon"`으로 에피소드 페이지를 갱신합니다.

## 구독 표시 (운영자 지시, 2026-12-25)
- **화면 속 구독 아이콘:** `scripts/subscribe_cue.py`가 빨간 SUBSCRIBE 버튼(종·커서 애니메이션)을 그립니다. `toon_shorts.py`, `toon_season.py`, `travel_video.py`가 자동으로 넣습니다. 쇼츠는 마지막 4초, 롱폼은 35% 지점과 끝나기 19초 전에 5초씩. 다른 도구로 만든 영상은 `python scripts/subscribe_cue.py IN.mp4 OUT.mp4`로 넣습니다.
- 화면 속 그림은 눌리지 않습니다. 실제로 눌리는 것은 채널 워터마크(PC, 2026-12-25 SUBSCRIBE 글자가 있는 것으로 교체)와 최종 화면입니다.
- **롱폼 최종 화면:** 올릴 때마다 Studio → 세부정보 → 최종 화면에서 "구독" 요소와 "시청자 맞춤" 동영상을 넣습니다. API로는 안 됩니다.

## 운영 주기 (운영자 지시, 2026-11-30)
| 언제 | 무엇을 | 어떻게 |
|---|---|---|
| 매일, 글 발행 전 | 그날 글의 웹툰 | 새 글은 다음 회차 웹툰, 개선일에는 웹툰이 없는 글에 새로 그림. 웹툰이 들어간 뒤에 블로거에 발행 |
| 매일 | 쇼츠 1편 제작과 업로드 | 그날 웹툰으로 쇼츠 제작(이미 쇼츠가 있으면 쇼츠가 없는 가장 오래된 웹툰). Prof H Lab에 공개로 올리고 11개 언어 제목·설명·태그·자막과 썸네일 설정 |
| 5일마다 | 롱폼 1편 제작과 업로드 | 지난 롱폼 이후 나온 회차를 묶어 다음 시즌 롱폼(가로, 새 16:9 그림, 칠판 해설, 챕터) 제작. 11개 언어 제목·설명·태그·자막과 썸네일을 넣어 공개 업로드. 그 시즌 쇼츠의 "관련 동영상"으로 지정 |

- **자동 업로드 조건:** 클라우드 환경에 `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`이 있으면 매일 루틴이 `scripts/youtube_upload.py`로 직접 올립니다. 이 세 값은 비공개로 잠기지 않는 OAuth 클라이언트(운영자님의 다른 채널이 쓰는 것)와 Prof H Lab 채널 소유자 계정으로 받은 토큰이어야 합니다. 운영자님이 claude.ai 환경 설정에서 직접 저장하세요. 대화창에는 붙여 넣지 마세요.
- **값이 없을 때:** 루틴은 영상과 자료를 만들어 올려 두고, 업로드 할 일을 `daily/chrome-tasks.md`에 적은 뒤 보고서 맨 위에 알립니다. 운영자님 크롬(또는 PC 세션)에서 아래 1단계대로 올리면 됩니다.
- **API로 안 되는 것:** "관련 동영상" 지정과 고정 댓글은 YouTube Studio에서만 됩니다. 루틴이 `daily/chrome-tasks.md`에 적어 둡니다.
- 영상 ID와 시즌 기록은 `shorts/youtube-ids.json`(쇼츠는 `epN`, 롱폼은 `seasons`)에 남습니다.

## 왜 손으로 올려야 하나 (API 값이 없을 때)
YouTube는 API 심사를 통과하지 않은 앱이 올린 영상을 **모두 비공개로 잠급니다**. 그래서 영상 업로드만 운영자님이 YouTube Studio에서 직접 합니다. 번역 제목·설명과 자막 11개는 아래 2단계를 한 번 해 두시면 Claude가 API로 자동으로 넣습니다.

## 1단계: 영상 업로드 (편당 3분)
1. https://studio.youtube.com (채널 소유자 계정) → 만들기 → 동영상 업로드 → `ep1.mp4`
2. 제목·설명: `ep1-youtube.json`의 `metadata.en`을 그대로 붙여 넣기
3. 미리보기 이미지: `ep1-thumb.jpg` (쇼츠는 앱에서 영상 프레임을 고를 수도 있음)
4. 시청자층: **아니요, 아동용이 아닙니다**
5. 자세히 보기:
   - 변경된 콘텐츠(합성 콘텐츠): **아니요** (사실적으로 보이지 않는 만화 그림)
   - 유료 프로모션: 체크하지 않음 (협찬 없음)
   - 동영상 언어: 영어
   - 카테고리: 노하우/스타일
6. 공개 범위: **공개**
7. 업로드가 끝나면 영상 주소(`youtube.com/shorts/XXXXXXXXXXX`)를 Claude에게 알려 주세요. 영상 ID 11자만 있으면 됩니다.

## 2단계: 번역 자동 입력 권한 (한 번만, 10분)
Blogger 자동 발행에 쓰는 같은 Google Cloud 프로젝트를 씁니다.
1. Google Cloud Console → 그 프로젝트 → API 및 서비스 → 라이브러리 → **YouTube Data API v3** 사용 설정
2. https://developers.google.com/oauthplayground → 톱니바퀴 → "Use your own OAuth credentials"에 Blogger와 같은 Client ID와 Secret 입력
3. 왼쪽 범위 입력칸에 `https://www.googleapis.com/auth/youtube.force-ssl` 입력 → Authorize APIs → **채널 소유자 계정**으로 로그인하고 유튜브 채널 선택 → Exchange authorization code for tokens
4. 나온 **Refresh token**을 Claude 환경 설정(Settings → 환경 cloudfold → 환경 변수)에 `YOUTUBE_REFRESH_TOKEN`이라는 이름으로 저장
   - **대화창에 붙여 넣지 마세요.**

그다음 Claude가 `python3 scripts/youtube_localize.py <영상ID> shorts/ep1-youtube.json`으로 10개 언어 제목·설명과 11개 자막을 넣습니다.

## 2단계를 하지 않는 경우 (손으로 하기)
YouTube Studio → 자막 → 영상 선택 → 언어 추가 (편당 10개 언어) → 언어마다 다음을 넣습니다.
- "제목 및 설명": json의 해당 언어 내용
- "자막" → 파일 업로드 → "타이밍 포함" → 해당 `.srt`

세 편 합쳐 약 1시간이 걸립니다.

## Gemini 키를 헤더 방식으로 추가하기 (그림 품질 업그레이드용, 운영자님)
Claude는 키 값을 볼 수 없어 직접 넣을 수 없습니다.
1. claude.ai/code 세션 제목줄의 환경 메뉴(cloudfold) → 편집(Edit)
2. Network secrets(또는 API credentials) → 추가
   - 호스트: `generativelanguage.googleapis.com`
   - 헤더 이름: `x-goog-api-key`
   - 값: Google AI Studio 키
3. 저장. 새 세션부터 적용됩니다.

## 규칙 (운영자 지시, 2026-11-24)
- 쇼츠는 세로(1080×1920), 롱폼은 가로(1920×1080)로 따로 만든다.
- **쇼츠를 롱폼에 그대로 쓰는 것은 금지.** 쇼츠를 이어 붙이거나, 늘리거나, 가로로 옮기기만 한 롱폼은 만들지 않는다. 롱폼은 자체 기획과 대본, 새 16:9 그림, 챕터, 쇼츠에 없는 설명 구간(비교표, 비용, 체크리스트, 살 사람·기다릴 사람·건너뛸 사람과 출처)을 가진다.
- **업로드와 자막 (운영자 결정, 2026-12-05):** 모든 영상은 `scripts/youtube_schedule.py`로 비공개 + 공개 예약으로 올립니다. 쇼츠는 하루 두 편(뉴욕 오전 11시·오후 6시 공개), 자막 6개(en id vi pt es ko: Prof H Lab 국가별 조회수 상위 국가의 언어, `research/youtube-caption-languages-2026-12.md`). 롱폼은 자막 11개. 제목·설명은 모든 영상 11개 언어.
- **쇼츠 레이아웃 v2 (2026-12-06, 유지율 진단 `research/youtube-retention-2026-12-06.md`):** 조회의 90%가 Shorts 피드에서 나오는데 시청자가 4~12초에 이탈했습니다(평균 시청 비율 21~44%). 그래서 다음처럼 바꿨습니다.
  - 스토리 컷은 말풍선 없는 원본 그림을 폭 전체로 씁니다(세로 그림은 화면 전체).
  - 음성에 맞춘 큰 자막을 3~4단어씩 넣습니다.
  - 위쪽 제목 띠와 아래쪽 블로그 띠를 없앴습니다.
  - 대본은 25~40초, 첫 대사는 갈등 한가운데에서 시작하고, 마지막 대사는 첫 장면으로 이어지게 합니다.
  - 기존 레이아웃은 `SHORTS_LAYOUT=v1`입니다.
  - 공개 48시간 뒤 `engagedViews/views`, `averageViewPercentage`, 길이 20% 지점 유지율을 v1 쇼츠와 비교합니다.
