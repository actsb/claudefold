# YouTube 업로드 키 발급 (운영자님, 한 번만, 약 15분)

이 키 세 개가 클라우드 환경에 있으면 Claude가 API로 Prof H Lab에 영상을 올리고, 비공개 예약, 11개 언어 제목·설명·태그·자막, 썸네일까지 넣습니다.
`YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`

> 키와 토큰은 대화창에 붙여 넣지 마세요. 마지막 단계의 환경 설정에만 넣습니다.

## 0. 먼저 알아 둘 것: API 심사와 "비공개 잠김"
- YouTube는 API 심사(audit)를 통과하지 않은 Google Cloud 프로젝트가 올린 영상을 **비공개로 잠급니다**. 잠긴 영상은 예약 시간이 와도 공개되지 않고, Studio에서도 공개로 바꿀 수 없습니다.
- 그래서 키를 받은 뒤 **한 편만 먼저 올려 시험합니다**(`youtube_schedule.py --limit 1`). Studio 콘텐츠 목록에 "예약됨"과 날짜가 보이면 통과, "비공개"에 잠김 안내가 보이면 그 프로젝트는 심사가 필요합니다.
- 잠기면: 심사 신청(YouTube API Services 감사 양식, 몇 주 걸림)을 하거나, 영상 파일만 Studio에서 올리고 나머지(10개 언어 제목·설명, 자막 11개, 태그, 썸네일)는 같은 키로 Claude가 API로 넣습니다. 이 작업은 잠김과 상관없이 됩니다.

## 1. 프로젝트 고르기
https://console.cloud.google.com → 맨 위 프로젝트 선택.
- 다른 채널에서 API로 올린 영상이 **공개로 올라간 적이 있는 프로젝트**가 있으면 그것을 씁니다. 
- 없으면 Blogger 자동 발행에 쓰는 프로젝트를 써도 됩니다(위 0의 시험으로 확인).

## 2. YouTube Data API v3 켜기
왼쪽 메뉴 → API 및 서비스 → 라이브러리 → "YouTube Data API v3" 검색 → **사용**.

## 3. 동의 화면을 "프로덕션"으로
왼쪽 메뉴 → **Google 인증 플랫폼**(Google Auth Platform, 예전 이름 "OAuth 동의 화면").
1. **대상(Audience)** → 게시 상태가 "테스트 중"이면 **앱 게시(Publish app)** → 확인.
   - "테스트 중"으로 두면 토큰이 **7일 뒤 만료**되어 매일 업로드가 멈춥니다.
   - 확인되지 않은 앱이라는 경고는 괜찮습니다(운영자님 계정만 씁니다).
2. **데이터 액세스(Data access)** → 범위 추가 → 아래를 붙여 넣고 업데이트 → 저장.
   - `https://www.googleapis.com/auth/youtube.upload`
   - `https://www.googleapis.com/auth/youtube.force-ssl`
   - (선택, 영상 성과 분석용) `https://www.googleapis.com/auth/yt-analytics.readonly`

## 4. OAuth 클라이언트 만들기
**Google 인증 플랫폼 → 클라이언트(Clients) → 클라이언트 만들기**
1. 애플리케이션 유형: **웹 애플리케이션**, 이름: `Prof H Lab uploader`
2. 승인된 리디렉션 URI → URI 추가: `https://developers.google.com/oauthplayground`
3. 만들기 → **클라이언트 ID**와 **클라이언트 보안 비밀번호**를 복사해 둡니다(JSON 다운로드 권장, 비밀번호는 다시 안 보일 수 있음).
   - 이미 있는 웹 클라이언트를 써도 됩니다. 그 클라이언트에 위 리디렉션 URI만 추가하세요.

## 5. Refresh token 받기 (OAuth Playground)
https://developers.google.com/oauthplayground
1. 오른쪽 위 **톱니바퀴** → "Use your own OAuth credentials" 체크 → 4번의 Client ID와 Client secret 입력. Access type은 **Offline**. 닫기.
2. 왼쪽 Step 1 아래 입력칸에 3-2의 범위를 공백으로 띄워 한 줄로 넣고 **Authorize APIs**.
3. **Prof H Lab 채널을 소유한 Google 계정**으로 로그인합니다. 채널 선택 화면이 나오면 **Prof H Lab**을 고릅니다.
   - 관리자(Manager)로 추가된 다른 계정은 안 됩니다. Studio 권한은 API에 적용되지 않습니다.
4. "Google에서 확인하지 않은 앱" 화면 → **고급** → "(앱 이름)(으)로 이동(안전하지 않음)" → 권한 체크박스를 모두 체크 → **계속**.
5. Step 2 → **Exchange authorization code for tokens** → 나온 **Refresh token**(1//로 시작)을 복사합니다.

## 6. Claude 환경에 저장
claude.ai/code → 세션 위쪽 환경 이름(cloudfold) → **편집(Edit)** → **환경 변수(Environment variables)** 칸에 세 줄을 넣고 저장합니다.
```
YOUTUBE_CLIENT_ID=4번의 클라이언트 ID
YOUTUBE_CLIENT_SECRET=4번의 클라이언트 보안 비밀번호
YOUTUBE_REFRESH_TOKEN=5번의 Refresh token
```
- 환경 변수는 **새 세션(또는 세션 재시작)부터** 보입니다. 저장한 뒤 "키 저장했어"라고 알려 주세요.

## 7. 그다음 Claude가 하는 일
1. `python3 scripts/youtube_upload.py --check`: 채널이 Prof H Lab인지, 전화 인증(긴 영상 허용) 상태 확인.
2. `python3 scripts/youtube_schedule.py --limit 1`: 시즌 2 롱폼을 **비공개 + 예약**으로 올리고 11개 언어·자막·썸네일 설정. 운영자님이 Studio에서 "예약됨"인지 확인.
3. 매일 루틴이 `python3 scripts/youtube_schedule.py --limit 1`로 하루 한 편씩 나머지 쇼츠 ep8~ep17을 비공개 예약으로 올립니다(공개는 뉴욕 시간 오후 6시, 롱폼은 오전 10시). 하루 할당량 때문에 하루 1편이 한도라, 11편을 다 올리는 데 약 11일 걸리고 공개 일정도 그만큼 이어집니다. `--plan`으로 일정만 볼 수 있습니다.
4. 영상 ID를 `shorts/youtube-ids.json`에 `publish_at`과 함께 기록. 글과 Toon 페이지는 공개 시간이 지난 뒤에만 영상을 넣습니다(비공개 영상을 블로그에 박지 않음).
5. Studio에서만 되는 것(재생목록, 관련 동영상, 고정 댓글)은 `daily/chrome-tasks.md`에 남깁니다.

## 문제가 생기면
| 증상 | 원인과 해결 |
|---|---|
| `invalid_grant` | 토큰 만료(동의 화면이 "테스트 중"이었거나 비밀번호를 바꿈) → 3-1 확인 후 5번 다시 |
| `redirect_uri_mismatch` | 4-2의 리디렉션 URI 누락 → 추가 후 5번 다시 |
| `the refresh token has no YouTube scope` | 5-2에서 범위를 빠뜨림 → 다시 |
| 채널이 Prof H Lab이 아님 | 5-3에서 다른 계정·채널 선택 → 다시 |
| 업로드는 되는데 "비공개(잠김)" | 0번 참고: 심사 필요. Studio 업로드 + API 마무리로 전환 |
| `quotaExceeded` | 하루 할당량(기본 10,000). 자막 11개를 넣으면 영상 1편에 약 6,100(업로드 1,600 + 자막 400×11)이라 **하루 1편**이 한도입니다. 다음 날 이어서 하면 공개 시간은 그대로 유지됩니다. 더 빨리 하려면 Cloud 콘솔 → YouTube Data API v3 → 할당량에서 증설 신청 |
