# kouetsu

English | [한국어](README.ko.md) | [日本語](README.ja.md)

kouetsu is a Claude plugin for text that other people will read. The name is the Japanese word 校閲 (Korean 교열): the editor's check of a text for facts and consistency before it is published. Instead of hunting for words that sound like AI, it has Claude check what the reader will pay for, in three layers: content first, then clarity, then surface patterns.

## What slop means here

Slop is text where the writer saved effort and the reader pays for it. The reader has to work out what is true, what matters, or what a sentence means. Text a person wrote can be slop, and text a model wrote need not be.

The skill checks three layers in order, because fixing a lower layer does nothing while the one above it is empty.

1. Content: is there something to say, and can the writer stand behind it?
2. Clarity: can each sentence be read without decoding?
3. Surface: are there stock patterns that make the reader skip before reading, such as "it's not X, it's Y" or a closing line that only repeats the paragraph?

## When it runs

Claude loads the skill when you ask it to draft, rewrite, or review prose for other people, even if you do not name the skill. Examples are PR descriptions, commit messages, READMEs, design docs, specs, postmortems, runbooks, error messages, tool descriptions, reports, proposals, emails, and team updates. Claude decides on its own whether a request is that kind of task, so it can miss one. To be sure, name it: "with kouetsu".

It does not review code, and it does not apply to fiction, poetry, or one-line answers.

It works on text in any language. Korean, Japanese, and English also have their own pattern lists in `references/`. For other languages, the first two layers and the table of patterns common to all languages (in `SKILL.md`) still apply, but there is no language-specific list.

## Install

kouetsu is a Claude plugin that contains one skill. It works in Claude Code and in the Claude app, and the same files also install in OpenAI's Codex and ChatGPT, which read the same `SKILL.md` format. It contains only Markdown and JSON files and an icon image, and nothing in it runs code.

### Claude Code

Run these two commands in Claude Code:

```
/plugin marketplace add prentice7725/kouetsu
/plugin install kouetsu@prentice7725
```

To update, run `/plugin marketplace update prentice7725`, then start a new session.

To try a local copy without installing it, run `claude --plugin-dir ./kouetsu/plugins/kouetsu` from the folder that contains your clone.

### Claude app

This means Claude on the web and in the desktop app. Skills are available on the Free, Pro, Max, Team, and Enterprise plans and run only with code execution on. On an individual plan, turn it on under Settings > Capabilities. On Team and Enterprise, an owner turns it on in the organization settings, and the organization's settings also decide whether members can add plugins; if the Plugins menu is missing, ask an owner. Then add the plugin in one of two ways:

- Under Customize > Plugins > Add > Add marketplace, enter `https://github.com/prentice7725/kouetsu`. The app follows this repository, so you get updates.
- Download the repository as a ZIP (Code > Download ZIP on GitHub) and upload it under Customize > Plugins > Add > Upload plugin. The app keeps that copy, so upload a new ZIP after this repository changes.

### Codex

Codex reads this repository's Claude plugin files as they are. Run these two commands in a terminal:

```
codex plugin marketplace add prentice7725/kouetsu
codex plugin add kouetsu@prentice7725
```

To update, run `codex plugin marketplace upgrade prentice7725`, then start a new session. Tested with Codex CLI 0.177: both commands install the plugin, and Codex lists the skill as `kouetsu:kouetsu`. Codex is not Claude, but the skill's steps do not depend on the model.

### ChatGPT

ChatGPT accepts skills as uploaded ZIP files. Zip the `plugins/kouetsu/skills/kouetsu` folder so that the ZIP holds one `kouetsu` folder with `SKILL.md` inside, then upload it from the Skills section of the sidebar (Add or Create > Upload from your computer; OpenAI has renamed this menu before). In Business and Enterprise workspaces, an admin must allow skill uploads.

```
cd plugins/kouetsu/skills && zip -r kouetsu.zip kouetsu
```

To use the cross-document check as well, upload the `kouetsu-sets` folder the same way. ChatGPT keeps the uploaded copy, so upload a new ZIP after this repository changes. This path follows OpenAI's help articles and has not been tested here. Where ChatGPT cannot run commands, it counts patterns by reading, which is less reliable.

### Only the skill (Claude Code)

To use the skill in Claude Code without the plugin system, copy the `plugins/kouetsu/skills/kouetsu` folder into `~/.claude/skills/kouetsu`. To update, copy it again.

### Files

```
kouetsu/
├── .claude-plugin/
│   └── marketplace.json          # lets /plugin marketplace add find the plugin
├── plugins/
│   └── kouetsu/                  # everything the plugin installs
│       ├── .claude-plugin/
│       │   ├── plugin.json       # plugin manifest
│       │   └── icon.png
│       ├── skills/
│       │   ├── kouetsu/
│       │   │   ├── SKILL.md      # the three layers, and the rules for revising and diagnosing
│       │   │   └── references/
│       │   │       ├── ko.md     # Korean patterns
│       │   │       ├── ja.md     # Japanese patterns
│       │   │       └── en.md     # English patterns
│       │   └── kouetsu-sets/
│       │       └── SKILL.md      # checking documents against each other (a separate skill)
│       ├── README.md             # short plugin description without setup steps
│       └── LICENSE
├── README.md, README.ko.md, README.ja.md
└── LICENSE
```

`SKILL.md` is written in English to use fewer tokens.

## Data

kouetsu adds no connector and makes no network requests. What runs, and where:

- The skill is instructions for Claude. Claude reads your text in the session where you asked for it.
- To search for patterns, Claude uses the search tools it already has, such as Grep in Claude Code. The plugin adds no scripts.

## Usage

### Write

Ask for the text as you normally would. Example: "Write the PR description for this branch."

This skill is a check, not a style. Claude writes the text the way its kind is written: a company notice has a title line, a greeting, a courteous close, and a reminder of what to save beforehand. Then it checks the three layers. Convention does not replace facts: Claude adds a promise to follow up only when the material makes one.

Before writing, Claude answers five questions from the material you gave it: who reads this, what they should be able to do afterwards, what the point is, which claims need evidence, and what the text adds.

Claude does not fill a gap in the material with a plausible example or number. It marks a gap inside the text, as `[needs confirmation: what]`, only when the reader cannot act without it, such as a maintenance notice with no start time. Anything else it would ask goes in its reply, not in the text, because a text full of marks cannot be used as written. For each mark and question it says who can answer and what stays blocked until they do. In Korean text the mark is `[확인 필요: …]`, in Japanese `[要確認: …]`.

### Revise

Ask Claude to revise an existing text with kouetsu. Example: "Revise this report with kouetsu." Claude keeps what the original says: facts, numbers, negations, certainty, and commitments. It changes how the original says it when the reader gains: it splits the text under headings, turns items into a list, reorders, cuts a sentence that carries nothing, and adds a few words that say what a term means for a reader who may not know it. It does not supply an actor, a number, a source, a cause, a forecast, an evaluation, or a promise the original lacks: it asks the author in its reply, and marks the gap inside the text only when the reader cannot act without it.

After revising, Claude compares the result with the original and checks that each number, name, identifier, quotation, negation, and hedge survived. It revises in one pass. When the text has no point or no evidence at all, Claude says so before polishing sentences.

### Diagnose

Ask Claude to look at a text without changing it. Example: "Diagnose this spec with kouetsu." Claude rewrites nothing. It reports the few problems that cost the reader most, the costliest first. For each one it says where it is, what the reader cannot tell or will get wrong, and what would fix it.

- One finding per cause. A buried failure, a vague word, and a stock phrase in one sentence are one finding.
- Claude mentions a stock pattern only when it repeats or hides something.
- Claude looks for what the reader would ask that the text does not answer.
- When the text itself settles a question, such as one table that disagrees with the tables around it, Claude says which place is wrong. It asks the author only what the text cannot settle.
- Claude leaves out findings that would not change what the author does.
- When the text has no problem worth fixing, Claude says so.

A shortened example. Input:

> Improvements to the login flow have been made. This is not just a bug fix but a paradigm shift. There were issues in some tests, but overall it looks good.

Diagnosis:

> 1. The reader cannot tell whether this can be merged. Say which tests failed, how, and whether that blocks the merge.
> 2. The text does not say what changed. Replace the first sentence with who changed what in the login flow; the second sentence can then go.

Version 1.x numbered every sentence, tagged each problem, and reported layer by layer. Version 2.0 dropped that: the report grew long and buried the problems worth fixing.

### Checking documents against each other

A second skill in the same plugin, `kouetsu-sets`, does this. It runs only when you ask Claude to check several documents against each other. Example: "Check that the docs in this folder agree." You can also name an original and its translations. Each document can read well on its own and still contradict its neighbor, and then the reader cannot tell which one to follow.

1. Claude records each document's status (approved, draft, superseded) and scope (phase, release) as the document states them. When the set says which document is the authority for which kind of fact, Claude follows that and asks only about what the set leaves open. Until you answer, it takes neither side.
2. For each document Claude lists the terms, numbers, identifiers, statuses, decisions, owners, and links, each with its location. For a number it also records what is measured, per what, and under which condition.
3. Claude compares the documents item by item and reports every location and value where they disagree. In a translation it also reads negations and conditions sentence by sentence, because a reversed meaning keeps every number and identifier. A difference that comes from a different phase, or from two numbers that measure different things, is not a disagreement.

The report says where the documents disagree, not which side is right. When you ask for fixes, Claude changes the documents that differ from the authority, and fixes one item in every document at once.

## Applying it all the time

The skill loads only when Claude decides the task is writing or reviewing prose. To cover text that appears in every turn, such as Claude Code's work reports, put the core rules where the model always reads them: `CLAUDE.md` in Claude Code, a project's instructions in the Claude app, or `AGENTS.md` in Codex.

```markdown
## Writing
- Put the conclusion, result, or request in the first sentence.
- Name the actor when it is not already clear from context. Replace pointers and labels coined during the work with real names.
- Separate what was verified from what was not.
- Delete sentences that carry no information.
```

These rules apply to output in any language. You can also translate them.

## Limits

- The checks are a floor. Passing them does not make text good.
- Removing surface patterns alone produces slop that is harder to spot. Fix content and clarity first.
- The person who sends the text owns it. The skill shows where that person must judge. It does not judge for them.

## License

MIT. See [LICENSE](LICENSE).

## References

- [Why AI slop is hard to read](https://zonderlabs.com/slop) (Zonder Labs): three clarity defects
- [No AI Slop: A Manifesto](https://www.slopmanifesto.com/) (AIE Code Summit 2026): responsibility and review cost
- [How we use AI without making AI slop](https://ahrefs.com/blog/how-we-use-ai-without-making-ai-slop/) (Ahrefs): five things to settle before drafting
- [I'm becoming AI blind](https://cymerys.com/w/im-becoming-ai-blind) (cymerys): how readers learn to skip
- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing): signs point to a problem and are not the problem
- Korean patterns: 국립국어원 「쉬운 공공언어 쓰기 길잡이」 (2014) and 「한눈에 알아보는 공공언어 바로 쓰기」 (2022), [「영한 번역에 나타난 번역투 문장」](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf) (김순영, 《새국어생활》 2012), [Korean Localization Style Guide](https://download.microsoft.com/download/5/b/6/5b62389f-4e3b-4c77-bc18-94efba2fa7bb/kor-kor-StyleGuide.pdf) (Microsoft), [내용 작성 가이드](https://developers.kakao.com/docs/latest/ko/documentation-guideline/document-content-open) (Kakao Developers), [기술 문서 작성 원칙](https://tech.kakaoenterprise.com/110) (카카오엔터프라이즈), [im-not-ai](https://github.com/epoko77-ai/im-not-ai) (epoko77-ai), and books by 이수열, 이오덕, and 김정선 (through summaries)
- Japanese patterns: [「公用文作成の考え方」](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93650001_02.pdf) (文化審議会, 2022), [「敬語の指針」](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf) (文化審議会, 2007), [textlint-ja](https://github.com/textlint-ja) rules such as [ja-no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression) and [ja-no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase), [textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing), and 本多勝一『日本語の作文技術』 (through summaries)
