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

Commit messages, PR descriptions, incident postmortems, design docs or RFCs, and procedures and instructions also have a checklist in `references/genres.md`. It lists what the reader of each genre comes for, such as the reason for a commit or the owner of each postmortem action item, and Claude checks that none of it is missing. Procedures and instructions cover text that a person or a model carries out without being able to ask what a sentence means: runbooks, setup steps, error messages, tool descriptions, and instructions for agents. Their checklist borrows the rules of ASD-STE100 (Simplified Technical English) that fit this skill, such as one action per step and warnings before the step they apply to. A template your repository or organization already uses takes precedence.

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

To update, run `codex plugin marketplace upgrade prentice7725`, then start a new session. Tested with Codex CLI 0.177: both commands install the plugin, and Codex lists the skill as `kouetsu:kouetsu`. Codex is not Claude, but the skill's steps do not depend on the model. Where the skill says "subagent" for the separate review, Codex uses its own subagents if it has them, and otherwise hands you a reviewer prompt to paste.

### ChatGPT

ChatGPT accepts skills as uploaded ZIP files. Zip the `plugins/kouetsu/skills/kouetsu` folder so that the ZIP holds one `kouetsu` folder with `SKILL.md` inside, then upload it from the Skills section of the sidebar (Add or Create > Upload from your computer; OpenAI has renamed this menu before). In Business and Enterprise workspaces, an admin must allow skill uploads.

```
cd plugins/kouetsu/skills && zip -r kouetsu.zip kouetsu
```

ChatGPT keeps the uploaded copy, so upload a new ZIP after this repository changes. This path follows OpenAI's help articles and has not been tested here. Where ChatGPT cannot run commands, it counts patterns by reading, which is less reliable.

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
│       │   └── kouetsu/
│       │       ├── SKILL.md      # the three layers and which file each job reads
│       │       └── references/
│       │           ├── ko.md     # Korean patterns
│       │           ├── ja.md     # Japanese patterns
│       │           ├── en.md     # English patterns
│       │           ├── genres.md # what each genre's reader needs
│       │           ├── write.md # steps for writing new text
│       │           ├── revise.md # steps for revising existing text
│       │           ├── diagnose.md # steps for diagnosis without rewriting
│       │           ├── review.md # testing with a separate reader
│       │           ├── counting.md # counting patterns with a search tool
│       │           └── sets.md   # checking documents against each other
│       ├── README.md             # short plugin description without setup steps
│       └── LICENSE
├── README.md, README.ko.md, README.ja.md
└── LICENSE
```

`SKILL.md` is written in English to use fewer tokens.

## Data

kouetsu adds no connector and makes no network requests. What runs, and where:

- The skill is instructions for Claude. Claude reads your text in the session where you asked for it.
- To count patterns, Claude uses the search tools it already has, such as Grep in Claude Code. The plugin adds no scripts.
- The separate review for long text (see Usage) runs as a subagent in the same session in Claude Code. Where Claude cannot start a subagent, it gives you a prompt that contains the text, and you decide whether to paste it into a new conversation.

## Usage

### Write

Ask for the text as usual, for example "Write the PR description for this branch."

Before writing, Claude answers five questions from the material you gave it: who reads the text, what they should be able to do afterwards, what the point is, what evidence the claims need, and what the text adds. Where the material does not answer one, Claude sorts the gap:

- If precedent or common practice settles it, Claude decides, writes the reason, and labels it as its own decision so you can overrule it.
- If it depends on your own rules, money, people, or policy, Claude leaves it to you. How depends on the length of the text.

| | Long text | Short text |
|---|---|---|
| Size | Five or more paragraphs, lists, or tables (code blocks do not count; a long list counts once per ten items), or two or more section headings below the title | Anything smaller |
| Usually | Design docs, specs, proposals, articles | Messages, emails, commits, short answers, summaries |
| Gaps that depend on you | Claude asks you before drafting, one or two questions at a time | Claude writes without asking and marks each gap as `[needs confirmation: what]`, written in the language of the text, with who can answer and what stays blocked |
| Outline | Shown to you before the draft | None |
| Separate review | Yes (see below) | No, except for procedures and instructions |

Claude counts the blocks instead of going by genre, so a four-paragraph report is short and a six-paragraph commit message is long. Procedures and instructions that someone carries out without asking, such as runbooks and tool descriptions, get the separate review at any length, because a misread there causes a wrong action. When you revise someone else's long text, the revision gets one review round.

If you cannot answer questions, or the author who knows the facts is away, say so: Claude then writes long text the way it writes short text, marks each gap, and says in the hand-off that it did not ask. You can also override the size: tell Claude to treat a text as short, to skip the questions or the separate review, or to run the review on a short text.

### Revise

Ask Claude to revise existing text with kouetsu, for example "Revise this report with kouetsu." Claude keeps the facts, certainty level, register, and the author's voice, and changes only the sentences that fail a check. It does not fill in an actor, number, or source that the original lacks. For long text, it asks you. For short text, it marks the gap as `[needs confirmation: what]`.

After revising, Claude lists the numbers, names, links, quotations, negations, and hedges in both versions and checks that each one survived. It also counts whether removing one pattern added another, and it revises in one pass instead of polishing again and again. When it hands the text over, it reports what it restored and which patterns it left in place.

For a document in a shared editor such as Google Docs, Notion, or Confluence, Claude returns its changes as suggestions or comments when the connector allows it, and overwrites the text only when you ask. Reading the document needs that service's connector; kouetsu does not add one.

### Diagnose

Ask Claude to diagnose text with kouetsu, for example "Diagnose this spec with kouetsu." Claude does not rewrite anything. It numbers the sentences (`[S1]`, `[S2]`, …), tags each problem, reports the problems by layer, and gives the share of defective sentences.

| Tag | Layer | Meaning |
|---|---|---|
| `[blindspot]` | Content | The reader would have to guess, or needs knowledge the text assumes |
| `[inconsistent]` | Content | Two places in the text say different things |
| `[misread]` | Content | The text gives the reader an answer, but not the one the writer meant |
| `[actor]` | Clarity | The sentence hides who does what |
| `[vague]` | Clarity | The reader cannot tell what a word or number refers to |
| `[empty]` | Clarity | Deleting the sentence would lose nothing |
| `[buried]` | Clarity | A failure, risk, or request sits where the reader will miss it |
| `[pattern:name]` | Surface | A stock pattern from the lists |

To find blindspots, Claude lists 5 to 10 questions the reader would bring to the text and answers each from the text alone. Before that, it restates the point of the text, and what the reader would do next, in its own words. A wrong restatement or answer means the text can be misread, but only someone who knows the intent can tell it is wrong. So Claude shows them to you and asks which ones are wrong, and tags those sentences `[misread]`.

A shortened example. The input:

> An improvement to the login flow was carried out. This is not just a bug fix, it's a paradigm shift. Some tests had issues, but overall it looks good.

The diagnosis:

> Content: the text has no point and no evidence. It does not say what changed or whether it is safe to merge.
> [S1] `[actor]` `[pattern:nominalization]` Who changed what in the login flow?
> [S2] `[empty]` `[pattern:negative parallelism]`
> [S3] `[buried]` `[vague]` Which tests failed, and does that block the merge?
> Defective sentences: 3 of 3.

### Separate review for long text

Writers miss their own contradictions, and they cannot see what the text leaves out because they already know it. So for long text, a second reader checks the finished text. That reader gets only the text and a one-line description of the intended reader. It reports `[inconsistent]` and `[blindspot]` items, its restatement of the point, and its answers to the reader's questions.

Claude compares the restatement and answers with what it meant to say, and tags the sentences behind any mismatch `[misread]`. That includes a sentence the reader says points the wrong way, even when the reader worked out the intended meaning. A judgment the reader drew from correct facts, such as "the response was slow", is not a misread; Claude treats it as a question the text may need to answer. Claude then fixes everything the review found. As in a revision, it keeps the facts and register and compares the two versions, and it adds content only from the material you gave it.

- In Claude Code, Claude runs the second reader as a subagent.
- Where Claude cannot start a subagent, which depends on the environment, it gives you a prompt to paste into a new conversation, and you bring the findings back. A new conversation cannot open the plugin's files, so the prompt contains the rules the reader needs, not file paths.

After the fixes, a new reader who has not seen the earlier version checks the revised text. Each round costs one more reading of the text and one more report. Rounds stop when nothing is left that rewriting can fix, or after three, and Claude reports what the last round still found. When a later round flags a place Claude already fixed, Claude writes that sentence again from the facts instead of patching it a second time. A gap already marked `[needs confirmation: what]` does not keep the rounds going, because only the person who can answer it can close it. Claude brings those gaps to you without waiting for the rounds to end. If no separate review ran, Claude says so when it hands the text over.

### Checking documents against each other

Ask Claude to check several documents together, for example "Check that the docs in this folder agree, with kouetsu," or name a document and its translations. A document can pass every check on its own and still contradict its neighbor, and the reader then cannot tell which one to follow.

1. Claude notes each document's status (approved, draft, superseded) and what it applies to (a phase, a release), as the documents state them. If the set states which document is the authority for which facts, such as the spec for behavior or the original for its translations, Claude follows that and asks you only about what the set leaves open. Until you answer, it does not choose a side.
2. It writes down, for each document, the terms, numbers, identifiers, statuses, decisions, owners, and links, each with its location. For each number it also writes what the number measures, per what, and under which condition. Commands such as `grep` and `diff` collect the mechanical items.
3. It compares the documents item by item and reports each disagreement with every location and value: the same thing with different values or names, the same name for different things, a feature deprecated in one document and recommended in another, broken links and anchors, and gaps. For translations it also reads negations and conditions sentence by sentence, because a reversed meaning keeps every number and identifier. Values that differ because the documents apply to different phases, or because the numbers measure different things, are not disagreements. When Claude cannot tell whether two values should agree, it reports both and asks. It lists the differences it set aside after the findings, so you can check those calls.

The report says where the documents disagree, not which one is right. It gives the counts for each kind of item, and it reports the documents read and the items compared as separate figures. If you ask for fixes, Claude changes the documents that disagree with the authority, one item in every document at once.

### Pattern counts

Models miscount when they count by eye. So Claude counts each pattern, bold label, and heading with a search tool, such as Grep in Claude Code or `grep` in the Claude app's code execution environment. It does not count code, quotations, or examples that only mention a pattern, and it skips the exceptions listed with each pattern, such as forms the genre requires. In long text, it looks at where hits cluster rather than at the total. A high count is a reason to look, not a verdict.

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
- [doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) (Anthropic): testing a document with a reader who has no context
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) and [asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (Dustin Yuchen Teng): rules for text the reader cannot ask about
- Genre checklists: [How to Write a Git Commit Message](https://cbea.ms/git-commit/) (Chris Beams), [Conventional Commits 1.0.0](https://www.conventionalcommits.org/), [Writing good CL descriptions](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) (Google Engineering Practices), [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/) (Google SRE book, chapter 15), [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) (Malte Ubl)
- Korean patterns: 국립국어원 「쉬운 공공언어 쓰기 길잡이」 (2014) and 「한눈에 알아보는 공공언어 바로 쓰기」 (2022), [「영한 번역에 나타난 번역투 문장」](https://www.korean.go.kr/nkview/nklife/2012_1/22_0105.pdf) (김순영, 《새국어생활》 2012), [Korean Localization Style Guide](https://download.microsoft.com/download/5/b/6/5b62389f-4e3b-4c77-bc18-94efba2fa7bb/kor-kor-StyleGuide.pdf) (Microsoft), [내용 작성 가이드](https://developers.kakao.com/docs/latest/ko/documentation-guideline/document-content-open) (Kakao Developers), [기술 문서 작성 원칙](https://tech.kakaoenterprise.com/110) (카카오엔터프라이즈), [im-not-ai](https://github.com/epoko77-ai/im-not-ai) (epoko77-ai), and books by 이수열, 이오덕, and 김정선 (through summaries)
- Japanese patterns: [「公用文作成の考え方」](https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93650001_02.pdf) (文化審議会, 2022), [「敬語の指針」](https://www.bunka.go.jp/seisaku/bunkashingikai/sokai/sokai_6/pdf/keigo_tousin.pdf) (文化審議会, 2007), [textlint-ja](https://github.com/textlint-ja) rules such as [ja-no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression) and [ja-no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase), [textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing), and 本多勝一『日本語の作文技術』 (through summaries)
