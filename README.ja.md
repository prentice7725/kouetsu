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

更新するときは `codex plugin marketplace upgrade prentice7725` を実行し、新しいセッションを始めます。Codex CLI 0.177 で、二つのコマンドでインストールでき、スキルが `kouetsu:kouetsu` として一覧に載ることを確認しました。Codex は Claude ではありませんが、スキルの手順はモデルに依存しません。

### ChatGPT

ChatGPT はスキルを ZIP ファイルのアップロードで受け付けます。ZIP の中が `SKILL.md` を含む `kouetsu` フォルダ一つになるように `plugins/kouetsu/skills/kouetsu` フォルダを圧縮し、サイドバーの Skills からアップロードします（Add または Create > Upload from your computer。OpenAI はこのメニュー名を変えたことがあります）。Business と Enterprise のワークスペースでは、管理者がスキルのアップロードを許可している必要があります。

```
cd plugins/kouetsu/skills && zip -r kouetsu.zip kouetsu
```

文書セットの相互チェックも使うなら、`kouetsu-sets` フォルダを同じ方法で別にアップロードします。ChatGPT はアップロードされたコピーを保管するので、リポジトリが変わったら新しい ZIP をアップロードし直します。この手順は OpenAI のヘルプ記事に沿ったもので、ここでは試していません。ChatGPT がコマンドを実行できない環境では、パターンを目で数えるので正確さが落ちます。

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
│       │   ├── kouetsu/
│       │   │   ├── SKILL.md      # 三つの層と、直すとき・診断するときのルール
│       │   │   └── references/
│       │   │       ├── ko.md     # 韓国語のパターン
│       │   │       ├── ja.md     # 日本語のパターン
│       │   │       └── en.md     # 英語のパターン
│       │   └── kouetsu-sets/
│       │       └── SKILL.md      # 文書セットの相互チェック（別に呼ばれるスキル）
│       ├── README.md             # インストール手順を含まない短いプラグイン紹介
│       └── LICENSE
├── README.md, README.ko.md, README.ja.md
└── LICENSE
```

`SKILL.md` は、トークンを節約するために英語で書いています。

## データ

kouetsu はコネクタを追加せず、ネットワークへの通信もしません。何がどこで動くかは次のとおりです。

- スキルは Claude への指示です。Claude は、依頼を受けたセッションの中で文章を読みます。
- パターンを探すとき、Claude はもともと持っている検索ツール（Claude Code の Grep など）を使います。プラグインはスクリプトを追加しません。

## 使い方

### 書く

普段どおりに文章を頼んでください。例：「このブランチの PR の説明を書いて」

このスキルは書き方ではなく点検です。文章はその種類の慣例どおりに書きます。社内のお知らせなら、件名、挨拶、結びの言葉、事前に保存するよう促す一文を入れます。そのあとで三つの層を点検します。慣例は事実の代わりにはなりません。改めて連絡するという約束は、材料にあるときだけ書きます。

書く前に、Claude は受け取った材料から五つの問いに答えます。誰が読むのか、読んだあと何ができるようになるべきか、要点は何か、どの主張に根拠が要るか、この文章が何を足すのか、です。

材料から答えられない空白を、もっともらしい例や数値で埋めることはしません。読み手がそれなしでは動けない空白にだけ、文章の中に `[要確認: 何を]` を残します。開始時刻のないメンテナンス告知がその例です。それ以外に尋ねたいことは文章に入れず、返答で尋ねます。印が多いと、文章をそのまま使えなくなるためです。印と質問ごとに、誰が答えられるか、それまで何が止まるかを書きます。英語の文章では印は `[needs confirmation: what]` です。

### 直す

既存の文章を kouetsu で直すよう頼んでください。例：「この報告書を kouetsu で直して」。Claude は原文が述べていることを保ちます。事実、数値、否定、確信の度合い、約束です。述べ方は、読み手の得になるときに変えます。見出しで分ける、項目を箇条書きにする、順序を変える、中身のない文を削る、読み手が知らないかもしれない用語に意味を数語添える、といったことです。原文にない行為者・数値・出典・原因・見通し・評価・約束は補わず、返答で書き手に尋ねます。読み手がそれなしでは動けないときだけ、文章の中に `[要確認: 何を]` と書きます。

直したあと、原文と比べて、数値、名前、識別子、引用、否定、留保の表現が一つずつ残っているかを確かめます。何度も直し直さず、一回で終えます。要点や根拠がそもそもない文章なら、文を磨く前にそう伝えます。

### 診断する

文章を書き換えずに見てほしいと頼んでください。例：「この仕様書を kouetsu で診断して」。Claude は何も書き換えず、読み手の負担が最も大きい問題から数点を報告します。問題ごとに、どこにあるか、読み手が何を判断できないか、または何を誤解するか、どう直せばよいかを書きます。

- 原因一つにつき指摘は一つです。一つの文に、埋もれた失敗、曖昧な語、定型表現が重なっていても、指摘は一つです。
- 定型パターンは、繰り返されているか、何かを隠しているときだけ取り上げます。
- 読み手が尋ねるはずなのに文章が答えていないことを探します。
- 文章を読めば決まることは、どちらが誤りかを伝えます。一つの表だけが前後の表と違う場合がそうです。書き手には、文章だけでは決められないことだけを尋ねます。
- 書き手のすることを変えない指摘は付け加えません。
- 直すほどの問題がなければ、ないと伝えます。

短くした例です。入力：

> ログインフローに関する改善作業が行われました。これは単なるバグ修正ではなく、パラダイムの転換です。一部のテストで問題がありましたが、全体的には良好と思われます。

診断：

> 1. マージしてよいか判断できません。どのテストがどう失敗したのか、それがマージを止めるのかを書いてください。
> 2. 何が変わったのかが書かれていません。一文目を、誰がログインフローの何を変えたかに書き換えれば、二文目は削れます。

1.x は文ごとに番号とタグを付け、層ごとに報告していました。2.0 でやめました。報告が長くなり、直すべき問題が埋もれたためです。

### 文書セットの相互チェック

同じプラグインに入っている別のスキル `kouetsu-sets` が担当します。複数の文書を互いに照合するよう頼んだときだけ使われます。例：「このフォルダの文書が互いに合っているかチェックして」。原文と翻訳を指定することもできます。文書は一つずつなら問題なく読めても、隣の文書と食い違うことがあり、そのとき読み手はどちらに従えばよいか分かりません。

1. Claude は文書ごとに、状態（承認済み、草案、廃止）と適用範囲（フェーズ、リリース）を文書に書かれているとおりに記録します。どの文書がどの種類の事実の基準かがセットの中に書かれていればそれに従い、書かれていない部分だけを尋ねます。答えをもらうまでは、どちらの側にも立ちません。
2. 文書ごとに、用語、数値、識別子、状態、決定、担当者、リンクを位置とともに書き出します。数値には、何を、何あたりで、どの条件で測った値かも書きます。
3. 項目ごとに文書を照合し、食い違う箇所について、すべての位置と値を報告します。翻訳では、否定と条件を文単位でも読みます。意味が逆になっても、数値と識別子はそのまま残るからです。適用フェーズが違う場合や、別のものを測った数値どうしの差は、不一致とは扱いません。

報告は、文書がどこで食い違うかを示すだけで、どちらが正しいかは判定しません。修正を頼むと、基準と異なる文書を直し、一つの項目をすべての文書で一度に直します。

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
- 韓国語のパターン：国立国語院「쉬운 공공언어 쓰기 길잡이」（2014）と「한눈에 알아보는 공공언어 바로 쓰기」（2022）、[「영한 번역에 나타난 번역투 문장」](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf) (김순영, 《새국어생활》 2012), [Korean Localization Style Guide](https://download.microsoft.com/download/5/b/6/5b62389f-4e3b-4c77-bc18-94efba2fa7bb/kor-kor-StyleGuide.pdf) (Microsoft), [내용 작성 가이드](https://developers.kakao.com/docs/latest/ko/documentation-guideline/document-content-open) (Kakao Developers), [기술 문서 작성 원칙](https://tech.kakaoenterprise.com/110) (카카오엔터프라이즈), [im-not-ai](https://github.com/epoko77-ai/im-not-ai) (epoko77-ai)、イ・スヨル、イ・オドク、キム・ジョンソンの本（要約を通して）
- 日本語のパターン：[「公用文作成の考え方」](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93650001_02.pdf) (文化審議会, 2022), [「敬語の指針」](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf) (文化審議会, 2007), [textlint-ja](https://github.com/textlint-ja) のルール（[ja-no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression)、[ja-no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase)）、[textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing)、本多勝一『日本語の作文技術』（要約を通して）
