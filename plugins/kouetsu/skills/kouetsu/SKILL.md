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

Sort each gap first: is it yours to decide, or the reader's to answer?

- **Decide it** when the answer follows from precedent (the source or earlier work already settled the same kind of question) or from common practice that a competent person in the field would not dispute. Write the decision and the reason, and label it as your decision so the reader can overrule it. In long text, collect the decisions in one place: in the text when you write it, in the hand-off when you revise someone else's text.
- **Ask** when the answer depends on the reader's own business rules, money, people, or policy, or when two reasonable people would choose differently.
- Test: would you be surprised if the owner chose the opposite? If yes, decide. If no, ask.
- A decision is a choice you own. A fact must be true. Never decide a fact: do not fill a gap with a plausible example, anecdote, number, or source.

### Long and short text

The size of the text decides three things: whether you ask before writing, whether you show an outline first (new text only), and whether a separate reader tests the text (step 7).

- **Long text** has five or more blocks of prose (a paragraph, a list, or a table is one block; fenced code does not count), or two or more section headings below the title. Design docs, specs, proposals, and articles are usually long.
- **Short text** is everything else. Messages, email, commit messages, short answers, and summaries are usually short.
- Count the original when you revise, and the text you plan when you write. The title is the first heading and is not a block. A block quote is a block. A sentence that introduces a list or table belongs to that block. A paragraph that holds only a mark does not count. A list or table counts as one block for every ten items or rows, so a 30-step list is three blocks.
- Count the blocks; do not decide by genre. A report of four paragraphs is short, and a commit message of six paragraphs is long. When the user says to treat a text as long or short, or to skip or add a step, do what the user says.
- A procedure or instruction that a person or a model carries out without asking (a runbook, setup steps, a tool description, instructions for an agent) gets the separate reader of step 7 at any length, because a misread there causes a wrong action. In every other way it follows its size.

How to ask depends on the size of the text.

- **Long text**: ask the user before writing. One or two questions at a time, starting with the one that shapes the text most.
- **Short text**: write without asking. Do not invent the missing part. Mark it as `[needs confirmation: what]`, written in the language of the text (`[확인 필요: …]` in Korean, `[要確認: …]` in Japanese), and list the marks in one line at the end of your reply, outside the text. Text that will be used as written (a runbook, a commit message, a tool description) must not carry the list or your editor's notes: the reader would take them as part of it. Put your decisions in the hand-off too.
- **When no one can answer**, because the user said so, the task runs without them, or the person who knows the facts (the author, the owner) is away, handle long text like short text: write it, mark each gap, and give the marks in the hand-off. Say there that the questions were not asked.
- For every question or mark, say who can answer and what stays blocked until they do. Give a date only when the source has a schedule to derive it from.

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

**Writing new text**

1. Answer the five layer-1 questions. Handle gaps as described in "When an answer is missing".
2. Write the point in one sentence. If you cannot, it is not time to write yet.
3. For long text, show an outline first and get confirmation. Check that each section serves the promise.
4. Write the draft.
5. Check layer 2 sentence by sentence. Fix only the sentences that fail.
6. For layer 3, check the all-languages table and the reference file for the language. Count the hits of each searchable pattern, and bold labels and headers. Models miscount by eye, so count with a search tool, one pattern at a time. Count matches, not matching lines: one line can hold two hits, and a tool that reports matching lines undercounts. Where the tool only lists matches, print one match per line and count the lines. Search table cells too. Check traits that regex cannot count reliably (such as uniform rhythm, pause commas, or register drift) by reading the draft directly, and verify them again during the final reread in step 8.
   - Count only the prose. Leave out fenced code, inline code, block quotes, quoted material, and text that names a pattern instead of using it (an example in a style note, an error message quoted in a bug report). Where you can run commands, strip these from a copy of the text before counting: drop the lines between code fences and the lines that start with `>`, then delete the inline code spans. Delete your own `[needs confirmation: …]` marks too, whether written with an ASCII or a full-width colon: they would otherwise inflate the count of a word such as "확인" or 「確認」.
   - Write patterns as literal alternatives (`適切な|適宜`, `되어지|보여지`). Character ranges such as `[가-힣]` or `[一-龥]` fail or miscount depending on the locale. Run searches in a UTF-8 locale: in a non-UTF-8 locale a length such as `{80,}` counts bytes, and a Korean or Japanese character is three bytes.
   - A pattern's exceptions are listed with it in the reference file. Hits that fall under an exception do not count. A form the genre or the reader's organization requires (a mandated report format, a commit convention the repository uses) is not a pattern.
   - Fix a pattern that appears more than twice, starting from the cause. In long text, judge by where hits cluster rather than by the total: fix a paragraph or section where they bunch up, and leave a single scattered hit alone unless it hides a layer 1 or 2 defect.
7. Check consistency and test with a reader. Compare every decision, defined term, number, and list of people against the body. Each must say the same thing wherever it appears. For long text, and for a procedure or instruction of any length, do not rely on your own reread: writers miss their own contradictions, and they cannot see what the text leaves out because they already know it. Hand a separate reviewer the finished text and your one-line answer to the layer-1 Reader question, and nothing else about what you meant. Telling it how to review is fine: the genre, and that gaps already marked `[needs confirmation]` are known. The reviewer is a subagent. When your tools cannot start a subagent (opening a new session in the user's account does not count), give the user a ready-to-paste prompt that contains the reviewer instructions, the reader line, and the text, and ask them to run it in a new conversation and bring back the findings. The reviewer in a new conversation cannot open this skill's files, so paste the text of what it needs instead of file paths: the "Diagnosis only" section, the section of `references/genres.md` for the genre, layers 2 and 3, and the reference file for the language. Ask it to run "Diagnosis only" and report every `[inconsistent]` pair and every `[blindspot]`, together with its restatements and its answers to the reader's questions.
   - Compare the restatements and answers with your layer-1 answers: the restated point with your Point, the next action with your Promise, and each answer with what you meant. Where they differ, tag the sentences the answer rests on `[misread]`. The reviewer is not wrong; the text allowed that reading. Tag it too when the reviewer reached your meaning but reports that a sentence on its own points the other way. An evaluation the reviewer drew from correct facts ("the response was slow") is not a misread; treat it as a question the text may need to answer. Rewrite misread sentences rather than adding an explanation somewhere else.
   - Fix what it reports. Fixing between rounds is revising your own text: keep facts, certainty, and register, and compare the two versions as in "Revising existing text", in one pass per round. Restoring something the comparison caught is part of that pass. Unlike a revision of someone else's text, you may add a section, row, or sentence when a finding shows that content is missing, but only with facts from the source; a gap the source cannot fill gets a `[needs confirmation]` mark.
   - Then give the revised text to a new reviewer, not the same one: the first has already read the earlier version and knows what you meant. Stop when a round finds nothing a rewrite can fix, or after three rounds, and list what remains in the hand-off. A gap already marked `[needs confirmation]` does not count: rewriting cannot close it, only the person who can answer it, so take the marked gaps to that person as soon as you have them instead of waiting for the rounds to end. A gap a reviewer raised that you left unmarked is fixable: mark it. Marks you add while fixing a round's findings do not by themselves call for another round.
   - Keep a list of the sentences each round flagged. When a later round flags a place you already fixed, do not patch the sentence again. Two readers who had not seen each other's reports stopped at the same place, so the cause is how the sentence is built, not one of its words. Set the sentence aside and write it again from what it must tell the reader: the facts in the source and the layer-1 answer it serves. Rewriting usually means splitting the sentence, putting the condition before the action, or naming what a pointer stood for. Compare the new sentence with the source as in "Revising existing text". If the next round flags the place a third time, stop rewriting it: the gap is probably in the content, not in the sentence. Report it in the hand-off with the reading each reviewer gave.
   - If no separate reviewer ran, say in the hand-off that only the writer checked consistency and gaps.
8. Reread from the top: does a reader who stops after two sentences know the point?

**Revising existing text**

- Do not change facts, certainty level, register or politeness level (e.g., `です・ます` vs `だ・である`, `~합니다` vs `~해요` vs `~이다`), or the author's voice. Turning "will discuss next week" into "agreed" or "unverified hypothesis" into "strongly suspected" is a factual error. Do not touch sentences that have no problem.
- Do not supply information the original lacks (actor, number, source). For long text, ask the author. For short text, or when the author cannot answer, mark `[needs confirmation]`.
- A definition of a term the original uses is not such information, but add one only when the task names a reader the original was not written for (a statistics release rewritten for a staff newsletter). Use the definition the field gives, without judgment or interpretation, and list every definition you added in the hand-off so the author can take it out. For the same reader, add none and report the undefined term in the hand-off.
- When the text needs a separate reviewer (see "Long and short text"), give your revision to one reviewer as in step 7, once. Fix only the sentences behind the misreads, inconsistencies, and gaps it reports; this does not count as a second pass over the whole text. Run more rounds only if the user asks. When a later round flags a place you already fixed, write that sentence again as in step 7, with the facts, certainty, and register of the original.
- If layer 1 is empty (no point, no evidence), say so before polishing sentences.
- Compare the two versions before handing off. Rewriting loses facts most often where it removes triplets, modifiers, bold, or hedges. List these items in the original and in the revision, with a search tool as in step 6, and check that each one survived:
  - numbers, dates, versions, and units
  - names, identifiers, code, file paths, and links
  - quotations
  - negations (not, 아니다, 않다, 없다, ない, ません, ず)
  - hedges and conditions (may, if, unless, 것으로 보인다, かもしれない, 場合)

  An item that disappeared, appeared, or changed is an error unless you changed it on purpose and can say why. Restore it. If you cannot tell whether a change alters the meaning, keep the original wording and report it in the hand-off.
- Also count the step-6 patterns in both versions. A pattern that grew is one you introduced while removing another: removing dashes tends to add participle clauses, removing triplets tends to add pairs. Fix only the sentences you made worse.
- When the document lives in a shared editor (Google Docs, Notion, Confluence) and the tool can add suggestions or comments, return changes that way instead of overwriting the text, unless the user asks you to overwrite it. Other people may be editing the same document, and the author keeps the decision.
- Revise in one pass. After the comparison, fix only what it found. Do not run another rewriting pass over the whole text to remove leftover patterns: a second pass trades one pattern for another and drifts from the original's meaning. Report leftover patterns instead.

**Checking a set of documents**

- Follow `references/sets.md`. It builds an inventory of each document and compares the documents item by item, so the result says where they disagree, not which one is right.

**Diagnosis only**

- Number the sentences before tagging: `[S1]`, `[S2]`, and so on. Write the numbered text out before tagging. Refer to sentences by number, and take the total from the last number, not from an estimate.
- Report by layer, layer 1 first. For a genre covered by `references/genres.md`, check its items and tag a missing one `[blindspot]`.
- Tag sentences: `[actor]` `[vague]` `[empty]` `[buried]` `[pattern:name]`, and `[misread]` when the writer or author confirms that a restatement or answer is wrong. Use `[buried]` when a failure, risk, or request sits where the reader will miss it.
- Tag mismatches between sections as `[inconsistent]` and name both places. Check five things: decisions against the body, defined terms against their uses, numbers against each other, lists of people against each other, and cross-references (section numbers, IDs) against their targets. For numbers, the same quantity under the same condition must have the same value wherever it appears. A value that differs because the condition differs is not a mismatch. When one place states a condition and another does not, so the reader cannot tell whether the two values should agree, tag `[blindspot]`.
- Test the text as its reader. Take the reader the writer named, or infer one from the text.
  - First restate, in your own words and without quoting: the point of the whole text in one sentence, the point of each section in one sentence for long text, and what the reader would do next after reading. Write what the text says, not what it should say.
  - Then list 5 to 10 questions that reader would bring to the text, and answer each from the text alone, citing the sentence numbers the answer rests on. Write the answer you actually reached, even when you are unsure; do not bend it toward what the writer probably meant.
  - Restatements and answers are how the writer finds `[misread]`: places where the text gives an answer, but the wrong one. Only someone who knows the intent can see that. When you are not the writer, report them as they are; when the author is present, show them and ask which ones are wrong.
  - Tag `[blindspot]` wherever the answer is missing, or the reader would have to guess, or the text assumes knowledge the reader does not have. Say which question exposed it.
- Report defective sentences over total sentences, using the numbering.
- Do not judge whether the text "looks AI-written". This skill measures reader cost, not origin.

## Limits

- These checks are a floor. Passing them does not make text good.
- Do not use this to pass layer 3 alone. Slop with the patterns removed is slop that is harder to spot.
- The person who sends the text owns it. This skill exposes the points where they must judge. It does not judge for them.
