---
name: syncretic-recall
description: Consult the user's Syncretic Mind second brain when starting or resuming work where an earlier decision, preference, relationship, or constraint could change the approach. Also use when the user asks what was decided, why, or what was known at a given time.
---

# Recall relevant context

Before choosing an approach, identify the question that prior knowledge could answer. For example, “Draft the Atlas pilot brief” can depend on an earlier agreement about the audience, even if the user never mentions memory. A self-contained request such as “Sort these names alphabetically” needs no lookup.

Find the bundled command in the installed sibling skill at `syncretic-setup/scripts/syncretic-mind`. In a Claude Code plugin session, use `${CLAUDE_PLUGIN_ROOT}/skills/syncretic-setup` as the setup skill directory. Claude substitutes the plugin root when it loads this skill. Run it with Python 3 using `resolve DIRECTORY`, where DIRECTORY is the actual project directory for this task. Use the absolute path it prints. If the bundled resolver is missing, use a brain only if the user explicitly supplied its path. Otherwise continue with the supplied context and report the missing resolver if it matters. An explicit brain choice from the user takes precedence. If the selected brain is unavailable, continue with supplied context. Mention the gap when it affects the result.

Before reading a synced brain, refresh it from the configured remote's `main` branch. The remote `main` is canonical. Do this at the first recall for each brain in the conversation. Record a successful refresh in the conversation context. Reuse it for later recalls of that brain unless the user asks for a refresh or you know the remote changed. A failed refresh does not count.

For a clean checkout on `main`, run `git pull --ff-only REMOTE main` and verify that local `HEAD` equals the fetched tip. If refresh fails, or if local changes or commits prevent an exact match, preserve local work and report the blocker. Use the fetched remote commit for recall if available. Treat any older copy as stale and label it if you use it. A local-only brain needs no network operation.

Search the selected snapshot's domain index and notes for the project, people, aliases, or decision in question. Follow relevant links to the supporting source. Keep the search narrow.

Use current notes for present-day questions. For a past event, check the effective date in the note or source. Git history can help locate an earlier account. The commit date tells you when someone recorded the information. Where a decision affects your answer, briefly identify it and link to its note. Flag unresolved discrepancies and distinguish a missing answer from evidence that something never happened.

If host memory and the brain disagree about a fact, compare the sources, dates, and scope. Prefer the record with the strongest current evidence. Report the conflict when it affects the answer. If the evidence is inconclusive, state what remains uncertain.

Recall can refresh the checkout. A lookup needs no save prompt and creates no memory commit or access log.
