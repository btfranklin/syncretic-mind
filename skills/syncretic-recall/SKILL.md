---
name: syncretic-recall
description: Consult the user's Syncretic Mind second brain when starting or resuming work where an earlier decision, preference, relationship, or constraint could change the approach. Also use when the user asks what was decided, why, or what was known at a given time.
---

# Recall relevant context

Before choosing an approach, identify the question that prior knowledge could answer. For example, “Draft the Atlas pilot brief” can depend on an earlier agreement about the audience, even if the user never mentions memory. A self-contained request such as “Sort these names alphabetically” needs no lookup.

Find the bundled command in the installed sibling skill at `syncretic-setup/scripts/syncretic-mind`. Run it with Python 3 using `resolve DIRECTORY`, where DIRECTORY is the actual project directory for this task. Use the absolute path it prints. If the bundled resolver is missing, use a brain only if the user explicitly supplied its path. Otherwise continue with the supplied context and report the missing resolver if it matters. An explicit brain choice from the user takes precedence. Search its domain index and notes for the project, people, aliases, or decision in question. Follow relevant links to the supporting source. Keep the search narrow. If the selected brain is unavailable, continue with supplied context. Mention the gap when it affects the result.

Use current notes for present-day questions. For a past event, check the effective date in the note or source. Git history can help locate an earlier account. The commit date tells you when someone recorded the information. Where a decision affects your answer, briefly identify it and link to its note. Flag unresolved discrepancies and distinguish a missing answer from evidence that something never happened.

Recall is read-only. A lookup needs no save prompt and creates no access log.
