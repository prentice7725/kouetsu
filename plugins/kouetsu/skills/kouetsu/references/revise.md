# Revising existing text

The two rules in the "Workflow" section of the skill's main file come first. The rest of the job follows.

- When the text needs a separate reviewer (see "Long and short text" in the skill's main file), give your revision to one reviewer as in `references/review`, once. Fix only the sentences behind the misreads, inconsistencies, and gaps it reports; this does not count as a second pass over the whole text. Run more rounds only if the user asks. When a later round flags a place you already fixed, write that sentence again as `references/review` describes, with the facts, certainty, and register of the original.
- If layer 1 is empty (no point, no evidence), say so before polishing sentences.
- Compare the two versions before handing off. Rewriting loses facts most often where it removes triplets, modifiers, bold, or hedges. List these items in the original and in the revision, with a search tool as in `references/counting`, and check that each one survived:
  - numbers, dates, versions, and units
  - names, identifiers, code, file paths, and links
  - quotations
  - negations (not, 아니다, 않다, 없다, ない, ません, ず)
  - hedges and conditions (may, if, unless, 것으로 보인다, かもしれない, 場合)

  An item that disappeared, appeared, or changed is an error unless you changed it on purpose and can say why. Restore it. If you cannot tell whether a change alters the meaning, keep the original wording and report it in the hand-off.
- Also count the layer-3 patterns in both versions. A pattern that grew is one you introduced while removing another: removing dashes tends to add participle clauses, removing triplets tends to add pairs. Fix only the sentences you made worse.
- When the document lives in a shared editor (Google Docs, Notion, Confluence) and the tool can add suggestions or comments, return changes that way instead of overwriting the text, unless the user asks you to overwrite it. Other people may be editing the same document, and the author keeps the decision.
- Revise in one pass. After the comparison, fix only what it found. Do not run another rewriting pass over the whole text to remove leftover patterns: a second pass trades one pattern for another and drifts from the original's meaning. Report leftover patterns instead.
