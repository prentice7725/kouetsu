# Checking a set of documents

Use this when the user asks to check several documents against each other: a docs folder, a spec with its README and runbook, a document and its translations, or a series of reports. The reader of a set pays when two documents disagree: they cannot tell which one is true, and they may act on the wrong one. One document can pass every layer and still contradict its neighbor.

This check finds disagreements and gaps between documents. It does not tell you which side is true. To review the prose of each document, run the normal workflow on it separately.

## 1. Set the scope and the authority

- List the documents with their reader, purpose, and date or version.
- Ask which document is the authority for each kind of fact: the spec for behavior, the changelog for versions, the original for its translations. This is the owner's policy, so ask; do not decide it. Until you have an answer, or when you cannot ask, report disagreements without choosing a side and mark the open authority question `[needs confirmation]`.
- Code, configuration, or a command you ran is evidence. When you check a value there, say what you checked and where. A document that agrees with the code is not thereby the authority for other facts.

## 2. Build an inventory per document

Do not compare from memory. With more than two or three documents, you will not hold every value in mind, and you will confuse which document said what. Write the inventory down, one document at a time, with a location (file and section or line) for every entry:

- names and terms: what each thing is called, and every defined term
- numbers with their units: limits, timeouts, sizes, prices, dates, versions
- identifiers: commands, flags, environment variables, API paths, file paths, settings
- statements of status: supported, deprecated, required, optional, planned
- decisions, and who decided
- people, roles, and owners
- links and cross-references to other documents and to sections

For the mechanical items, search with a tool that prints each match with its line number instead of reading, and read the hits in context. The patterns are extended regular expressions:

- identifiers: text in backticks, pattern `` `[^`]+` ``
- numbers: pattern `[0-9]+([.,][0-9]+)*`, then read the unit next to each hit. Japanese text may also use full-width digits, which this pattern misses. Search them as literal alternatives, `０|１|２|３|４|５|６|７|８|９`, because a range such as `[０-９]` can match every line depending on the locale.
- links: the link targets in parentheses after a closing bracket. Check that each relative target exists after removing the `#anchor` part, and that each anchor matches a heading in the target: list the headings of the target, the lines that start with `#`. On GitHub, an anchor is the heading text in lowercase, with spaces turned into hyphens and punctuation removed; Korean and Japanese characters stay as they are (`## 재시도 규칙` → `#재시도-규칙`). Other renderers use other rules, so say which rule you assumed.

For a large set, hand each subagent a few documents and the list above, and have it return the inventory with locations. A subagent's inventory is a draft: check a sample of its entries against the documents before you compare.

## 3. Compare by item, not by document

Group the inventory entries that refer to the same thing, then check each group.

- **Same thing, different value**: a timeout of 30 seconds in one document and 60 in another, or a flag spelled two ways. Tag `[inconsistent]` and name every location with its value.
- **Same thing, different name**: "replica" in the spec, "secondary" in the runbook. The reader cannot tell whether they are the same thing. Tag `[inconsistent]`.
- **Same name, different thing**: "user" meaning an account in one document and a person in another. Tag `[inconsistent]`.
- **Status drift**: one document marks a feature deprecated while another tells the reader to use it. Tag `[inconsistent]`.
- **Broken reference**: a link to a file, section, or ID that does not exist, or whose target says something else. Tag `[inconsistent]` and name the link and the target.
- **Gap**: something one document relies on that the document responsible for it does not cover, such as a runbook step that uses a setting the configuration guide never lists. Tag `[blindspot]` and name both documents.

For translations, compare each pair with the list in "Revising existing text": numbers, names and identifiers, links, negations, and hedges and conditions. A section, step, sentence, or warning that exists in one language and not in another is a gap. A note that only a translation needs, such as "menu names follow the English screen", is a deliberate addition: report it only when the original would need it too.

- Comparing the identifiers and numbers of two files as sorted lists without duplicates finds value changes mechanically. Expect deliberate differences, such as language links and localized examples, and read each one before you report it.
- This comparison cannot see a reversed meaning: a translation that turns "is not retried" into "is retried" keeps every identifier and number. Compare negations, hedges, and conditions section by section, reading each sentence against its original. Counting negation words per section points to where to read: in Korean `않|아니|없|못`, in Japanese `ない|ません|ず`. These words also occur inside other words (「まず」), so a count is a pointer, not a finding.
- A name translated on purpose, such as a team or product name in its local form, is not an inconsistency when the organization uses that form. When you cannot tell, mark it `[needs confirmation]` and do not count it.
- A link that sends readers to another language's version when a version in their language exists costs them a switch of language. Report it after the items above, as a question for the owner.

Do not report deliberate repetition, such as the same command in a README and a guide, unless the copies differ. When copies already differ, say that keeping the content in one place and linking to it would prevent the next drift, but leave that choice to the owner.

## 4. Report

- Group the report by item, not by document. For each item, give every location with its value, which side the authority supports if you know it, and what is needed to settle it.
- Put the items that would make a reader act wrongly first: a wrong command, value, or status in a procedure. Naming differences come after.
- Give the count of inconsistent items over the items compared, and list the documents and kinds of items you did not check. An item is one thing the documents state: a value, a name, a status, or a link. Count `[blindspot]` gaps separately.
- Each finding names its locations, so the reader can check it directly. The report is a list of findings, not long text: write it without an outline, and it does not need the separate reviewer of step 7.

## 5. Fix only when asked

- Change the documents that disagree with the authority, not the authority. When the authority is unknown, ask before you change either side.
- A value that may be a deliberate override is not settled by the authority: a runbook that sets a production value different from the spec's default may be right for production. Ask before you change it. When you cannot ask, leave it, and report both values and the question.
- Fix one item in every document at once, so the set does not pass through a new inconsistent state.
- Keep each document's register and voice. Change only the sentences that carry the item. Then rebuild the inventory for the items you changed, and check that every location now agrees. That check replaces the separate reviewer of step 7.
- A gap the documents cannot fill stays a gap. Do not invent the missing content. Report it in the hand-off with who can fill it, not as a mark inside a document that people will use as written.
