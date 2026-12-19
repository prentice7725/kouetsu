---
name: kouetsu
description: Use this skill whenever you draft, rewrite, or review prose that other people will read, even if the user does not name it - PR descriptions, commit messages, READMEs, design docs, specs, RFCs, incident postmortems, runbooks, error messages, tool descriptions, reports, proposals, emails, team updates, and articles. Also checks a set of documents against each other, such as a docs folder or a document and its translations. Not for code, fiction, or one-line answers. Checks content ownership, sentence clarity, and skip-triggering stock patterns, in that order, so the reader does not pay for effort the writer saved. Includes Korean, Japanese, and English patterns.
---

# kouetsu

Kouetsu (校閲, 교열) is the editor's check of a text before it reaches readers: facts, consistency, and whether the reader can follow it.

Slop is not "text written by AI". Slop is **text where the writer saved effort and the reader pays for it**.
If the reader has to work out what is true, what matters, or what a sentence means, the text is slop.

Readers who meet slop often enough stop reading anything that looks like it. Correct content then goes unread.
So check three layers in order. Fixing a lower layer is pointless while the one above it is empty.

1. **Content**: is there something to say, and can the writer stand behind it?
2. **Clarity**: can each sentence be read without decoding?
3. **Surface**: are there stock patterns that make the reader skip before reading?

## Scope

- Applies to text people read: docs, reports, messages, email, articles, summaries, answers, and text around code such as commit messages, PR descriptions, and READMEs. Also applies to text a person or a model acts on without being able to ask: runbooks, error messages, tool descriptions, and instructions for agents.
- Also applies to a set of documents checked against each other: a docs folder, a spec with its README and runbook, or a document and its translations. Read `references/sets.md`.
- Does not review code itself (structure, quality, commented-out code).
- Does not apply to fiction or poetry.
- Apply in the language of the text. For layer 3, read the reference file for that language.

## Layer 1: Content

Before writing, answer five questions in one line each.

- **Reader**: who reads this, and how much of this conversation or task do they know?
- **Promise**: what should the reader know or be able to do afterwards?
- **Point**: what does the text say in one sentence? Could someone disagree with it?
- **Evidence**: which claims need a source, data, or a run result? Do you have it?
- **Addition**: what does this add beyond what the reader knows or could search for?

For commit messages, pull request descriptions, incident postmortems, design docs or RFCs, and procedures and instructions (runbooks, setup steps, error messages, tool descriptions, instructions for agents), also read `references/genres.md`. It lists what the reader of each genre comes for.

### When an answer is missing

- A decision is a choice you own. A fact must be true. Never decide a fact: do not fill a gap with a plausible example, anecdote, number, or source.
- Do not invent the missing part. Mark it as `[needs confirmation: what]`, written in the language of the text (`[확인 필요: …]` in Korean, `[要確認: …]` in Japanese), and list the marks in one line at the end of your reply, outside the text. Text that will be used as written (a runbook, a commit message, a tool description) must not carry the list or your editor's notes: the reader would take them as part of it.
- For every question or mark, say who can answer and what stays blocked until they do. Give a date only when the source has a schedule to derive it from.
- Whether to decide a gap yourself or ask the reader, and whether to ask before writing, is in `references/write`.

### Long and short text

The size of the text decides three things: whether you ask before writing, whether you show an outline first (new text only), and whether a separate reader tests the text (step 7 of `references/write`).

- **Long text** has five or more blocks of prose (a paragraph, a list, or a table is one block; fenced code does not count), or two or more section headings below the title. Design docs, specs, proposals, and articles are usually long.
- **Short text** is everything else. Messages, email, commit messages, short answers, and summaries are usually short.
- Count the original when you revise, and the text you plan when you write. The title is the first heading and is not a block. A block quote is a block. A sentence that introduces a list or table belongs to that block. A paragraph that holds only a mark does not count. A list or table counts as one block for every ten items or rows, so a 30-step list is three blocks.
- Count the blocks; do not decide by genre. A report of four paragraphs is short, and a commit message of six paragraphs is long. When the user says to treat a text as long or short, or to skip or add a step, do what the user says.
- A procedure or instruction that a person or a model carries out without asking (a runbook, setup steps, a tool description, instructions for an agent) gets the separate reader of step 7 at any length, because a misread there causes a wrong action. In every other way it follows its size.

### Rules

- Separate what was verified from what was not. Do not mix what you ran, what you only read, and what you inferred.
- If there is nothing to add, write less or do not write. Do not cover a gap with volume.
- Length is review cost for the reader, so cut what the reader will not use. Never cut what the reader needs in order to act: identifiers, numbers, definitions, and decisions that the next person would otherwise have to invent. A specification that is short because it leaves these out costs the reader more.
- Every paragraph must serve the promise. Cut paragraphs that do not, even when they are true.
- Terms, actors, and numbers must agree across sections. Every term the text uses is defined, every defined term is used, the same people appear wherever the text lists users, permissions, or recipients, and the same quantity under the same condition has the same value wherever it appears.

## Layer 2: Clarity

Ask three questions of every sentence.

### Is it obvious who does what?

- Do not turn actions into nouns. "Validation was performed" → "The test suite validated the input"
- Avoid passives with no actor. "The cache was changed to be invalidated" → "`save()` invalidates the cache right after writing"
- Do not use abstract nouns as subjects, or give tools and concepts intent or emotion ("the guideline demands discipline"). The subject is the real actor: a person, team, function, or system performing an observable action.
- Leave the sentence alone when the actor truly does not matter or the order is deliberate emphasis. In languages that naturally drop repeated subjects (such as Korean and Japanese), omit an actor that is already unambiguous from the previous sentence; name it again only when the actor changes or responsibility would otherwise blur.
- In a blameless postmortem, name actors by role or system ("the on-call engineer", "the deploy pipeline"), not by person.
- Name only actors the source states. If the source does not say who acts, do not infer one, even when the guess is plausible. Ask, or mark it `[needs confirmation]`.

### Does the reader know what every term refers to?

- Replace pointers ("this", "that part", "the approach above") with names.
- Unpack noun stacks with verbs. "token refresh failure handling logic improvement" → "when token refresh fails, the app now sends the user to the login screen"
- Do not give plain things grand names. A config file is not a "configuration orchestration layer".
- Labels coined during the work ("approach B", "the new pipeline") are unknown to the reader. Spell them out or use the real name.
- Replace evaluative words with numbers and conditions. "much faster" → "p95 latency 420ms → 180ms". If there is no number, say so.
- Do not drop articles, particles, or connectives to save space. Telegraphic text is ambiguous.

### Would the reader lose anything if this were deleted?

- Put the conclusion, result, or request in the first sentence. Background and process come after.
- Delete sentences that carry no information: restating the question, announcing that something is important, a closing summary that repeats the body.
- State what the reader must do (confirm, decide, run) in its own sentence, with who does what.
- Do not bury failures or unfinished work among successes.

## Layer 3: Surface

The patterns below signal "not worth reading". Most are symptoms of layer 1 or 2 defects, so **fix the cause first, then delete what remains**. This is not a banned-word list. People write these too, and one or two instances are fine. Fix them when they repeat. A short sentence that introduces a list or table is not signposting. Leave it.

### All languages

| Pattern | Fix |
|---|---|
| Inflated significance: a small change presented as a breakthrough or turning point | Say what actually changes. If nothing does, delete |
| Negative parallelism: denying a claim nobody made, then stating the point | State the point |
| Reflexive triplets: adjectives or items always in threes | Use the real count, and only items you can support |
| Empty tails: clauses tacked on to say something "shows the importance of" something | Replace with a concrete result, or delete |
| Unsourced authority: "experts say", "it is widely known" | Name the source, or own the claim |
| Stacked hedges: several qualifiers in one sentence | Hedge once, where the uncertainty is, with the reason |
| Leaked reasoning: weighing options at length without deciding | Give the decision and the reason. Mention rejected options only if the reader would ask |
| Heavy formatting: bold in every paragraph, headers on short text, abstract bold-label bullets (`**Speed**: ...`), an argument chopped into bullets | Format only what the reader will scan or compare; fold abstract labels into the sentence and keep `label: text` only for real names, keys, or specs |
| Chat residue: opening with praise, closing with an offer to help | Delete |
| Elegant variation: one thing called a different name in each sentence | One thing, one name |
| Uniform rhythm: paragraphs of equal length, an aphorism closing each one | Write as much as the content needs |

### Per-language patterns

Read only the file for the language of the text.

- Korean: `references/ko.md`
- Japanese: `references/ja.md`
- English: `references/en.md`

## Handing off

When passing the result to a person or another agent, add:

- what you verified directly and what you could not
- the points where the reader must decide, and what they need to decide
- the boundary between material the user gave you and what you added (especially if the user will publish under their own name)
- the list of remaining `[needs confirmation]` marks
- when the text needed a separate reviewer (see "Long and short text"), whether one checked consistency and gaps, how many rounds ran, what the last round still found, and which places more than one round flagged
- for revisions, what the before/after comparison found: items you restored, changes you made on purpose, and patterns you left in place

Text you hand off stays in docs, chat, and repos and becomes source material for the next text. Wrong or empty sentences get copied from there.

## Workflow

The layers say what to check. The steps for each job are in its own file: read that file before you start. Where a file name in this skill has no extension, the file is still Markdown, like every file in `references/`.

- **Writing new text**: `references/write`
- **Revising existing text**: `references/revise`. Two rules come first:
  - Do not change facts, certainty level, register or politeness level (e.g., `です・ます` vs `だ・である`, `~합니다` vs `~해요` vs `~이다`), or the author's voice. Turning "will discuss next week" into "agreed" or "unverified hypothesis" into "strongly suspected" is a factual error. Do not touch sentences that have no problem.
  - Do not supply information the original lacks (actor, number, source). For long text, ask the author. For short text, or when the author cannot answer, mark `[needs confirmation]`.
- **Diagnosis only**, when you review a text without rewriting it: `references/diagnose`
- **Checking a set of documents**: `references/sets.md`. It builds an inventory of each document and compares the documents item by item, so the result says where they disagree, not which one is right.

Two more files serve these jobs:

- `references/review`: the separate reviewer that writing (step 7) and revising call for. Diagnosis only does not call for one.
- `references/counting`: how to count layer-3 patterns with a search tool.

## Limits

- These checks are a floor. Passing them does not make text good.
- Do not use this to pass layer 3 alone. Slop with the patterns removed is slop that is harder to spot.
- The person who sends the text owns it. This skill exposes the points where they must judge. It does not judge for them.
