# "Google 블로그 운영 이관" 세션에 붙여 넣을 인계 메시지

아래 "메시지" 줄부터 끝까지 전부 복사해 그 세션에 붙여 넣으세요.

---

## 메시지

Verdict Picks / Prof H Lab 프로젝트를 이 PC의 D:\Claude_Work2\미국구글블로그 로 이관하고, 거기서 계속 운영해줘. 클라우드 세션에서 넘어오는 인계야.

**자료**
- 전부 공개 GitHub 저장소 https://github.com/actsb/claudefold 의 브랜치 claude/sharp-lovelace-n7vhzq 에 있어(기본 브랜치, 약 1GB).
- 글 51편, 쇼츠, 조사 자료 168개, 대기열, 스크립트, 운영 기록이 들어 있어.
- 키와 토큰은 저장소에 없어.

1. **설치와 복제**
   - https://raw.githubusercontent.com/actsb/claudefold/claude/sharp-lovelace-n7vhzq/tools/local-setup.ps1 을 받아서 먼저 내용을 읽어줘.
   - 그다음 내가 직접 입력할 수 있는 PowerShell 창에서 `powershell -ExecutionPolicy Bypass -File local-setup.ps1` 로 실행하게 안내해줘.
   - 스크립트가 하는 일:
     - Git, Python, Node.js, FFmpeg가 없으면 설치해. 설치했으면 종료하니까 새 창에서 다시 실행해야 해.
     - D:\Claude_Work2\미국구글블로그 에 복제해.
     - Pillow, Playwright + Chromium, sharp를 설치해.
     - PYTHONUTF8=1과 FFMPEG를 설정해.
     - 키를 숨김 입력으로 물어봐.
   - 수동 복제 명령: `git clone -c core.autocrlf=false -c core.longpaths=true -b claude/sharp-lovelace-n7vhzq https://github.com/actsb/claudefold.git "D:\Claude_Work2\미국구글블로그"`
   - 폴더가 이미 있고 비어 있지 않으면 아무것도 옮기기 전에 나한테 물어봐.
2. **키:** Windows 사용자 환경 변수로, 내가 직접 입력해.
   - 값은 출력·기록·커밋·채팅에 절대 남기지 마.
   - 대상: BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET, BLOGGER_REFRESH_TOKEN, YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN
     - 클라우드 환경 "cloudfold"와 같은 값이야.
   - GEMINI_API_KEY (aistudio.google.com)
   - GSC_REFRESH_TOKEN은 만든 뒤에.
3. **읽을 문서:**
   - CLAUDE.md (프로젝트 안내와 금지 규칙)
   - daily/local-migration.md
   - daily/README.md 0~2절
4. **확인:** 아래를 표로 보고해줘(키 값 없이).
   - `git pull --ff-only`
   - `python scripts/publish_blogger.py --check`
   - ffmpeg 버전
   - 프로젝트 폴더에서 `node -e "require('playwright')"`
5. **새 세션 준비:** 이 폴더를 루트로 하는 새 Claude Code 세션을 열 수 있게 안내해줘.
   - 그 세션에서는 daily/pc-task-card-2026-12-12.md 의 "요청문"을 Claude in Chrome으로 진행할 거야:
     - 유튜브 댓글 13개 고정
     - Blogger 블로그 설명 교체
     - Search Console 읽기 토큰
   - 이미 끝난 것(다시 하지 말 것):
     - 글 4개와 블로그 전체 검색 설명
     - 표시 이름 Prof. H
     - Bing 키(매일 자동 제출 동작 중)
   - 결과는 daily/owner-actions-2026-12-05.md "완료 기록"에 적고, 커밋 → git pull → claude/sharp-lovelace-n7vhzq 에만 push.

**역할 분담**
- 매일 클라우드 루틴(한국 시간 18:53)이 같은 브랜치에서 글 발행, 쇼츠 예약, 댓글을 계속 해. 그래서 작업 전과 push 전에 항상 pull 해줘.
- PC 세션은 내가 요청하지 않으면 매일 글을 발행하지 않아.
- 커밋 메시지는 영어로, 모델 이름은 넣지 마.
