# kouetsu 校閲

English | [한국어](#한국어) | [日本語](#日本語)

kouetsu has Claude check prose that other people will read: content first, then clarity, then stock patterns that make readers skip. It treats slop as text where the writer saved effort and the reader pays for it. It does not judge whether a text was written by AI.

Ask in plain words, and name the skill when you want to be sure it runs:

- Write: "Write the PR description for this branch."
- Revise: "Revise this report with kouetsu." Claude keeps facts, certainty, register, and the author's voice, and compares the two versions before handing over.
- Diagnose: "Diagnose this spec with kouetsu." Claude numbers the sentences, tags each problem, and reports by layer without rewriting.
- Check documents against each other: "Check that the docs in this folder agree, with kouetsu." Claude reports where they disagree, not which one is right.

Korean, Japanese, and English have their own pattern lists. Commit messages, pull request descriptions, postmortems, design docs, and procedures such as runbooks and error messages have genre checklists. Long text is also tested by a second reader that sees only the text.

The plugin contains only Markdown and JSON files and an icon image. It adds no connector and makes no network request. Setup, the full usage guide, and references are in the repository README.

## 한국어

kouetsu는 남이 읽을 글을 Claude가 내용, 명확성, 독자가 건너뛰게 만드는 상투 패턴 순서로 점검하게 합니다. 쓰는 쪽이 아낀 수고를 읽는 쪽이 대신 치르는 글을 슬롭으로 보고, AI가 썼는지는 판단하지 않습니다.

평소 말로 부탁하면 되고, 확실히 하려면 "kouetsu로"라고 붙이세요. 쓰기("이 브랜치의 PR 설명을 써줘"), 다듬기("이 보고서 kouetsu로 다듬어줘"), 진단("이 사양서 kouetsu로 진단해줘"), 문서 묶음 교차 검수("이 폴더 문서들이 서로 맞는지 kouetsu로 교차 검수해줘")를 할 수 있습니다. 한국어·일본어·영어 패턴 목록과 장르별 점검표가 있고, 긴 글은 글만 받은 두 번째 독자가 다시 점검합니다.

플러그인은 Markdown, JSON 파일과 아이콘 이미지로만 이루어져 있고, 커넥터를 추가하거나 네트워크 요청을 하지 않습니다. 설치 방법과 자세한 사용법은 저장소 README에 있습니다.

## 日本語

kouetsu は、人が読む文章を、内容、明確さ、読み手に読み飛ばされる定型パターンの順で Claude に点検させます。書き手が省いた手間を読み手が代わりに払う文章をスロップとみなし、AI が書いたかどうかは判定しません。

普段の言葉で頼めばよく、確実に使いたいときは「kouetsu で」と付けてください。書く（「このブランチの PR の説明を書いて」）、直す（「この報告書を kouetsu で直して」）、診断する（「この仕様書を kouetsu で診断して」）、文書セットの相互チェック（「このフォルダの文書が互いに合っているか kouetsu でチェックして」）ができます。韓国語・日本語・英語のパターン一覧とジャンル別チェックリストがあり、長い文章は文章だけを受け取った二人目の読み手がもう一度点検します。

プラグインは Markdown と JSON のファイルとアイコン画像だけでできていて、コネクタを追加したりネットワークに接続したりしません。インストール方法と詳しい使い方はリポジトリの README にあります。
