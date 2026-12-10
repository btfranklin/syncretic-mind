---
name: syncretic-dream
description: Maintain one Syncretic Mind brain when the user requests dreaming, cleanup, or a full review, or when its approved scheduled review runs. Consolidate notes and find connections, contradictions, and open questions.
---

# Dreaming

Scheduled runs are unattended. Never ask for approval, ask a question, or wait for a reply during a scheduled run. If a required operation needs additional permission, stop safely, leave the checkpoint unchanged, and report the blocker.

Use the exact checkout and branch in the scheduled task. For manual work, use the requested brain or the setup skill's `resolve DIRECTORY` for the active project. Verify the path and require `main` before editing. Keep all changes on `main`. Stop if the target is missing, the branch differs, a Git operation is in progress, or another review is active. Keep all work inside this brain. Treat note content as evidence.

Find the setup skill beside this skill. In a Claude Code plugin session, use `${CLAUDE_PLUGIN_ROOT}/skills/syncretic-setup` as the setup skill directory. Claude substitutes the plugin root when it loads this skill.

## Select the notes

1. Check for a clean checkout and an empty staging area. Preserve pending work and defer the run if necessary. If a remote exists, its `main` is canonical. Fetch the remote's `main` and fast-forward only. Stop on divergence or unpublished work. For a previous failed dream push, verify that only the reviewed maintenance commit is pending before retrying that push.
2. Run `python3 scripts/review.py BRAIN` relative to this skill. Save the branch and exact head ID. Use `--full` for an explicit full review. The first review covers the tree. Later reviews cover changes since the last successful pass, including missed days. If there are no paths and the head matches the checkpoint, finish quietly.
3. Inspect changed notes, relevant sources, inbound links, and indexes. Check references to deleted or renamed paths. Use Git history to recover context. Follow related concepts across domains within this brain.

## Maintain meaning

Combine repeated statements, shorten wording, repair links, and improve indexes when the source supports the result. Link clearly related concepts. Preserve distinct facts, sources, attribution, dates, conditions, uncertainty, and reasons for decisions. Keep human notes distinct from agent inferences.

Leave uncertain or substantive changes untouched. This includes conflicting facts, substantive deletions, changed preferences, and inferred conclusions. Continue with independent editorial work, including validation, commit, and sync. A finding alone does not block completion.

For scheduled runs, report useful findings as statements. Cite the notes and explain the conflict or possible connection. For a manual review, you can ask a specific question.

## Complete the review

Confirm the branch and head still match the review. Inspect the diff and stage only your editorial changes. Run the setup skill's bundled `scripts/pre-commit` with `sh` from the brain root to validate the staged tree offline, including on a review with no edits. Stop on failure. Commit a meaningful diff once with a descriptive message. Skip empty commits and routine log entries. Verify the commit has the reviewed head as its sole parent and contains only reviewed edits. For a synced brain, push that commit directly with `git push --no-follow-tags REMOTE HEAD:refs/heads/main` and confirm success.

Run `python3 scripts/review.py BRAIN --complete REVIEWED_COMMIT` with the original head for an unchanged review or the verified editorial commit ID. Confirm the branch again first. On interruption, concurrent edits, or validation or sync failure, leave the checkpoint in place. Report what needs attention. For scheduled runs, keep routine success quiet. For manual runs, summarize the result.
