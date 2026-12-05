> **보류 (2026-12-05): 붙여 넣지 마세요.** 운영자님이 API 키를 발급한 뒤 Claude가 `scripts/youtube_schedule.py`로 비공개 예약 업로드합니다(`daily/youtube-key-setup.md`).

# Prof H Lab 업로드 요청 (2026-11-30): 쇼츠 ep8~ep13, 롱폼 시즌 2

> 운영자님 PC의 유튜브 세션(지난번 ep1~7과 시즌 1을 올린 세션)에 아래 "요청문"을 그대로 붙여 넣어 주세요. 다 올라가면 이 파일 맨 위에 "완료됨"을 적어, 같은 영상이 두 번 올라가지 않게 합니다.
> 클라우드 환경에 `YOUTUBE_CLIENT_ID`·`YOUTUBE_CLIENT_SECRET`·`YOUTUBE_REFRESH_TOKEN`이 저장되면 다음부터는 매일 루틴이 직접 올립니다(`daily/youtube-shorts-guide.md`의 "운영 주기").

---

## 요청문

Prof H Lab 유튜브 채널에 Verdict Picks Toon 영상 7편을 **공개**로 올려 주세요. 지난번 ep1~7과 시즌 1을 올린 방법(YouTube Studio 또는 이 세션의 API 업로드)을 그대로 쓰면 됩니다. 키, 토큰, 비밀번호는 채팅에 쓰지 마세요.

**파일** (모두 https://actsb.github.io/claudefold/shorts/ 아래에 있습니다)

| 영상 | 종류 | 영상 파일 | 메타데이터(11개 언어 제목·설명·태그) | 썸네일 | 길이 |
|---|---|---|---|---|---|
| ep8 | 쇼츠, 세로 | ep8.mp4 | ep8-youtube.json | ep8-thumb.jpg | 45초 |
| ep9 | 쇼츠, 세로 | ep9.mp4 | ep9-youtube.json | ep9-thumb.jpg | 38초 |
| ep10 | 쇼츠, 세로 | ep10.mp4 | ep10-youtube.json | ep10-thumb.jpg | 43초 |
| ep11 | 쇼츠, 세로 | ep11.mp4 | ep11-youtube.json | ep11-thumb.jpg | 36초 |
| ep12 | 쇼츠, 세로 | ep12.mp4 | ep12-youtube.json | ep12-thumb.jpg | 38초 |
| ep13 | 쇼츠, 세로 | ep13.mp4 | ep13-youtube.json | ep13-thumb.jpg | 42초 |
| season2 | 롱폼, 가로 | season2.mp4 | season2-youtube.json | season2-thumb.jpg | 18분 43초 |

- 자막: 영상마다 `<id>.<언어>.srt` 11개 (en es pt fr de ja ko zh-Hans hi id vi). 예: `ep8.ko.srt`, `season2.ja.srt`.
- 각 json의 `metadata.en`이 기본 제목·설명·태그이고, 나머지 10개 언어는 번역 제목·설명입니다. 태그는 `metadata.en.tags`에 다른 언어 태그 몇 개를 더해 500자 안에서 넣습니다.

**설정 (7편 모두 같음)**
- 공개 범위: 공개
- 시청자층: 아동용 아님
- 변경된 콘텐츠(합성 콘텐츠): 아니요 (사실적이지 않은 만화 그림)
- 유료 프로모션: 없음
- 카테고리: 노하우/스타일(26)
- 동영상 언어: 영어, 기본 메타데이터 언어: 영어
- 맞춤 썸네일: 표의 썸네일 파일
- 롱폼은 설명란의 챕터 목록으로 YouTube가 챕터를 만듭니다. 설명을 그대로 넣어 주세요.

**올린 뒤 (Studio에서만 되는 것)**
1. 재생목록 "Verdict Picks Toon"에 7편을 모두 넣습니다.
2. 쇼츠 6편 각각의 **관련 동영상**을 시즌 2 롱폼으로 지정합니다.
3. 쇼츠 6편 각각에 Prof H Lab 계정으로 고정 댓글을 답니다. 문구는 "Full review, today's price and the safety check: <글 주소>"이고, 글 주소는 아래와 같습니다.
   - ep8: https://acts39.blogspot.com/2026/11/rechargeable-hand-warmer-recalls-2026.html
   - ep9: https://acts39.blogspot.com/2026/09/best-wireless-earbuds-2026.html
   - ep10: https://acts39.blogspot.com/2026/11/kitchenaid-classic-vs-artisan-vs-mini.html
   - ep11: https://acts39.blogspot.com/2026/11/black-friday-2026-best-sellers.html
   - ep12: https://acts39.blogspot.com/2026/09/best-smart-glasses-2026.html
   - ep13: https://acts39.blogspot.com/2026/11/ninja-creami-vs-deluxe-vs-swirl-2026.html
4. 영상 ID 7개(11자)를 알려 주세요. Verdict Picks 세션이 `shorts/youtube-ids.json`에 기록하고, 각 글 맨 위에 쇼츠를 넣고, Toon 페이지를 갱신합니다.
