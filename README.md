# Syncretic Mind

![Syncretic Mind](https://raw.githubusercontent.com/btfranklin/syncretic-mind/main/.github/social%20preview/syncretic_mind_social_preview.jpg)

**Your second brain. Powered by the agents you already use.**

Syncretic Mind helps you keep track of what you learn, what you decide, and why. As you work, your AI agent offers to save useful details. You choose what to keep. In a later session, your agent can find the original notes and explain how they apply.

You own the files and their Git history. Keep them on your computer or sync them through a private GitHub repository. You can switch between Codex and Claude Code and keep the same notes.

We have yet to test Syncretic Mind in Claude Cowork. Use Codex or Claude Code.

## Get started

Visit the [Syncretic Mind website](https://syncreticmind.com/) or paste this request into Codex or Claude Code.

> Download https://raw.githubusercontent.com/btfranklin/syncretic-mind/main/docs/install.txt as raw text and follow the instructions to set up my second brain.

The agent asks where to keep your notes. You need Git and Python 3. The agent reuses a working install or chooses one method for its host. Use the native plugin in Codex or Claude Code, or choose `npx skills` if it fits your workflow. GitHub sync also needs a GitHub account and the GitHub CLI.

### Install the Codex plugin

```sh
codex plugin marketplace add btfranklin/syncretic-mind
codex plugin add syncretic-mind@syncretic-mind
```

After you add the marketplace, you can also install Syncretic Mind from that source in the Codex Desktop Plugins Directory. Use the `syncretic-mind:syncretic-setup` skill to open your brain.

### Install the Claude Code plugin

In Claude Code, add the Syncretic Mind marketplace and install the plugin.

```text
/plugin marketplace add btfranklin/syncretic-mind
/plugin install syncretic-mind@syncretic-mind
```

Open a new Claude Code session and run `/syncretic-mind:syncretic-setup`. The plugin contains all four Syncretic Mind skills.

To get updates, run `claude plugin update syncretic-mind@syncretic-mind` and reload plugins or start a fresh session. To enable automatic updates, open `/plugin`, select **Marketplaces**, and enable auto-update for Syncretic Mind.

### Install with npx skills

You can install the same four skills with Node.js and `npx`. This example targets Codex.

```sh
npx --yes skills add btfranklin/syncretic-mind --global --skill syncretic-setup syncretic-recall syncretic-remember syncretic-dream --agent codex -y
```

Use the `syncretic-setup` skill to open your brain. Keep one active installation per agent.

## How it works

- [Setup](skills/syncretic-setup/SKILL.md) creates or clones the brain and installs its commit check.
- [Recall](skills/syncretic-recall/SKILL.md) looks up prior knowledge when it could affect the work.
- [Remember](skills/syncretic-remember/SKILL.md) offers to save useful knowledge and waits for approval.
- [Dreaming](skills/syncretic-dream/SKILL.md) maintains notes and finds connections.

Syncretic Mind stores durable knowledge you approve. Your agent uses host memory for instructions about how it works and offers one save per item.

## Keep your brain on this computer

Tell your agent “Set up my brain on this computer only.” The setup skill creates or reopens a local Git repository at `~/brains/personal`. Each approved save is a local commit. Recall, links, validation, and history work on disk. This option needs no GitHub account or remote. The initial tool downloads need internet access. Later work can run offline.

## Set up your GitHub brain

With GitHub CLI (`gh`) signed in to GitHub.com, run this command from the toolkit checkout.

```sh
tools/syncretic-mind setup
```

Setup finds your personal brain and opens it in `~/brains/personal`. On first use it creates the private repository `syncretic-mind-brain` in your account and pushes a validated starter note. Run the same command in a fresh session. To choose a checkout directory, pass it after `setup`.

For a synced brain, the remote’s `main` is canonical. Recall refreshes from it on the first lookup for each brain in a conversation. Remember completes a save after a successful push to `main`.

Setup recognizes repositories you own by the default name, the description `Personal Syncretic Mind brain`, or the GitHub topic `syncretic-mind-brain`. The description lets setup find a brain after a rename. Add the topic to identify an existing private brain with a different name and description. Setup stops if multiple repositories match.

## Use an existing local brain in the cloud

Tell your agent “I want to use this brain from a cloud session too.” On the computer with the brain, the agent runs `tools/syncretic-mind enable-sync`. This requires a clean checkout and GitHub CLI access to the intended account. The command creates a private GitHub repository when needed and publishes the full history of `main`. It connects the same checkout to the remote. In the cloud session, use the usual setup command.

## Use a project brain

Tell your agent “Use a separate brain for this project.” To set it up yourself, run these commands from the toolkit checkout. Replace the example paths with your project and brain locations.

```sh
tools/syncretic-mind create ~/brains/manage-ai
tools/syncretic-mind bind ~/Development/atlas ~/brains/manage-ai
tools/syncretic-mind resolve ~/Development/atlas
```

Recall and remember use the task's project directory. They check enclosing Git repositories from the closest outward and use the first binding. With no binding, they use `~/brains/personal`. If a bound brain is unavailable, the agent reports the problem and keeps project notes out of the personal brain.

The binding lives in the project repository's local Git configuration. It is shared by its Git worktrees. Repeat the binding for a separate clone or cloud checkout. The brain has its own Git history and can be set up locally or cloned from a private remote.

## Dreaming

Say “Dream on my project brain” for a manual review. Ask for a full review to revisit every note. During setup, you can enable Dreaming at midnight in your time zone. You can change the time or pause the schedule. Each brain needs one scheduler with access to its persistent checkout.

Dreaming can consolidate repetition, repair links, and commit editorial corrections. Scheduled runs work unattended. They sync editorial changes when a remote exists, leave uncertain or substantive changes untouched, and report useful findings or failures. A local Git reference records the last successful review for each branch. After a missed run, the next review covers all changes since that commit.

### Set up nightly Dreaming

1. Install all four skills using the [agent guide](docs/install.txt). Existing users can repeat the installation step to add Dreaming.
2. On the computer that keeps the brain, say “Schedule Dreaming for this brain every night at midnight in my time zone.” Choose another time if needed.
3. In Codex Desktop, use a dedicated Dreaming chat that creates its own recurring task. In Claude Code Desktop, use a local scheduled task with the brain checkout as its working folder. Have the agent confirm where results appear, the brain path, branch, time zone, and next run. [Scheduling instructions](skills/syncretic-setup/SKILL.md#schedule-dreaming)
4. Check the result of the first scheduled run. For a synced brain, confirm that an editorial commit reaches the private remote. A review without edits creates no commit. Say “Dream on this brain now” if you want to try a manual review.

The agent host runs the schedule. A host without recurring tasks can run manual reviews. To change or stop the task, ask the agent on the scheduling computer to reschedule or disable Dreaming for that brain.

## Validate before committing

Every documentation commit must pass Perfect Doc. The [pre-commit script](skills/syncretic-setup/scripts/pre-commit) checks the staged tree with the repository's `perfect-doc.toml`. It checks links across the tree, including links to deleted or renamed files. A failed check stops the commit.

Use the [setup command](tools/syncretic-mind) on a machine with Python 3 and Git. Setup uses an existing Perfect Doc installation when available. Otherwise it downloads the official release for the host, checks that it matches the SHA-256 digest GitHub reports for that release asset, and installs the executable inside the checkout’s Git directory. This first download needs internet access. Later commits run offline. Automatic downloads support macOS on Apple silicon or Intel and Linux on x86-64. The current Linux binary requires glibc 2.38 or later. To create a local-only brain, run this command from the toolkit checkout.

```sh
tools/syncretic-mind create ~/brains/personal
```

To clone a specific repository, use its Git remote URL. Replace the example URL with the URL of your brain.

```sh
tools/syncretic-mind clone https://github.com/YOUR-ACCOUNT/YOUR-BRAIN.git ~/brains/personal
```

Use a new or empty destination directory. Setup installs the hook automatically for direct Git commits. It keeps the brain's existing Perfect Doc configuration. If the brain has no configuration, setup stages the default configuration for the first commit. A local brain can operate offline.

For Codex Cloud and Claude Code cloud, follow the [hosted setup instructions](skills/syncretic-setup/SKILL.md#hosted-cloud-sessions). They cover private repository access, the first download, and Linux compatibility.

## Development

Claude Code plugin updates follow commits to `main`, so the Claude manifest omits a fixed `version` field.

Run `make check` to run the tests and check the documentation. To check only the documentation, run `perfect-doc check . --offline --no-banner`.

GitHub Actions publishes the static files in `docs/` to GitHub Pages when they change on `main`.

## License

[MIT](LICENSE) © 2026 B.T. Franklin
