---
name: syncretic-setup
description: Create or open a Syncretic Mind brain, bind a separate brain to a project, or make a local brain available in cloud sessions. Offer, change, pause, or remove nightly dreaming for a brain.
---

# Set up a brain

Find the [bundled setup command](scripts/syncretic-mind) relative to this SKILL.md. Run it with Python 3 from the installed skill directory. Follow the user's storage choice. If it is unclear, ask whether they want their notes only on this computer or also in a private GitHub repository.

- **On this computer only.** Run `python3 scripts/syncretic-mind create`. The default directory is `~/brains/personal`. Add a directory argument for another location. Use Git locally. Skip GitHub account checks and remote operations.
- **Private GitHub sync.** Check that the GitHub CLI is signed in to the intended account. Run `python3 scripts/syncretic-mind setup` to find or create the private brain.
- **Specified remote.** Use `clone REMOTE DIRECTORY` when the user supplies a Git remote.

Both storage options install the commit hook and obtain Perfect Doc when needed. Use a persistent directory on the user's computer for local-only storage.

Report success after the command completes. If the remote is unavailable, report the access problem and keep the existing brain as the target.

## Make a local brain available in the cloud

Work on the computer that has the existing brain. Check that GitHub CLI is signed in to the intended account. Run `python3 scripts/syncretic-mind enable-sync` from the installed setup skill. Pass the existing brain directory if it differs from `~/brains/personal`. If the brain has pending edits, ask the user whether to save them before enabling sync.

This command publishes the existing commits, branches, and tags to a private GitHub brain and connects the local checkout to it. If GitHub already has different history, report the conflict and keep both histories. In the cloud session, run `python3 scripts/syncretic-mind setup` with access to the same account and repository.

## Set a brain for a project

Create or clone a separate brain checkout at the path the user chooses. Run `python3 scripts/syncretic-mind bind PROJECT_DIRECTORY BRAIN_DIRECTORY`. This records the binding in the project's local Git configuration. Run `python3 scripts/syncretic-mind resolve PROJECT_DIRECTORY` to verify the selected brain. Repeat the binding in a fresh clone or cloud session when the user wants the project brain there.

## Schedule dreaming

After creating or opening a brain, check for an existing schedule using the canonical brain path and remote identity when available. Honor a prior choice. If the user has not chosen, ask once whether the agent can maintain this brain daily at midnight in their local time zone. Explain that the agent can commit editorial improvements and sync them, and will ask about factual changes. Enable only with consent.

Use the host's scheduling tool on one designated persistent checkout. Confirm which host owns the schedule if another machine may already run it. Update an existing task for the same brain. Use the user's time and time zone, with daily midnight as the default. Enable catch-up if available. Verify the saved schedule and next run. Use the same tool to change, pause, or remove it on request. If scheduling is unavailable, explain how to request a manual dream.

Give the task the absolute brain path, current branch, and installed `syncretic-dream` skill. Instruct it to review only that checkout and report only decisions, findings, or failures that need attention. Use the host's quiet completion option when it preserves these reports. A fresh clone alone does not transfer scheduling responsibility.

## Hosted cloud sessions

Confirm that the session's GitHub identity can access the brain. A session with access only to the project repository may need separate access to the brain. Setup needs permission to create a private repository on first use.

- **Codex Cloud.** In the cloud workspace, check the environment's repository access and network settings. For a restricted network, the first download needs HTTPS access to `api.github.com`, `github.com`, and `release-assets.githubusercontent.com`. For repeated use, prepare the tools in a reusable environment. Keep an environment containing a private brain accessible only to its intended users. [Codex cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)
- **Claude Code cloud.** Anthropic-hosted sessions use Ubuntu 24.04 on x86-64, which matches the Linux binary. The default Limited network policy lists all three download domains above. Check the selected environment's policy if the download fails. [Claude Code cloud environments](https://code.claude.com/docs/en/cloud-environments)

If setup reports an unsupported Linux host, use `uname -m` and `getconf GNU_LIBC_VERSION` to check it. The current release archive requires x86-64 and glibc 2.38 or later. After setup, commit validation works offline. Git still needs remote access to fetch and push brain updates.

Use this task prompt after substituting the exact path and branch. If the scheduler cannot discover skills, include the absolute path to the installed dream skill's SKILL.md.

> Run syncretic-dream on the brain at BRAIN_PATH on branch BRANCH. Use only this checkout. Review changes since the last successful pass. Follow the skill's rules for editorial changes, validation, sync, and completion. Report decisions I need to make, new insights worth reviewing, or errors that need attention.
