---
name: syncretic-setup
description: Create or open a Syncretic Mind brain, bind a separate brain to a project, or make a local brain available in cloud sessions. Offer, change, pause, or remove nightly Dreaming for a brain.
---

# Set up a brain

Find the [bundled setup command](scripts/syncretic-mind) relative to this SKILL.md. Run it with Python 3 from the installed skill directory. In a Claude Code plugin session, the setup skill directory is `${CLAUDE_PLUGIN_ROOT}/skills/syncretic-setup`. Claude substitutes the plugin root when it loads this skill. Follow the user's storage choice. If it is unclear, ask whether they want their notes only on this computer or also in a private GitHub repository.

- **On this computer only.** Run `python3 scripts/syncretic-mind create`. The default directory is `~/brains/personal`. Add a directory argument for another location. Use Git locally. Skip GitHub account checks and remote operations.
- **Private GitHub sync.** Check that the GitHub CLI is signed in to the intended account. Run `python3 scripts/syncretic-mind setup` to find or create the private brain.
- **Specified remote.** Use `clone REMOTE DIRECTORY` when the user supplies a Git remote.

Both storage options install a pre-commit hook that runs Perfect Doc. If setup cannot find Perfect Doc on PATH, it downloads the latest matching binary from [Perfect Doc releases](https://github.com/btfranklin/perfect-doc/releases) and checks that it matches the SHA-256 digest GitHub reports for that release asset. Automatic downloads cover Apple silicon and Intel Macs and Linux x86-64 with glibc 2.38 or later. On other hosts, supply a working Perfect Doc executable on PATH before setup. Use a persistent directory on the user's computer for local-only storage.

Report success after the command completes. If the remote is unavailable, report the access problem and keep the existing brain as the target.

## Make a local brain available in the cloud

Work on the computer that has the existing brain. Check that GitHub CLI is signed in to the intended account. Run `python3 scripts/syncretic-mind enable-sync` from the installed setup skill. Pass the existing brain directory if it differs from `~/brains/personal`. If the brain has pending edits, ask the user whether to save them before enabling sync.

This command publishes the full history of `main` to a private GitHub brain and connects the local checkout to it. Use `main` for all brain work. The configured remote’s `main` is canonical. If GitHub already has different history, report the conflict and keep both histories. In the cloud session, run `python3 scripts/syncretic-mind setup` with access to the same account and repository.

## Set a brain for a project

Create or clone a separate brain checkout at the path the user chooses. Run `python3 scripts/syncretic-mind bind PROJECT_DIRECTORY BRAIN_DIRECTORY`. This records the binding in the project's local Git configuration. Run `python3 scripts/syncretic-mind resolve PROJECT_DIRECTORY` to verify the selected brain. Repeat the binding in a fresh clone or cloud session when the user wants the project brain there.

## Schedule Dreaming

After you create or open a brain, check for an existing Dreaming schedule by canonical checkout path and remote identity. Honor prior choices, including a pause or refusal. A fresh clone does not transfer scheduling responsibility. If the host cannot schedule tasks, explain how to run Dreaming manually.

If the user has not decided, explain that Dreaming tidies notes and links while they are away. It commits supported editorial changes and syncs them if a remote exists. It leaves uncertain or substantive changes untouched and reports useful findings without waiting for a reply. Ask once, using the local time zone.

> Would you like to enable Dreaming every night at midnight in your time zone?

Wait for approval before enabling Dreaming. Keep this choice separate from permission to save a first note. Use the host's scheduling tool on one persistent checkout. Check which host owns the task if necessary. Update an existing task instead of creating a duplicate. Use the requested time and time zone. Enable catch-up if available. Use quiet completion only if findings and failures still reach the user.

Give each brain a dedicated place where scheduled Dreaming runs recur and the user can find results. Prefer a dedicated session that owns its own recurring task when the host supports this. On other hosts, choose the closest supported setup with the user. Explain where runs happen, where results appear, and which device must be available.

Use this one-line prompt. Substitute the absolute path to the installed skill file, the absolute checkout path, and `main`. Keep the review rules in the skill.

> Run syncretic-dream (SKILL_PATH) on BRAIN_PATH, branch BRANCH.

In Codex Desktop, use a local project that includes the brain checkout as a workspace folder. Add the checkout to an existing project or use it as its own project. Keep the brain in its own Git repository. After consent, start or reuse a dedicated Dreaming chat in that project. Hand off the absolute paths to the checkout and skill, the branch, and the approved schedule and time zone. Have that chat verify it can access the checkout and create its own recurring in-chat task. If you cannot start the chat, give the user the handoff prompt. If the project has multiple folders, use the absolute brain path for every command that reads or changes brain files or Git state.

When moving an existing schedule, pause it before activating the replacement. Verify the new task belongs to the intended chat and is the only active Dreaming task for the brain. Remove the old task after verification. Make later schedule changes from the chat that owns the task. Updating an in-chat task from another chat can change which chat owns it.

### Claude Code Desktop

For a local or synced brain on this computer, use a local Claude Desktop scheduled task. After consent, create or update the task with the host's scheduling tool when it is available. Set its working folder to the persistent brain checkout. If the tool uses the current session folder, start from the brain checkout and verify the saved folder. If you cannot set or verify it, use the **Scheduled** page in the **Code** tab to select **Local** or **Only on this computer** and set the working folder. Keep it in local mode so the task can use the hook and review checkpoint. Use the approved schedule and keep one active task per brain.

After saving the task, open its settings and confirm the saved permission mode is **Auto** and the selected model supports Auto. If needed, ask the user to select Auto on the task's page and choose an eligible model. If Auto is unavailable, offer manual Dreaming.

Use this prompt with the exact brain path. The installed plugin supplies the skill in each new run session.

> Run syncretic-mind:syncretic-dream on BRAIN_PATH, branch main.

Open the task's history to see each run and its results. The computer must be awake and Claude Desktop must be open at the scheduled time. On launch or wake, Desktop runs the most recent missed task once if it was due in the last seven days. Mention this catch-up behavior in the setup summary. A CLI `/loop` ends with its session. A cloud task that runs while the computer is off needs its own access to the private Git remote, the plugin, and the brain's validation tools. Verify that environment separately before offering cloud scheduling.

Use **Run now** on the task to test its permissions. Open the run in the task history and confirm the session ran in Auto. A permission prompt or a fallback to another mode fails this test. Report the blocker and leave unattended verification pending. Keep permissions scoped to the brain checkout. The task needs to load the installed skill and scripts, read and edit notes, write Git metadata, and run Python 3, Git, and the offline Perfect Doc hook. A synced brain also needs Git credentials for the configured remote and network access to fetch and push `main`. Review any permission prompts from that test. Approve only the operations and access needed for this task. If the host cannot grant them narrowly, explain the blocker and offer manual Dreaming. Verify a scheduled run without permission prompts after the permission test.

Auto mode completed unattended scheduled edits, validation, commits, and pushes in tests with a local Git remote and a private GitHub repository. The tests used the normal Git credentials for each checkout. They needed no permission prompts or additional rules. Verify Auto mode with the user's checkout and remote because their network and credential settings can differ.

### Verify the schedule

Verify the saved schedule. Check the first actual scheduled run before calling Dreaming verified. Confirm that the run found the installed skill and could run Perfect Doc, write to the checkout and its Git metadata, and complete without human input. For a synced brain, verify an actual editorial commit on the configured remote. If there are no edits, leave commit and push verification pending.

The scheduler can use scoped automatic approval if the host supports it. Workspace access alone may leave Git metadata or network access restricted. If an operation needs human approval during a scheduled run, report the specific blocker and leave the review checkpoint unchanged. Use manual Dreaming until the host can run the task with the required scoped permissions.

In the setup summary, name Dreaming and report whether it is active, already scheduled, awaiting approval, declined, paused, or unavailable. For active schedules, include the destination for runs and results, checkout, branch, time zone, and next run. State whether unattended verification passed or is pending. Use the same scheduling tool to change, pause, or remove the task on request.

## Hosted cloud sessions

Confirm that the session's GitHub identity can access the brain. A session with access only to the project repository may need separate access to the brain. Setup needs permission to create a private repository on first use.

- **Codex Cloud.** In the cloud workspace, check the environment's repository access and network settings. For a restricted network, the first download needs HTTPS access to `api.github.com`, `github.com`, and `release-assets.githubusercontent.com`. For repeated use, prepare the tools in a reusable environment. Keep an environment containing a private brain accessible only to its intended users. [Codex cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments)
- **Claude Code cloud.** Anthropic-hosted sessions use Ubuntu 24.04 on x86-64, which matches the Linux binary. The default Limited network policy lists all three download domains above. Check the selected environment's policy if the download fails. [Claude Code cloud environments](https://code.claude.com/docs/en/cloud-environments)

If setup reports an unsupported Linux host, use `uname -m` and `getconf GNU_LIBC_VERSION` to check it. The current release archive requires x86-64 and glibc 2.38 or later. After setup, commit validation works offline. Git still needs remote access to fetch and push brain updates.
