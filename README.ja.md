# kouetsu

[English](README.md) | [한국어](README.ko.md) | 日本語

kouetsu は、他人が読む文章のための Claude プラグインです。名前は「校閲」から取りました。文章を出す前に、事実関係と前後の整合性を確かめる編集の仕事です。AI っぽく聞こえる言葉を探して消すのではなく、読み手が何を代わりに払わされるかを、内容、明確さ、表面のパターンの順に Claude に点検させます。

## ここでいうスロップ

スロップとは、書き手が省いた手間を読み手が払わされる文章です。何が正しいのか、何が大事なのか、文が何を言っているのかを、読み手が自分で見きわめなければなりません。人が書いた文章でもスロップになりえますし、モデルが書いた文章だからスロップだとは限りません。

スキルは三つの層を順に点検します。上の層が空のままでは、下の層を直しても意味がないからです。

1. 内容: 伝えることがあり、書き手がその内容に責任を持てるか
2. 明確さ: 文を解読せずに読めるか
3. 表面: 読む前に読み飛ばされる定型パターンがないか。たとえば「単なるXではなく、Yです」や、段落の内容を繰り返すだけの締めの一文

## いつ使われるか

他人が読む文章を書く、書き直す、レビューするよう頼むと、Claude がこのスキルを読み込みます。スキルの名前を出す必要はありません。PR の説明、コミットメッセージ、README、設計書、仕様書、障害の振り返り、ランブック、エラーメッセージ、ツールの説明、報告書、提案書、メール、チームへのお知らせなどです。依頼がこうした作業かどうかは Claude が自分で判断するので、見落とすこともあります。確実にするには「kouetsu で」と名前を付けてください。

コードはレビューせず、小説・詩・一行の回答には使いません。

どの言語の文章にも使えます。韓国語・日本語・英語には、`references/` に言語ごとのパターン一覧があります。それ以外の言語でも、最初の二つの層と、すべての言語に共通するパターンの表（`SKILL.md` にあります）は使えますが、言語ごとの一覧はありません。

コミットメッセージ、PR の説明、障害の振り返り、設計書・RFC、手順と指示文には、`references/genres.md` にジャンル別のチェックリストがあります。コミットの理由や振り返りの対策ごとの担当者のように、そのジャンルの読み手が求める内容をまとめてあり、Claude はそのうち抜けているものがないかを確かめます。手順と指示文は、人やモデルが文の意味を聞き返せないまま、そのとおりに実行する文章です。ランブック、セットアップ手順、エラーメッセージ、ツールの説明、エージェントへの指示文がこれに当たります。このチェックリストは、ASD-STE100（Simplified Technical English）のうちこのスキルに合うルールだけを取り入れています。一つの手順に動作は一つ、警告はその手順の前に置く、といったものです。リポジトリや組織ですでに使っているテンプレートがあれば、そちらが優先されます。

## インストール

kouetsu は、スキルを一つ含む Claude プラグインです。Claude Code と Claude アプリで動き、同じ `SKILL.md` 形式を読む OpenAI の Codex と ChatGPT にも同じファイルでインストールできます。Markdown と JSON のファイルとアイコン画像だけでできていて、コードを実行する部分はありません。

### Claude Code

Claude Code で次の二つのコマンドを実行します。

```
/plugin marketplace add prentice7725/kouetsu
/plugin install kouetsu@prentice7725
```

更新するときは `/plugin marketplace update prentice7725` を実行し、新しいセッションを始めます。

インストールせずにローカルのコピーで試すときは、クローンしたフォルダの親フォルダで `claude --plugin-dir ./kouetsu/plugins/kouetsu` を実行します。

### Claude アプリ

Web とデスクトップアプリの Claude のことです。スキルは Free、Pro、Max、Team、Enterprise プランで使え、コード実行がオンでないと動きません。個人プランでは Settings > Capabilities でオンにします。Team と Enterprise ではオーナーが組織の設定でオンにし、メンバーがプラグインを追加できるかどうかも組織の設定で決まります。Plugins メニューが見当たらないときは、オーナーに確認してください。そのうえで、次のどちらかの方法でプラグインを追加します。

- Customize > Plugins > Add > Add marketplace に `https://github.com/prentice7725/kouetsu` を入力します。アプリがこのリポジトリを追うので、更新を受け取れます。
- GitHub の Code > Download ZIP でリポジトリをダウンロードし、Customize > Plugins > Add > Upload plugin からアップロードします。アプリはそのコピーを持つので、リポジトリが更新されたら新しい ZIP をアップロードし直してください。

メニュー名は英語の画面に合わせています。

### Codex

Codex は、このリポジトリの Claude プラグインのファイルをそのまま読みます。ターミナルで次の二つのコマンドを実行します。

```
codex plugin marketplace add prentice7725/kouetsu
codex plugin add kouetsu@prentice7725
```

更新するときは `codex plugin marketplace upgrade prentice7725` を実行し、新しいセッションを始めます。Codex CLI 0.177 で、二つのコマンドでインストールでき、スキルが `kouetsu:kouetsu` として一覧に載ることを確認しました。Codex は Claude ではありませんが、スキルの手順はモデルに依存しません。別レビューでスキルが言うサブエージェントは、Codex にあればそれを使い、なければ貼り付け用のレビュー依頼文を渡します。

### ChatGPT

ChatGPT はスキルを ZIP ファイルのアップロードで受け付けます。ZIP の中が `SKILL.md` を含む `kouetsu` フォルダ一つになるように `plugins/kouetsu/skills/kouetsu` フォルダを圧縮し、サイドバーの Skills からアップロードします（Add または Create > Upload from your computer。OpenAI はこのメニュー名を変えたことがあります）。Business と Enterprise のワークスペースでは、管理者がスキルのアップロードを許可している必要があります。

```
cd plugins/kouetsu/skills && zip -r kouetsu.zip kouetsu
```

ChatGPT はアップロードされたコピーを保管するので、リポジトリが変わったら新しい ZIP をアップロードし直します。この手順は OpenAI のヘルプ記事に沿ったもので、ここでは試していません。ChatGPT がコマンドを実行できない環境では、パターンを目で数えるので正確さが落ちます。

### スキルだけを使う（Claude Code）

Claude Code でプラグインの仕組みを使わずにスキルだけを使うときは、`plugins/kouetsu/skills/kouetsu` フォルダを `~/.claude/skills/kouetsu` にコピーします。更新するときは、もう一度コピーします。

### ファイル

```
kouetsu/
├── .claude-plugin/
│   └── marketplace.json          # /plugin marketplace add がプラグインを見つけるためのもの
├── plugins/
│   └── kouetsu/                  # プラグインとしてインストールされるものすべて
│       ├── .claude-plugin/
│       │   ├── plugin.json       # プラグインの情報
│       │   └── icon.png
│       ├── skills/
│       │   └── kouetsu/
│       │       ├── SKILL.md      # 三つの層と、作業ごとに読むファイル
│       │       └── references/
│       │           ├── ko.md     # 韓国語のパターン
│       │           ├── ja.md     # 日本語のパターン
│       │           ├── en.md     # 英語のパターン
│       │           ├── genres.md # ジャンル別チェックリスト
│       │           ├── write.md # 新しく書くときの手順
│       │           ├── revise.md # 既存の文章を直すときの手順
│       │           ├── diagnose.md # 書き直さずに診断する手順
│       │           ├── review.md # 別のレビュー担当に読ませる方法
│       │           ├── counting.md # 検索ツールでパターンを数える方法
│       │           └── sets.md   # 文書セットの相互チェック
│       ├── README.md             # インストール手順を含まない短いプラグイン紹介
│       └── LICENSE
├── README.md, README.ko.md, README.ja.md
└── LICENSE
```

`SKILL.md` は、トークンを節約するために英語で書いています。

## データ

kouetsu はコネクタを追加せず、ネットワークへの通信もしません。何がどこで動くかは次のとおりです。

- スキルは Claude への指示です。Claude は、依頼を受けたセッションの中で文章を読みます。
- パターンを数えるとき、Claude はもともと持っている検索ツール（Claude Code の Grep など）を使います。プラグインはスクリプトを追加しません。
- 長い文章の別レビュー（使い方を参照）は、Claude Code では同じセッション内のサブエージェントとして動きます。サブエージェントを起動できない環境では、文章を含むプロンプトを Claude が渡し、新しい会話に貼り付けるかどうかはユーザーが決めます。

## 使い方

### 書く

いつもどおり文章を頼んでください。例：「このブランチの PR の説明を書いて」

書く前に、Claude は受け取った材料をもとに五つの問いに答えます。誰が読むか、読んだ後に何ができるべきか、要点は何か、主張にどんな根拠が要るか、この文章が何を加えるか、です。材料から答えられない点は、Claude が仕分けて扱います。

- 前例や通常の慣行で決められるなら、Claude が決め、理由を書き、ユーザーが覆せるように Claude の判断だと明示します。
- ユーザーの業務ルール・費用・人・方針で決まることなら、ユーザーに任せます。任せ方は文章の長さで変わります。

| | 長い文章 | 短い文章 |
|---|---|---|
| 大きさ | 段落・リスト・表が五つ以上（コードブロックは数えず、長いリストは十項目ごとに一つと数える）、またはタイトルの下に見出しが二つ以上 | それより小さい文章 |
| よくある例 | 設計書、仕様書、提案書、記事 | メッセージ、メール、コミット、短い回答、要約 |
| ユーザー次第の点 | 下書きの前に Claude が質問します。一度に一つか二つずつ | 質問せずに書き、該当箇所ごとに `[要確認: 何を]` を文章の言語で残して、誰が答えられるかと何が止まるかを書きます。英語の文章なら `[needs confirmation: what]` です |
| 構成案 | 下書きの前に見せます | なし |
| 別レビュー | あり（下記参照） | なし。手順と指示文は例外 |

Claude はジャンルではなくブロックの数で決めます。そのため、四段落の報告書は短い文章で、六段落のコミットメッセージは長い文章です。ランブックやツールの説明のように、人やモデルが聞き返せないまま実行する手順と指示文は、長さに関係なく別レビューを通します。誤読がそのまま誤った操作になるからです。他の人が書いた長い文章を直すときは、直した文章を一回だけレビューします。

質問に答えられない、または事実を知る書き手が不在なら、そう伝えてください。Claude は長い文章も短い文章と同じように書き、抜けている箇所ごとに印を残し、質問しなかったことを渡すときに伝えます。大きさの判断も変えられます。短い文章として扱う、質問や別レビューを省く、短い文章でもレビューする、といった指示ができます。

### 直す

既存の文章を kouetsu で直すよう頼んでください。例：「この報告書を kouetsu で直して」。Claude は事実関係、確信度、敬体・常体と書き手の文体を保ち、点検に引っかかった文だけを直します。原文にない行為者・数値・出典は補いません。長い文章ならユーザーに質問し、短い文章なら `[要確認: 何を]` で示します。

直した後は、原文と直した文章から数値、名前、リンク、引用、否定、留保の表現を抜き出し、一つずつ残っているかを照合します。あるパターンを消して別のパターンが増えていないかも数え、何度も直し直さずに一回で終えます。渡すときには、元に戻した項目とそのまま残したパターンを伝えます。

Google ドキュメント、Notion、Confluence のように複数人で編集する文書では、コネクタが許す場合は提案やコメントとして直した内容を返し、ユーザーが望むときだけ本文を上書きします。文書を読むにはそのサービスのコネクタが必要で、kouetsu がコネクタを追加することはありません。

### 診断する

文章を kouetsu で診断するよう頼んでください。例：「この仕様書を kouetsu で診断して」。Claude は何も書き直しません。文に番号（`[S1]`、`[S2]`、…）を付け、問題ごとにタグを付け、層ごとに報告し、欠陥のある文の割合を示します。

| タグ | 層 | 意味 |
|---|---|---|
| `[blindspot]` | 内容 | 読み手が推測しなければならない、または読み手にない知識を前提にしている |
| `[inconsistent]` | 内容 | 文章の二か所が食い違っている |
| `[misread]` | 内容 | 文章から読み手が答えを得られるが、書き手の意図した答えではない |
| `[actor]` | 明確さ | 誰が何をするのかを文が隠している |
| `[vague]` | 明確さ | 言葉や数値が何を指すのか、読み手に分からない |
| `[empty]` | 明確さ | 消しても失うものがない |
| `[buried]` | 明確さ | 失敗・リスク・依頼が、読み手の見落とす位置にある |
| `[pattern:名前]` | 表面 | 一覧にある定型パターン |

盲点を探すとき、Claude は読み手がこの文章に持ってくる質問を5〜10個作り、文章だけを見て一つずつ答えます。その前に、文章の要点と、読んだ人が次に何をするかを自分の言葉で言い直します。言い直しや答えが間違っていれば、文章が誤読されうるということですが、間違いかどうかは意図を知る人にしか判断できません。そのため Claude はそれを見せてどれが間違っているかを尋ね、該当する文に `[misread]` を付けます。

短くした例です。入力：

> ログイン処理の改善の実施を行いました。これは単なるバグ修正ではなく、パラダイムの転換です。一部のテストで問題がありましたが、全体として良好と考えられます。

診断：

> 内容：要点と根拠がありません。何が変わったのか、マージしてよいのかを言っていません。
> [S1] `[actor]` `[pattern:「〜を行う」]` 誰がログイン処理の何を変えたのか？
> [S2] `[empty]` `[pattern:否定対比]`
> [S3] `[buried]` `[vague]` どのテストが失敗し、それはマージを止めるのか？
> 欠陥のある文：3文中3文。

### 長い文章の別レビュー

書き手は自分の文章の矛盾を見落とします。また、すでに知っているので、文章から抜けていることにも気づけません。そのため長い文章では、二人目の読み手が完成した文章を点検します。二人目の読み手は、文章と、想定読者を説明した一行だけを受け取ります。そして `[inconsistent]` と `[blindspot]`、自分の言葉で言い直した要点、読み手の質問への答えを報告します。

Claude は言い直しと答えを自分の意図と照らし合わせ、食い違った答えの根拠になった文に `[misread]` を付けます。読み手が最終的に意図を読み取れていても、「この文だけでは逆に読める」と報告した文もこれに含めます。読み手が正しい事実から導いた評価（例：「対応が遅かった」）は誤読ではなく、文章が答えるべき問いとして扱います。そのうえで、レビューで見つかったものをすべて直します。直すときと同じく事実と文体を保って前後を照合し、内容を足すときはユーザーが渡した資料にあるものだけを使います。

- Claude Code では、Claude が二人目の読み手をサブエージェントとして動かします。
- サブエージェントを起動できない環境では（環境によって異なります）、新しい会話に貼り付けるプロンプトを Claude が渡し、ユーザーが結果を持ち帰ります。新しい会話からはプラグインのファイルを開けないので、プロンプトにはファイルのパスではなく、読み手に必要なルールの本文が入ります。

直した後は、以前の版を見ていない新しい読み手が、直した文章をもう一度点検します。一回ごとに、文章をもう一度読んで報告を書く分のコストがかかります。書き直しで直せるものが残らないか、三回回したら止め、最後の回で残ったものを伝えます。すでに直した箇所を次の回がもう一度指摘したら、その文をもう一度手直しするのではなく、事実から書き直します。すでに `[要確認: 何を]` で示した空白は答えられる人にしか埋められないので、そのために回を重ねることはしません。こうした空白は、回が終わるのを待たずにユーザーに持っていきます。別レビューができなかったときは、Claude が文章を渡すときにそう明記します。

### 文書セットの相互チェック

複数の文書をまとめて点検するよう頼んでください。例：「このフォルダの文書が互いに合っているか kouetsu でチェックして」。原文と翻訳を指定してもかまいません。文書は一つずつならすべての点検を通っても、隣の文書と食い違うことがあります。そうなると読み手は、どちらに従えばよいか分かりません。

1. Claude は、文書ごとに状態（承認済み、草案、廃止）と適用範囲（フェーズ、リリース）を、文書に書かれているとおりに書き留めます。どの文書がどの事実の基準かがセットの中に書かれていればそれに従い、書かれていない部分だけを尋ねます。たとえば動作は仕様書、翻訳は原文が基準です。答えをもらうまでは、どちらの側にも立ちません。
2. 文書ごとに、用語、数値、識別子、状態、決定、担当者、リンクを位置とともに書き出します。数値には、何を、何あたりで、どの条件で測った値かも書き添えます。機械的に拾える項目は `grep` や `diff` などのコマンドで集めます。
3. 項目ごとに文書を突き合わせ、食い違いごとにすべての位置と値を挙げて報告します。同じものなのに値や名前が違う、同じ名前が別のものを指す、ある文書ではサポート終了なのに別の文書では使うよう書いてある、リンクやアンカーが切れている、内容が抜けている、といったものです。翻訳では否定と条件も文ごとに読みます。意味が逆になっても、数値と識別子はそのまま残るからです。文書の適用フェーズが違う、あるいは数値が別のものを測っているために生じた差は、食い違いではありません。二つの値が一致すべきかどうか分からないときは、両方の値を報告して尋ねます。食い違いとしなかった差は指摘の後に別に挙げ、その判断を確かめられるようにします。

報告は文書どうしがどこで食い違うかを示すだけで、どちらが正しいかは判定しません。件数は項目の種類ごとに示し、読んだ文書の数と突き合わせた項目の数を分けて書きます。直すよう頼まれたら、基準と食い違う文書を直し、一つの項目をすべての文書で一度に直します。

### パターンを数える

モデルは目で数えるとよく間違えます。そのため Claude は、パターン、太字、見出しを検索ツールで一つずつ数えます。Claude Code では Grep、Claude アプリではコード実行環境の `grep` などです。コード、引用、パターンを例として挙げただけの部分は数えず、ジャンルが求める形式のようにパターンごとに書かれた例外も除きます。長い文章では、全体の数よりもどこに集中しているかを見ます。多く出たことは見直す理由であって、判定ではありません。

## 常に適用したい場合

スキルは、Claude が文章を書く・レビューする作業だと判断したときだけ読み込まれます。Claude Code の作業報告のように毎回出る文章にも適用するには、モデルが必ず読む場所に要点を書いておきます。Claude Code では `CLAUDE.md`、Claude アプリではプロジェクトの指示、Codex では `AGENTS.md` です。

```markdown
## Writing
- Put the conclusion, result, or request in the first sentence.
- Name the actor when it is not already clear from context. Replace pointers and labels coined during the work with real names.
- Separate what was verified from what was not.
- Delete sentences that carry no information.
```

ルールが英語でも、どの言語の出力にも効きます。翻訳してもかまいません。

## 限界

- この点検は下限です。通過しても良い文章になるとは限りません。
- 表面のパターンだけを消すと、見分けにくいスロップになるだけです。内容と明確さを先に直します。
- 文章に責任を持つのは、それを送り出す人です。スキルはその人が判断すべき点を示すだけで、判断を代わりにはしません。

## ライセンス

MIT。[LICENSE](LICENSE) を参照してください。

## 参考にした文章

- [Why AI slop is hard to read](https://zonderlabs.com/slop) (Zonder Labs): 明確さの三つの欠陥
- [No AI Slop: A Manifesto](https://www.slopmanifesto.com/) (AIE Code Summit 2026): 責任とレビューコスト
- [How we use AI without making AI slop](https://ahrefs.com/blog/how-we-use-ai-without-making-ai-slop/) (Ahrefs): 下書きの前に決める五つのこと
- [I'm becoming AI blind](https://cymerys.com/w/im-becoming-ai-blind) (cymerys): 読み手が読み飛ばすようになる過程
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing): 兆候は問題を指し示すだけで、問題そのものではないという見方
- [doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) (Anthropic): 文脈を持たない読み手で文書を試す方法
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/)、[asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (Dustin Yuchen Teng): 読み手が聞き返せない文章のためのルール
- ジャンル別チェックリスト：[How to Write a Git Commit Message](https://cbea.ms/git-commit/)（Chris Beams）、[Conventional Commits 1.0.0](https://www.conventionalcommits.org/)、[Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html)（Google Engineering Practices）、[Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/)（Google SRE 本 15 章）、[Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)（Malte Ubl）
- 韓国語のパターン：国立国語院「쉬운 공공언어 쓰기 길잡이」（2014）と「한눈에 알아보는 공공언어 바로 쓰기」（2022）、[「영한 번역에 나타난 번역투 문장」](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf) (김순영, 《새국어생활》 2012), [Korean Localization Style Guide](https://download.microsoft.com/download/5/b/6/5b62389f-4e3b-4c77-bc18-94efba2fa7bb/kor-kor-StyleGuide.pdf) (Microsoft), [내용 작성 가이드](https://developers.kakao.com/docs/latest/ko/documentation-guideline/document-content-open) (Kakao Developers), [기술 문서 작성 원칙](https://tech.kakaoenterprise.com/110) (카카오엔터프라이즈), [im-not-ai](https://github.com/epoko77-ai/im-not-ai) (epoko77-ai)、イ・スヨル、イ・オドク、キム・ジョンソンの本（要約を通して）
- 日本語のパターン：[「公用文作成の考え方」](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93650001_02.pdf) (文化審議会, 2022), [「敬語の指針」](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf) (文化審議会, 2007), [textlint-ja](https://github.com/textlint-ja) のルール（[ja-no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression)、[ja-no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase)）、[textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing)、本多勝一『日本語の作文技術』（要約を通して）
