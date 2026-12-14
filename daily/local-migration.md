# PC 폴더로 이관: D:\Claude_Work2\미국구글블로그

이관되는 것은 저장소 전체입니다. 글 51편, 쇼츠, 조사 자료 168개, 대기열, 스크립트, 운영 기록이 모두 들어 있습니다(약 1GB). 키와 토큰은 저장소에 없으므로 PC의 Windows 환경 변수로 따로 넣습니다.

매일 자동 루틴(18:53 한국 시간)은 그대로 클라우드에서 돕니다. PC 세션은 브라우저가 필요한 일과 운영자와 함께 하는 작업을 맡습니다. 둘 다 같은 브랜치를 쓰므로, PC에서 작업을 시작하기 전에 항상 최신본을 받습니다(`git pull`).

## 1. 설치 (한 번, 10~20분)
1. https://github.com/actsb/claudefold/blob/claude/sharp-lovelace-n7vhzq/tools/local-setup.ps1 을 엽니다. 오른쪽 위 "Download raw file"로 받습니다(예: 다운로드 폴더).
2. 시작 메뉴에서 PowerShell을 열고 아래를 입력합니다.
   ```
   powershell -ExecutionPolicy Bypass -File "$HOME\Downloads\local-setup.ps1"
   ```
3. "Programs were installed"가 나오면 창을 닫고 새 PowerShell에서 같은 명령을 한 번 더 실행합니다. Git, Python, Node.js, FFmpeg가 처음 설치될 때만 이렇게 됩니다.
4. 스크립트가 `D:\Claude_Work2\미국구글블로그`에 프로젝트를 받습니다. 폴더가 이미 있고 비어 있지 않으면 멈추니, 그 안의 파일을 다른 곳으로 옮기고 다시 실행하세요.
5. 키를 하나씩 묻습니다. 입력한 값은 화면에 보이지 않습니다. 모르는 것은 Enter로 건너뛰고 나중에 스크립트를 다시 실행하면 됩니다.
   - **BLOGGER_\*, YOUTUBE_\*:** 클라우드 환경 "cloudfold"에 저장했던 값과 같습니다. claude.ai/code → 환경 cloudfold → 편집에서 복사합니다.
   - **GEMINI_API_KEY:** Google AI Studio(aistudio.google.com) → API keys에서 복사합니다.
   - **GSC_REFRESH_TOKEN:** Search Console 토큰을 아직 안 만들었으면 건너뜁니다.
6. 처음 push할 때 GitHub 로그인 창이 한 번 뜹니다(Git Credential Manager). 로그인하면 됩니다.

## 2. 새 세션 시작
1. Claude 데스크톱 앱 → Code → 새 세션을 엽니다. 폴더는 `D:\Claude_Work2\미국구글블로그`를 고릅니다.
2. Claude in Chrome 확장이 연결돼 있으면 브라우저 작업까지 할 수 있습니다.
3. 아래 첫 메시지를 붙여 넣습니다.

```
이 폴더는 클라우드에서 이관한 Verdict Picks / Prof H Lab 프로젝트야.
1) CLAUDE.md와 daily/README.md 0~2절을 읽고, git pull로 최신본을 받은 다음,
   python scripts/publish_blogger.py --check 와 ffmpeg/Playwright가 동작하는지 확인해서 표로 보고해줘. 키 값은 출력하지 마.
2) 그다음 daily/pc-task-card-2026-12-12.md의 "요청문"(댓글 13개 고정, 블로그 설명 교체, Search Console 토큰)을 Claude in Chrome으로 진행해줘.
3) 바뀐 기록은 daily/owner-actions-2026-12-05.md 완료 기록에 적고 커밋·push 해줘.
```

## 3. 이후 나누는 방식
- **클라우드 (자동, 매일):**
  - 새 글(월·수·금)과 개선일
  - 쇼츠 제작과 예약 업로드, 댓글
  - Bing 제출, Pinterest 피드
- **PC 세션 (필요할 때):**
  - Blogger 설정과 검색 설명
  - 유튜브 Studio 작업(댓글 고정, 채널 정리)
  - Search Console, AdSense, 아마존 어소시에이트, 네이버 화면 확인
  - 운영자와 같이 하는 큰 작업
- **주의:**
  - 같은 날 두 곳에서 같은 글을 발행하지 않습니다.
  - PC 세션은 시작할 때 `git pull`, push 전에 다시 `git pull`.
- 클라우드 루틴을 끄고 PC로 완전히 옮기고 싶으면 말씀해 주세요. 단, PC가 꺼져 있으면 그날 작업이 멈춥니다.
