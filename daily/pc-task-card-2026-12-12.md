# PC 세션에 붙여 넣을 요청문 (카드가 안 보일 때)

PC의 Claude 데스크톱 앱에서 새 세션(크롬 사용 가능)을 열고 "요청문" 아래 전체를 붙여 넣으세요.

---

## 요청문

Use Claude in Chrome (my own Chrome, already signed in) to finish the steps below for the blog "Verdict Picks" (https://acts39.blogspot.com) and the YouTube channel "Prof H Lab". The 4 post search descriptions, the blog-wide search description, the Blogger display name "Prof. H" and the Bing key are already done, so don't redo them.

Rules:
- Never type, print, screenshot or save any password, client secret or token value. Where a secret is needed, stop and ask me to type or paste it myself.
- Don't click anything that deletes content.
- At the end, report a table: each item, done / failed, and the message shown on screen.

1. Pin 13 YouTube comments.
   - Open studio.youtube.com on channel Prof H Lab.
   - For each video below, open its comments and find the comment written by "Prof H Lab", then choose ⋮ → Pin. If it is already pinned, note "already pinned". If there is no Prof H Lab comment, note "missing".
   - Videos (each opens at https://youtu.be/<id>): VkU4TCJnXkc, GEEk9U4Z7QQ, 6Kfjjnqk-ME, 2Yn9TEoW_o0, t1Vaft_hZCc, ik_gU0cMJOA, fDooYKKhqss, uldH1SML-AM, rix41TkD4uw, rnDGqxQQ50g, CXsMdMASIFQ, LIigQEAgJ8s, VXqBhjOERLk

2. Change the Blogger blog description.
   - Go to blogger.com → blog Verdict Picks → Settings → Basic → Description.
   - Replace the whole text with:
     `Researched buying guides: published lab tests, CPSC recalls and real 3-year costs, then one clear verdict on which model to buy.`
   - Save it.

3. Set up the read-only Search Console token.
   - a) Open console.cloud.google.com and pick the project that holds OAuth client ID 678435925456-pejj9o021lbenmmtson1ggfs3se7qgu1. In APIs & Services → Library, enable "Google Search Console API".
   - b) Go to Google Auth Platform → Data access → Add or remove scopes. Add `https://www.googleapis.com/auth/webmasters.readonly`, then save. If the app is in Testing mode, check that my Google account is under Audience → Test users.
   - c) Check that `https://developers.google.com/oauthplayground` is under Clients → that client → Authorized redirect URIs.
   - d) Open https://developers.google.com/oauthplayground and click the gear icon.
     - Tick "Use your own OAuth credentials" and fill in the Client ID above.
     - Ask me to type the client secret myself.
     - In Step 1, enter the scope `https://www.googleapis.com/auth/webmasters.readonly` → Authorize APIs.
     - In Step 2, click "Exchange authorization code for tokens".
   - e) Ask me to copy the Refresh token myself and save it:
     - Open https://claude.ai/code → environment "cloudfold" → Edit → Environment variables.
     - Add a new line `GSC_REFRESH_TOKEN=<value>` → Save.
   - f) Report only "GSC_REFRESH_TOKEN saved: yes/no" and the Search Console property name shown.
