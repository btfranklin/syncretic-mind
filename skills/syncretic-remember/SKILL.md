---
name: syncretic-remember
description: Save or correct approved durable knowledge in the user's Syncretic Mind brain. At a decision or handoff, offer one brain save when new knowledge would change a future session. Reserve host memory for instructions about how the agent works.
---

# Remember useful knowledge

First identify a direct save request or a new fact, rationale, correction, preference, or finding that could change a future task. Skip routine progress and facts already supplied by the project. If neither condition applies, finish without resolving a brain.

Find the bundled command in the installed sibling skill at `syncretic-setup/scripts/syncretic-mind`. In a Claude Code plugin session, use `${CLAUDE_PLUGIN_ROOT}/skills/syncretic-setup` as the setup skill directory. Claude substitutes the plugin root when it loads this skill. Run it with Python 3 using `resolve DIRECTORY` for the actual project. Honor an explicit brain choice. If the resolver is missing or the brain is unavailable, report the specific blocker. Use the same brain for the offer and the commit. Check the relevant note for an existing answer.

When useful knowledge emerges, finish the user's task and put one specific question in your reply at the natural stopping point. For example, “Should I save in your Syncretic Mind brain that Atlas needs a plain-text export because the pilot team works offline?” A status statement about an unsaved fact leaves the user without a choice. Group related points in one offer. Preserve conditions and uncertainty in the proposed wording.

Save durable knowledge the user approves in their Syncretic Mind brain. Use host memory for instructions about how the agent works, such as coding style or tool preferences. Offer one save to the appropriate store. If host memory already contains knowledge that belongs in the brain, offer to save it to the brain only. Leave existing host memory and settings under the user's control.

Wait for approval before editing the brain, making a commit, or syncing the proposed change. A direct request to remember a specific fact or correct a brain note gives approval for that change. Silence gives no approval. If the user declines, drop the offer. If the user narrows it, save only the approved part.

Before editing, verify that the checkout is on `main`. For a synced brain, the configured remote's `main` is canonical. Fetch its `main` and fast-forward when possible. Check whether the approved knowledge is already there. If local and remote history diverge, reconcile them on `main` before editing or report the blocker. Preserve pending work. If unpublished commits are present, verify their scope and authorization before including them in any push. Use `main` only. Do not create branches or open pull requests.

Update the existing concept when possible. Record the source, relevant links, and any event date or rationale a future reader needs. An approved proposal can still be tentative. Keep that distinction in the note. If the brain already contains the approved knowledge, leave it as it is.

Check the index before you stage the approved edits. If unrelated files are already staged, preserve them and leave the memory edits uncommitted until the index is clear. Do not commit unrelated changes. Stage only the approved edits. Let the installed Perfect Doc pre-commit hook validate each documentation commit. In a checkout without the hook, run the setup skill’s bundled `scripts/pre-commit` with `sh` from the brain checkout before committing. The check validates the entire staged tree offline with the brain's own configuration. This includes additions, renames, and deletions. Commit only after the check passes. If it fails, correct the problem and check the revised staged tree. If the executable or configuration is missing, report what is needed and leave the edits uncommitted.

Describe the substantive change in the commit message. Use Git history and diffs for a list of edits, authors, and commit dates. Skip routine entries in a separate change log.

Use a journal only when the sequence of real events matters in its own right. For example, a pilot ended on Friday and the team explained its decision on Monday. Preserve those dates and the explanation if they matter, even if both were recorded in one commit on Tuesday. Put the information in its most useful home and link to it from elsewhere.

Check `git remote` in the brain checkout. With no remote, the local commit completes the save. Report that it was saved on this computer.

With a remote, push the validated changes directly with `git push --no-follow-tags REMOTE HEAD:refs/heads/main`. A successful push completes the save. If the remote advanced first, fetch its `main`, integrate it on local `main`, check for conflicting facts, validate the integrated result with Perfect Doc, and retry. Ask the user only if the evidence leaves a substantive choice open. Preserve local work if you cannot integrate or push. Report that the save is pending and identify the failure. Never force-push.
