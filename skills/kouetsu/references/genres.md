# Genre checklists

Read only the section for the genre of the text. Each section lists what that genre's reader comes for, so it extends the layer 1 questions. A missing item is a gap: decide it, ask, or mark it `[needs confirmation: what]`, as in "When an answer is missing". Never fill it with a plausible guess.

A template or convention the repository or organization already uses takes precedence. Fill that template, and use this file only to check that the content is there. An item that does not apply can be left out; when the reader would expect it, say in one line why it does not apply.

Patterns marked "search" are literal alternatives for step 6. Count them in the relevant part only (the subject line, the list of action items).

## Commit messages

Reader: someone running `git log` or `git blame` months later, without this conversation.

- The subject completes "If applied, this commit will ___". It names what changes in the codebase, specifically enough to tell this commit apart from its neighbors.
- Follow the repository's existing format: language, prefixes such as `feat:` or `fix(scope):`, and line length. Read a few recent commits to find it. Without one, keep the subject to about 50 characters with no trailing period, leave a blank line, and wrap the body at 72.
- The body says why, not how: the diff already shows how. Cover what the code did before and what was wrong with it, what it does now, why this way, and any side effects. A one-line change whose reason is obvious needs no body.
- Breaking changes, required migrations, and behavior users will notice get a line of their own. Use the repository's marker if it has one (Conventional Commits uses `!` after the type and a `BREAKING CHANGE:` footer).
- Refer to issues by ID or link, plus enough context to understand the commit if the link stops working.
- Weak subjects. Search the subject line: `^(Fix|Fixed) bug$|^Update$|^Updates$|^WIP$|^Changes$|^Misc|^Address review|^修正$|^수정$`

## Pull request descriptions

Reader: the reviewer now, and someone reading the history later who cannot ask the author.

- The first line stands on its own and says what the change does. "Fix bug", "Phase 1", "Add patch", or "Move code from A to B" with no reason forces the reader to open the diff.
- The body covers:
  - the problem, and why it matters now
  - the approach, and why this one over the obvious alternative
  - its known shortcomings and tradeoffs
  - what you tested and how, separating what you ran from what you did not run
  - what the reviewer should look at closely, and what is out of scope or left for a follow-up
- Put the needed context in the description itself. Links to tickets, chats, or internal documents may be inaccessible to later readers or may disappear.
- Before asking for the final review or merging, reread the description against the final diff. Review often changes the change, and a stale description misleads the history.
- For changes users can see, show the result (before and after, a screenshot, a sample output).

## Incident postmortems

Reader: people who were not in the incident (other engineers, stakeholders, future on-call) and who must understand it without reconstructing it.

- Required content:
  - a summary of two or three sentences: what broke, for whom, for how long, and whether it is resolved
  - impact with numbers: users or requests affected, duration, data loss, and money if any, with the time zone stated
  - a timeline with timestamps, including when the problem started, when it was detected, and when it was mitigated
  - detection: how it was found, and how long it took
  - root cause and contributing factors, deep enough that an action item can prevent the class of failure, not only this instance
  - what went well, what went badly, and where you were lucky
  - action items, each with an owner, a priority, and a tracking ID
- Separate the confirmed cause from hypotheses. A cause you have not confirmed is labeled as a hypothesis, with what would confirm it.
- Blameless: name actors by role or system ("the on-call engineer", "the deploy pipeline"), not by person, and describe each decision with the information available at the time. This is how the layer 2 actor rule applies in this genre: the actor is still named, as a role or system. Do not hide the action in a passive.
- Each action item is concrete and checkable ("alert when the queue depth stays above 10,000 for 5 minutes"). Vague items get no owner and never close. Search the action items: `be more careful|improve monitoring|add more tests|increase awareness|주의하겠|주의를 기울|모니터링 강화|재발 방지에 힘쓰|注意を徹底|監視を強化|再発防止に努め`
- Review questions before publishing: Is the key data collected? Is the impact complete? Is the root cause deep enough? Are the action items prioritized for the risk? Do the people affected know?

## Design docs and RFCs

Reader: reviewers deciding whether to approve, and later engineers asking why the system was built this way.

- Context and scope: the current situation, stated as facts, before any proposal.
- Goals and non-goals. A non-goal is something that could reasonably be a goal but is deliberately excluded ("no offline mode in the first release"). A negated goal ("the system should not lose data") is not a non-goal.
- The design, at the level where its tradeoffs are visible. Detail that only matters to the implementer can wait for the code.
- Alternatives considered, each with the tradeoff that ruled it out. If no alternative was weighed, the document is an implementation manual: say so, or ask whether a design review is needed at all.
- Cross-cutting concerns: security, privacy, observability, migration and rollout, rollback, and cost. Address each, or say in one line why it does not apply.
- Open questions, each with who decides and what is blocked until then. Label your own decisions as decisions, as in layer 1.
- Status (draft, in review, accepted, superseded) and the date of the last change.

## Procedures and instructions

Covers runbooks, setup and migration steps, error messages, tool and function descriptions, and instructions written for another agent. Reader: a person or a model that carries out the text without being able to ask the writer what a sentence means. A wrong reading here costs a wrong action, not only time.

- Before the first step, say what the reader will have when they finish and what must already be true (access, versions, a backup).
- One action per step. "Open the file and check line 3, then restart the service" is three steps. Korean and Japanese sentences do not split into words cleanly, so in those languages this rule replaces the length cap below.
- Number the steps when there are three or more, or when order matters. Keep a condition with its action, condition first: "If the check fails, stop and roll back."
- Put a warning, or an action that cannot be undone, on its own line before the step it applies to. A warning after the step is `[buried]`: the reader has already done it. In a numbered list, make the warning the first line of that step, so the list keeps its numbering.
- A condition with no content ("as needed", "if appropriate", 「必要に応じて」, "필요에 따라") does not tell the reader when to act. State the actual condition, or mark it as a gap.
- In English, keep a step to about 20 words and a descriptive sentence to about 25. A longer sentence is a reason to look for a second action, not a reason to cut: keep a condition, a scope, or a number even when the sentence runs long.
- Use one verb for one action throughout (always "check", not "check", "verify", and "confirm" in turn), and one name for each command, file, field, or screen element, spelled exactly as the reader will see it.
- Define a domain term where it first appears, or link to its definition.
- Where the outcome is not obvious, say what the reader sees when a step succeeds and what to do when it does not.
- Keep hedges that describe real uncertainty. An error message that says "may have failed" because the system does not know must not become "failed".
- An error message says what happened, the cause if it is known, and what the reader can do next.
- A tool description or an instruction for an agent says what the tool or task does, what it needs, what it returns, and what it does not do. The reader has no context beyond the text.
- Several actions in one step. Search the numbered steps only, one hit per step: `` grep -E '^ *[0-9]+\.' file | grep -c -E ', then | and then |after that|고,? |며,? | 뒤 | 뒤에 | 후 |하고 나서|그다음|し、|い、|たら|てから|た後|その後' ``. Korean and Japanese chain actions with a connective ending ("접속하고", "점검하며") or a verb's continuative form and a comma (「実行し、」「行い、」), which a word list cannot catch, so the pattern is broad and a hit is a reason to read the step, not a finding. A condition followed by one action ("완료되면 X를 실행합니다", 「完了したら X を実行します」) is one step.

## Sources

The items above paraphrase these guides; none is quoted. The procedures section adapts only the rules of ASD-STE100 that fit this skill, and none of its approved dictionary, which ASD does not allow others to republish.

- Chris Beams, "How to Write a Git Commit Message": https://cbea.ms/git-commit/
- Conventional Commits 1.0.0: https://www.conventionalcommits.org/
- Google Engineering Practices, "Writing good CL descriptions": https://google.github.io/eng-practices/review/developer/cl-descriptions.html
- Google SRE book, chapter 15, "Postmortem Culture: Learning from Failure": https://sre.google/sre-book/postmortem-culture/
- Malte Ubl, "Design Docs at Google": https://www.industrialempathy.com/posts/design-docs-at-google/
- ASD-STE100 Simplified Technical English: https://www.asd-ste100.org/
- Dustin Yuchen Teng, asd-ste100-skill (MIT): https://github.com/danyuchn/asd-ste100-skill
