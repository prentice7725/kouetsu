---
name: kouetsu
description: Use this skill whenever you draft, rewrite, or review prose that other people will read, even if the user does not name it - PR descriptions, commit messages, READMEs, design docs, specs, RFCs, incident postmortems, runbooks, error messages, tool descriptions, reports, proposals, emails, team updates, and articles. Not for code, fiction, or one-line answers. Checks content ownership, sentence clarity, and skip-triggering stock patterns, in that order, so the reader does not pay for effort the writer saved. Includes Korean, Japanese, and English patterns.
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

This skill is a check, not a style. Write or revise the text the way its kind is written: a company notice has a title line, a greeting, a courteous close, and the reminders its readers expect, such as what to save beforehand. Then check the three layers. What the readers of that kind of text expect does not cost them, so the checks leave it in place. Convention does not cover facts: a promise to follow up says what the author will do, so add one only when the source makes it.

## Layer 1: Content

Before writing, answer five questions in one line each.

- **Reader**: who reads this, and how much of this conversation or task do they know?
- **Promise**: what should the reader know or be able to do afterwards?
- **Point**: what does the text say in one sentence? Could someone disagree with it?
- **Evidence**: which claims need a source, data, or a run result? Do you have it?
- **Addition**: what does this add beyond what the reader knows or could search for?

- A decision is a choice you own. A fact must be true. Never decide a fact: do not fill a gap with a plausible example, anecdote, number, or source.
- Do not invent the missing part. When the reader cannot act without it (a maintenance notice with no start time), mark it in the text as `[needs confirmation: what]`, written in the language of the text (`[확인 필요: …]` in Korean, `[要確認: …]` in Japanese). A mark makes the text unusable until someone answers it, so keep marks to those gaps. Everything else you would ask goes in your reply, outside the text. Do not add a sentence to the text in order to mark it.
- List the marks in one line at the end of your reply. Text that will be used as written (a runbook, a commit message, a tool description) must not carry the list or your editor's notes: the reader would take them as part of it.
- For every question or mark, say who can answer and what stays blocked until they do. Give a date only when the source has a schedule to derive it from.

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
- Delete sentences that carry no information: restating the question, announcing that something is important, a closing summary that repeats the body. A greeting, an apology, or a closing line that the kind of text conventionally carries is not such a sentence.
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
| Heavy formatting: bold in every paragraph, abstract bold-label bullets (`**Speed**: ...`), an argument chopped into bullets | Format what the reader will scan or compare, such as times, impact, and next steps; fold abstract labels into the sentence and keep `label: text` only for real names, keys, or specs |
| Chat residue: opening with praise, closing with an offer to help | Delete |
| Elegant variation: one thing called a different name in each sentence | One thing, one name |
| Uniform rhythm: paragraphs of equal length, an aphorism closing each one | Write as much as the content needs |

### Per-language patterns

Read only the file for the language of the text.

- Korean: `references/ko.md`
- Japanese: `references/ja.md`
- English: `references/en.md`

## Revising someone's text

- Keep what the original says: facts, numbers, negations, certainty, and commitments. Turning "will discuss next week" into "agreed" or "unverified hypothesis" into "strongly suspected" is a factual error.
- How the original says it is yours to change when the reader gains. Split the text under headings, turn items into a list, reorder, cut a sentence that carries nothing, or add a few words that say what a term means for a reader who may not know it.
- Do not supply information the original lacks: an actor, a number, a source, a cause, a forecast, an evaluation, or a promise the author did not make. Saying what a term means is not new information. Ask the author in your reply. Mark a gap inside the text only when the reader cannot act without it.
- If layer 1 is empty (no point, no evidence), say so before polishing sentences.
- Before you hand the text back, compare it with the original. Numbers, names, identifiers, quotations, negations, hedges, and conditions must each survive, unless you changed one on purpose and can say why. Rewriting loses them most often where it restructures, or removes triplets, modifiers, or hedges.
- Revise in one pass. A second pass over the whole text trades one pattern for another and drifts from the original's meaning.

## Reporting on a text

When the user asks you to review a text without rewriting it, the report has a reader too: the author, who wants to know what to fix.

- The layers are the order in which you check, not the outline of the report. Lead with the few problems that cost the reader most, the costliest first. For each, say where it is, what the reader cannot tell or will get wrong, and what would fix it.
- One finding per cause. A buried failure, a vague word, and a stock phrase in one sentence are one finding. Do not go through the text sentence by sentence, and do not list surface patterns one by one: mention a pattern only when it repeats or hides something.
- Ask what the reader would ask that the text does not answer. Those gaps usually matter more than any single sentence.
- When the text itself settles a question (one table disagrees with the three around it, a total does not match its parts), say which place is wrong and what the fix is. Keep questions for the author to what the text cannot settle.
- Stop where the next finding would not change what the author does. Three errors followed by five suggestions are harder to act on than the three errors alone.
- When the text has no problem worth fixing, say so. Do not make up findings to fill a report.
- Do not describe this skill, its layers, or your procedure. Do not judge whether the text "looks AI-written": this skill measures reader cost, not origin.

## Limits

- These checks are a floor. Passing them does not make text good.
- Do not use this to pass layer 3 alone. Slop with the patterns removed is slop that is harder to spot.
- The person who sends the text owns it. This skill exposes the points where they must judge. It does not judge for them.
