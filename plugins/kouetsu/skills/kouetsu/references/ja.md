# Japanese patterns

Not a banned-word list. Fix these when they repeat, and only after fixing the cause (content and clarity). A search finds candidates; read each hit in context before you count it, and drop hits that fall under an exception.

## Sentences and words

- **Nominalization with 「〜を行う」**: 「検証の実施を行いました」→「検証しました」. Rewrite chains like 「〜における〜の〜」 with a subject and a verb. Search: `の実施を行|を行う|を行い|を行っ|を行わ|を行え|を行います`. Exception: 「を行う」 after a katakana or Latin-script noun (「デプロイを行う」「ビルドを行う」) and 「処理を行う」 are ordinary usage; do not count them.
- **「〜することができます」**: if it is a verified fact rather than a possibility or unverified proposal, state it directly in the document's register (「〜します／〜できます」 or 「〜する／〜できる」). The negative works the same way: 「〜することはできません」→「〜できません」. Search: `することができ|することはでき`. Exception: keep it when the short form is awkward or unclear (「察することができる」).
- **Chains of 「の」**: three or more 「の」 in one phrase (「本システムの認証機能の設定画面の項目」) make the reader work out what modifies what. Unpack with a verb or a particle that says the relation. Search: `[^、。そこあども]の[^、。の]{1,8}の[^、。の]{1,8}の`. Exception: 「の」 that turns a clause into a noun (「動くのは」「ないので」).
- **Roundabout 「ということ」 and 「という形」**: 「再起動が必要ということになります」→「再起動が必要です」. Search: `ということになり|ということになる|ということです|という形で|という形になり|という形になる|というふうに|というような形|といった形で`. Exception: hearsay (「担当者によると、明日になるということです」).
- **Double negatives**: 「対応できないわけではない」 makes the reader undo two negations to find the claim. State it positively, and say the condition if there is one. Search: `なく(も|は)(ない|ありません)|ない(でも|では|ことは|ことも)(ない|ありません)|ないわけ(では|でも)(な|あり)|ないとは限(ら|り)|ないとは言い切れ|ないとは(いえ|言え)(な|ませ)`. Exception: an adjective that itself ends in 「ない」 (「危なくはない」).
- **Chained 「が」 and long sentences**: a sentence that joins clauses with 「〜が、〜が、」, or runs past three or four 読点, loses the reader. Split it. Japanese has no reliable word count, so search by length: `[^。]{80,}` finds sentences of 80 characters or more, and `、[^。]*、[^。]*、[^。]*、` finds four or more 読点. Exception: a list of nouns or examples separated by 読点, and code, links, or English text inside the sentence. A long sentence is a reason to read it again, not a finding: split it when the reader has to hold the first half to understand the second.
- **Passives with no actor**: 「設定の変更が行われました」「〜が推奨されます」 hide who acts. Name the actor when the source states one. When the passive already names the actor (「チームによって実施された」), make the actor the subject: 「チームが実施した」. Search: `が行われ|が実施され|が実行され|が推奨され|が求められ|が期待され|によって(実施|実行|作成|管理|処理|生成)され|によって行われ`. Exception: the actor truly does not matter, or the source does not say (then ask or mark it), and 「〜とされている」 for an established view.
- **Vague quantities, timing, and criteria**: 「適切な値」「早めに」「いくつか」「必要に応じて」 leave the reader to guess the number, time, or condition. Give the value, or mark it as a gap. Search: `適切な|適切に|適宜|必要に応じて|いくつか|幾つか|多少|早めに|しばらく|当面|ある程度|一定の|十分な|十分に|ほとんど|一部の`. Exception: the sentence already gives the value, or the period cannot be known (「当面」 with the reason).
- **「等」 and 「など」 as a hedge**: 「ログ等を確認する」 hides what else to check. List the items, or say that the list is open and why. Search: `等の|等を|等が|等に|等は|等で|等、|等。|などの|などを|などが|などに|などは|などで|など、|など。`. Exception: an example list where the rest really is open, and words that contain 「等」 (「同等」「上等」「平等」).
- **「〜する必要があります」 in steps**: in a procedure, 「再起動する必要があります」 leaves it unclear whether the reader should do it now. Write the action: 「再起動します」「再起動してください」. Search: `必要があります|必要がある`. Exception: a sentence about whether something is needed (「移行する必要があるかを確認します」).

## Tone and framing

- **Metaphorical and anthropomorphized verbs**: 「静かに壊れる」「時間を溶かす」「地味に効く」「解像度が上がる」「黙ってスキップする」 → state what actually happens in plain Japanese without inventing details the source does not state. Keep neutral inanimate subjects for observable system behavior (「スクリプトがファイルを出力する」), but remove intent or emotion given to tools or concepts (「ガイドラインが規律を要求する」).
- **Compulsive explicit subjects and pronouns**: repeated 「私たちは」「それは」「これは」 → omit when the actor is already clear from the previous sentence; if 「これは」 or 「それは」 points to something ambiguous, replace it with the actual noun instead. Name the actor again only when it changes or responsibility would otherwise blur. Search: `(^|。)(これは|それは|これにより|これらは|それにより)`.
- **Hedged endings and evaluative closers**: 「〜と言えるでしょう」「〜といえます」「〜と考えられます」「〜かもしれません」「高い水準で実現されている」 → assert if sure; otherwise state what is uncertain or cite the concrete result. Search: `と言える|といえる|と言えます|といえます|と考えられる|と考えられます|かもしれない|かもしれません`.
- **Empty modifiers**: 「さまざまな」「多岐にわたる」「効果的な」「重要な役割を果たす」「強固な土台」 → be specific, or delete. Search: `さまざまな|様々な|多岐にわたる|効果的な|重要な役割|強固な`.
- **Inflated significance**: 「画期的」「革命的」「パラダイムシフト」「可能性を解き放つ」 for an ordinary change. Say what changes. Search: `革命的|画期的|ゲームチェンジャー|パラダイムシフト|次世代の|最先端の|究極の|完璧な|魔法のよう|可能性を解き放|根本的に変革`. Exception: a source that measured the claim.
- **Signposting and metadiscourse prefaces**: 「〜について見ていきましょう」「まとめると」「結論として」「いかがでしたか」「整理すると」 and metadiscourse prefaces like 「ここで確認しておきたい」「補足しておきます」 → delete and go straight to the content (keep procedural 「〜しておきます」 that means doing a step in advance). Search: `見ていきましょう|まとめると|結論として|いかがでしたか|整理すると`.
- **Chat residue**: 「もちろんです」「素晴らしい質問ですね」「お役に立てれば幸いです」「お気軽にご質問ください」 → delete. Search: `もちろんです|素晴らしい質問|良い質問|参考になれば幸い|お役に立てれば|お気軽に|いかがでしたでしょうか|について解説しました`.
- **Negative parallelism**: repeated 「単なるXではなく、Yです」「XだけでなくYも」 → state Y. Search: `単なる|だけでなく|ではなく`. Exception: a real contrast the reader needs (「旧APIではなく、新APIを使ってください」).
- **Repeated sentence-initial connectives**: 「また、」「さらに、」「そして、」 opening sentence after sentence. Let the order of sentences carry the logic, or merge them. Search: `(^|。)(また|さらに|そして|加えて|一方で|これにより|このように)、`.

## Punctuation, register, and vocabulary

- **Pause-only commas and uniform short-sentence rhythm**: drop 読点 placed after a short subject or object just for pause; keep them to prevent misreading and to mark clause breaks. A comma is needed when a short modifier comes before a long one; put the long modifier first instead, and the comma is no longer needed (「前提を、経路が変わったので見直す」→「経路が変わったので前提を見直す」). Avoid monotonous runs of identically sized short sentences with one comma each.
- **Runs of 体言止め**: even in bullet lists, write full sentences when the relations between items disappear.
- **Stacked keigo**: repeated 「〜させていただきます」 → once is enough. Search: `させていただ`. Exception: the writer acts with the reader's permission and benefits from it (「資料を使わせていただきます」), which is the use the honorifics guideline accepts.
- **「〜になります」 for something that simply is**: 「要件定義書になります」→「要件定義書です」. Search: `になります`. Exception: a real change or result (「設定が有効になります」「合計は3,000円になります」), and 「ということになります」, which is counted under 「ということ」.
- **Register drift (`です・ます` vs `だ・である`)**: do not mix 敬体 and 常体 in one document, and do not convert an author's `だ・である` draft to `です・ます` during revision just because it is a technical document. Exception: quotations, subordinate clauses, and bullet lists may end differently from the body.
- **Katakana inflation (with loanword guard)**: do not rename plain things with grand loanwords, but do not force everyday technical loanwords (「コンポーネント」「デプロイ」「レビュー」) into awkward kanji equivalents either.

## Sources

The items above paraphrase these; none is quoted. The repository README lists where to find each one.

- 文化審議会, 「公用文作成の考え方」 (2022)
- 文化審議会, 「敬語の指針」 (2007)
- textlint-ja rules: ja-no-redundant-expression, ja-no-weak-phrase, no-double-negative-ja, no-doubled-conjunction, no-doubled-conjunctive-particle-ga, max-ten
- textlint-rule-preset-ai-writing (textlint-ja): its list of inflated words only. Its suggested replacements are not used, because several are empty modifiers by the rule above.
- 本多勝一, 『日本語の作文技術』: the order of modifiers and the use of 読点, read through summaries
