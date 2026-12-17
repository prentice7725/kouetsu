# Checking a set of documents

Use this when the user asks to check several documents against each other: a docs folder, a spec with its README and runbook, a document and its translations, or a series of reports. The reader of a set pays when two documents disagree: they cannot tell which one is true, and they may act on the wrong one. One document can pass every layer and still contradict its neighbor.

This check finds disagreements and gaps between documents. It does not tell you which side is true. To review the prose of each document, run the normal workflow on it separately.

## 1. Set the scope and the authority

- List the documents with their reader, purpose, and date or version.
- For each document, also record its document status (approved, draft, proposal, superseded, historical record) and its scope: what it applies to (a phase, a release, a platform, an audience). Take both from what the document or the set's index states, and note where it says so. Do not infer them from a file name, a folder, or a date. When a section or a table column states its own, such as a column headed "candidate, not approved", record it for that section or column.
- In most sets no document states a document status or a scope, because the set describes one thing at one time. Treat those documents as current and as applying to the same thing.
- When other documents in the set state a document status or a scope and one document leaves out what they state, its reader cannot tell which of them it belongs with. Tag that document `[blindspot]`, once. An index that only lists the other documents is not such a document.
- Find out which document is the authority for each kind of fact. An owner may name, for example, the spec for behavior, the changelog for versions, and the original for its translations. When the set states its own policy, in an index, a README, or a line such as "supersedes the prototype spec", use that policy and cite where it says so. Ask the owner only about what the set leaves open, which includes a fact that falls under two of the authorities it names. Authority is the owner's policy, so do not decide it. Until you have an answer, or when you cannot ask, report disagreements without choosing a side and mark the open authority question `[needs confirmation]`.
- Code, configuration, or a command you ran is evidence. When you check a value there, say what you checked and where. A document that agrees with the code is not thereby the authority for other facts.

## 2. Build an inventory per document

Do not compare from memory. With more than two or three documents, you will not hold every value in mind, and you will confuse which document said what. Write the inventory down, one document at a time, with a location (file and section or line) for every entry:

- names and terms: what each thing is called, and every defined term
- numbers with their units: limits, timeouts, sizes, prices, dates, versions
- identifiers: commands, flags, environment variables, API paths, file paths, settings
- statements of status: supported, deprecated, required, optional, planned. A document status or scope from section 1 belongs here too when two places state it, such as an index and the document itself.
- decisions, and who decided
- people, roles, and owners
- links and cross-references to other documents and to sections

A number can be compared only with a number that measures the same thing. In each number's entry, also write what the sentence around it states:

- what is measured, and of what: the rally time of a routed unit, not "8%"
- per what: per person, per campaign, per second, once on entry
- under which condition: the phase, the configuration, the test setup
- for a threshold, whether the boundary value is included: "0.85 or above" and "above 0.85" differ at 0.85

Leave a part blank when the document does not state it. Do not fill it in from another document. Every entry carries the document status and scope recorded in section 1 for its document, or for its section when the section states its own.

For the mechanical items, search with a tool that prints each match with its line number instead of reading, and read the hits in context. The patterns are extended regular expressions:

- identifiers: text in backticks, pattern `` `[^`]+` ``
- numbers: pattern `[0-9]+([.,][0-9]+)*`, then read around each hit: the sign before it ("+1"), the unit after it, and a "per" word, which can come before the number (Korean "초당 4"). The pattern misses numbers written as words ("three retries", "중대 하나", "병사 한 명", 「二回」). Search the common forms as literal alternatives, and read each document for the rest: in English, with word boundaries so that "network" and "often" do not match, `\b(two|three|four|five|six|seven|eight|nine|ten)\b`, in Korean `하나|(한|두|세|네|다섯|여섯|일곱|여덟|아홉|열) (명|개|번|가지|곳|차례|대|줄)`, in Japanese `(一|二|三|四|五|六|七|八|九|十)(つ|回|件|個|人|度|台|本)`. Japanese text may also use full-width digits, which this pattern misses. Search them as literal alternatives, `０|１|２|３|４|５|６|７|８|９`, because a range such as `[０-９]` can match every line depending on the locale.
- links: the link targets in parentheses after a closing bracket. Check that each relative target exists after removing the `#anchor` part, and that each anchor matches a heading in the target: list the headings of the target, the lines that start with `#`. On GitHub, an anchor is the heading text in lowercase, with spaces turned into hyphens and punctuation removed; Korean and Japanese characters stay as they are (`## 재시도 규칙` → `#재시도-규칙`). Other renderers use other rules, so say which rule you assumed.
- references written as plain text: a file name or a document title in a sentence or a table cell, with no link. The link pattern does not find these. Search each file name and title of the set as a literal string, and check that the target exists. For Markdown files, pattern `[A-Za-z0-9_.-]+\.md` finds the file names.

For a large set, hand each subagent a few documents and the list above, and have it return the inventory with locations. A subagent's inventory is a draft: check a sample of its entries against the documents before you compare.

## 3. Compare by item, not by document

Group the inventory entries that refer to the same thing, then check each group.

Before you tag a difference in a group, check that its entries describe the same thing in the same scope.

- **Different scope or document status**: documents that apply to different things can state different values without disagreeing, such as the behavior of the current release and the design of the next one, or a prototype and its port. So can a superseded document, a historical record, or a proposal that is not approved, against the documents in force. Do not tag the difference. Scope and document status separate values, statuses, and decisions only. Names and terms are still compared across them: a thing renamed between a prototype and its port is "same thing, different name".
- **Different quantity**: two numbers under one label can measure different things, such as a penalty applied once on entry and a penalty per second, an average per person and an average per campaign, or a radius for one unit type and a radius for another. Do not tag the difference. Tag `[inconsistent]` under "same name, different thing" only when the documents use the one label as if it were one value.
- **Same quantity, different form**: convert before you compare, and show the conversion. A speed 8% higher shortens the time by about 7.4%, so "8% faster" and "8% less time" disagree. Tag `[inconsistent]` when the converted values differ by more than the rounding the documents use. When the conversion rests on a relation the documents do not state (here, that time is inversely proportional to speed), say so in the report.
- **Boundary**: two documents that give the same threshold but differ on whether the boundary value is included disagree at that value. Tag `[inconsistent]`.
- **Cannot tell**: one entry states a scope, a document status, or a part of its number (what is measured, per what, the condition, the boundary), and the other leaves that part blank, so you cannot tell whether the two values are meant to agree. Or two names may or may not refer to the same thing, such as a rank in one document and a post in another. Do not tag `[inconsistent]`. Mark `[needs confirmation]`, and report both values with the question that would settle it. One question is enough when one answer settles every affected value, such as the scope of a document that states none. Do not raise the question against a superseded document, a historical record, or an unapproved proposal: a difference from one of those is not tagged either way. When both entries leave the same part blank, nothing tells them apart: compare them as the same thing.

- **Same thing, different value**: a timeout of 30 seconds in one document and 60 in another, or a flag spelled two ways. Tag `[inconsistent]` and name every location with its value.
- **Same thing, different name**: "replica" in the spec, "secondary" in the runbook. The reader cannot tell whether they are the same thing. Tag `[inconsistent]`.
- **Same name, different thing**: "user" meaning an account in one document and a person in another. Tag `[inconsistent]`.
- **Status drift**: one document marks a feature deprecated while another tells the reader to use it. Tag `[inconsistent]`.
- **Broken reference**: a link or a plain-text reference to a file, section, or ID that does not exist, or whose target is about a different thing from what the reference says. Tag `[inconsistent]` and name the reference and the target.
- **Gap**: something one document relies on that the document responsible for it does not cover, such as a runbook step that uses a setting the configuration guide never lists. Tag `[blindspot]` and name both documents. A reference whose target exists and is the right place, but lacks what the referring document relies on, is a gap, not a broken reference.
- **Inside one document**: when building the inventory shows that a document disagrees with itself, report it the same way, with both locations.

For translations, compare each translation with its original, item by item:

- numbers, dates, versions, and units
- names, identifiers, code, file paths, and links
- quotations
- negations
- hedges and conditions

A section, step, sentence, or warning that exists in one language and not in another is a gap: tag `[blindspot]`. A note that only a translation needs, such as "menu names follow the English screen", is a deliberate addition: report it only when the original would need it too.

- Comparing the identifiers and numbers of two files as sorted lists without duplicates finds value changes mechanically. Expect deliberate differences, such as language links and localized examples, and read each one before you report it.
- This comparison cannot see a reversed meaning: a translation that turns "is not retried" into "is retried" keeps every identifier and number. Compare negations, hedges, and conditions section by section, reading each sentence against its original. Counting negation words per section points to where to read: in Korean `않|아니|아닙|아닌|아닐|없|못`, in Japanese `ない|ません|ず`. These words also occur inside other words (「まず」), so a count is a pointer, not a finding.
- A name translated on purpose, such as a team or product name in its local form, is not an inconsistency when the organization uses that form. When you cannot tell, mark it `[needs confirmation]` and do not count it as inconsistent.
- A link that sends readers to another language's version when a version in their language exists costs them a switch of language. Report it after the items above, as a question for the owner.

Do not report deliberate repetition, such as the same command in a README and a guide, unless the copies differ. When copies already differ, say that keeping the content in one place and linking to it would prevent the next drift, but leave that choice to the owner.

## 4. Report

- Group the report by item, not by document. For each item, give every location with its value, which side the authority supports if you know it, and what is needed to settle it.
- Put the items that would make a reader act wrongly first: a wrong command, value, or status in a procedure. Naming differences come after.
- Give the count of inconsistent items over the items compared, for each of the seven kinds in the inventory list of section 2. An item is one thing the documents state, however many documents state it: a group of entries counts once, and a value stated for two scopes counts as two items. An entry whose scope is blank does not add an item: count it with the item in force that it may belong to. An item is compared when two or more documents state it for the same scope, or when one of them leaves the scope blank. An item that only one document states is not compared. A link or reference is compared when you checked its target. Take every count from the written inventory, not from an estimate.
- Count `[blindspot]` findings and open `[needs confirmation]` questions separately. An item marked `[needs confirmation]` is compared and not inconsistent.
- Reading a document is not comparing its items. Report the number of documents read and the number of items compared as separate figures. Name the documents you did not read. For each kind of item, say whether you compared all of it, part of it (which part), or none.
- After the findings, list in one line each the differences you left untagged as different scope, different document status, or different quantity. The reader can then check those calls, and a near miss between two different quantities stays visible.
- Each finding names its locations, so the reader can check it directly. The report is a list of findings, not long text: do not show the user an outline first, and do not give the report to a separate reviewer, even though the main workflow (the skill's main file, "Writing new text", steps 3 and 7) asks for both on long text.

## 5. Fix only when asked

- Change the documents that disagree with the authority, not the authority. When the authority is unknown, ask before you change either side. When you cannot ask, change neither side, and report both values and the open authority question.
- A value that may be a deliberate override is not settled by the authority: a runbook that sets a production value different from the spec's default may be right for production. Ask before you change it. When you cannot ask, leave it, and report both values and the question.
- Fix one item in every document at once, so the set does not pass through a new inconsistent state.
- Keep each document's register and voice. Change only the sentences that carry the item. Then rebuild the inventory for the items you changed, and check that every location now agrees. That check replaces the separate reviewer that the main workflow (the skill's main file, "Writing new text", step 7) asks for.
- A gap the documents cannot fill stays a gap. Do not invent the missing content. Report it in the hand-off with who can fill it, not as a mark inside a document that people will use as written.
