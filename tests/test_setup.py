import json
import os
import sys
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest


COMMAND = Path(__file__).resolve().parents[1] / "tools/syncretic-mind"


class BrainSetupTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.env = {
            **os.environ,
            "GIT_CONFIG_GLOBAL": str(self.root / "gitconfig"),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "Test",
            "GIT_AUTHOR_EMAIL": "test@example.invalid",
            "GIT_COMMITTER_NAME": "Test",
            "GIT_COMMITTER_EMAIL": "test@example.invalid",
        }

    def command(self, *args, cwd=None, success=True):
        result = subprocess.run(
            args, cwd=cwd or self.root, env=self.env, capture_output=True, text=True
        )
        self.assertEqual(result.returncode == 0, success, result.stderr + result.stdout)
        return result.stdout + result.stderr

    def check_commits(self, brain):
        page = brain / "note.md"
        page.write_text("# Note\n\nSee [missing](missing.md).\n")
        self.command("git", "add", "note.md", cwd=brain)
        page.write_text("# Note\n\nCorrected note.\n")
        error = self.command("git", "commit", "-m", "Broken link", cwd=brain, success=False)
        self.assertIn("missing.md", error)
        self.command("git", "add", "note.md", cwd=brain)
        self.command("git", "commit", "-m", "Valid note", cwd=brain)

    def test_local_brain_without_github_or_git_identity(self):
        commands = self.root / "commands"
        commands.mkdir()
        gh = commands / "gh"
        gh.write_text('#!/bin/sh\ntouch "$UNEXPECTED_GITHUB_CALL"\nexit 1\n')
        gh.chmod(0o755)
        marker = self.root / "github-called"
        self.env.update(PATH=str(commands) + os.pathsep + self.env["PATH"],
                        UNEXPECTED_GITHUB_CALL=str(marker), GIT_CONFIG_COUNT="0")
        for key in list(self.env):
            if key.startswith(("GIT_AUTHOR_", "GIT_COMMITTER_")):
                del self.env[key]
        brain = self.root / "personal"
        self.command(COMMAND, "create", brain)
        self.check_commits(brain)
        self.command(COMMAND, "create", brain)
        self.command(COMMAND, "setup", brain)
        self.assertEqual(self.command("git", "remote", cwd=brain), "")
        self.assertEqual(self.command("git", "rev-list", "--count", "HEAD", cwd=brain).strip(), "2")
        self.assertIn("Corrected note", self.command("git", "show", "HEAD:note.md", cwd=brain))
        self.assertFalse(marker.exists())
        self.assertFalse((self.root / "gitconfig").exists())

    def test_reopen_requires_active_validation(self):
        brain = self.root / "brain"
        self.command(COMMAND, "create", brain)
        self.command("git", "config", "--local", "core.hooksPath", "missing-hooks", cwd=brain)
        error = self.command(COMMAND, "create", brain, success=False)
        self.assertIn("Perfect Doc", error)
        self.assertNotIn("is ready", error)

    def test_create_and_fresh_clone(self):
        source = self.root / "local brain"
        self.command("git", "config", "--global", "init.defaultBranch", "other")
        self.command(COMMAND, "create", source)
        self.assertEqual(self.command("git", "branch", "--show-current", cwd=source).strip(), "main")
        with (source / "perfect-doc.toml").open("a") as config:
            config.write("\n# Brain-specific rules\n")
        self.command("git", "add", "perfect-doc.toml", cwd=source)
        self.check_commits(source)
        clone = self.root / "cloud brain"
        self.command(COMMAND, "clone", source.as_uri(), clone)
        self.assertEqual((source / "perfect-doc.toml").read_bytes(),
                         (clone / "perfect-doc.toml").read_bytes())
        self.assertEqual(self.command("git", "status", "--porcelain", cwd=clone), "")
        (clone / "note.md").write_text("# Note\n\nPrevious note.\n")
        self.command("git", "commit", "-am", "Update note", cwd=clone)
        self.check_commits(clone)

    def test_shared_hook_still_runs(self):
        shared = self.root / "shared hooks"
        shared.mkdir()
        hook = shared / "pre-commit"
        original = '#!/bin/sh\ntest ! -f block-commit\n'
        hook.write_text(original)
        hook.chmod(0o755)
        self.command("git", "config", "--global", "core.hooksPath", shared)
        brain = self.root / "brain"
        self.command(COMMAND, "create", brain)
        marker = brain / "block-commit"
        marker.touch()
        self.command("git", "commit", "-m", "Blocked", cwd=brain, success=False)
        marker.unlink()
        self.check_commits(brain)
        self.assertEqual(hook.read_text(), original)

    def test_failed_clone_leaves_destination_empty(self):
        destination = self.root / "empty"
        destination.mkdir()
        self.command(COMMAND, "clone", self.root / "missing", destination, success=False)
        self.assertEqual(list(destination.iterdir()), [])

    def fake_github(self):
        remote = self.root / "remote.git"
        commands = self.root / "commands"
        commands.mkdir()
        gh = commands / "gh"
        gh.write_text("""#!/bin/sh
set -eu
test "$1" = api && test "$2" = --hostname && test "$3" = github.com
shift 3
case "$1" in
    user) echo '{"id":42,"login":"tester"}' ;;
    --paginate)
        test "$2" = 'user/repos?affiliation=owner&per_page=100'
        test "$3" = --jq
        test ! -f "$MOCK_ROOT/denied" || exit 1
        if test -d "$MOCK_ROOT/remote.git"; then cat "$MOCK_ROOT/metadata"; fi ;;
    --method)
        if test "$2" = PATCH; then
            test "$3" = repos/tester/syncretic-mind-brain
            git -C "$MOCK_ROOT/remote.git" symbolic-ref HEAD "refs/heads/${5#default_branch=}"
            exit
        fi
        test "$*" = '--method POST user/repos -f name=syncretic-mind-brain -F private=true -f description=Personal Syncretic Mind brain'
        test ! -d "$MOCK_ROOT/remote.git"
        git init -q --bare "$MOCK_ROOT/remote.git"
        cat "$MOCK_ROOT/metadata" ;;
    *) exit 1 ;;
esac
""")
        gh.chmod(0o755)
        self.env["PATH"] = str(commands) + os.pathsep + self.env["PATH"]
        self.env["MOCK_ROOT"] = str(self.root)
        metadata = self.root / "metadata"
        metadata.write_text(json.dumps({
            "owner": {"id": 42}, "private": True, "clone_url": remote.as_uri(),
            "full_name": "tester/syncretic-mind-brain"
        }) + "\n")
        return remote

    def test_github_create_reuse_and_discover(self):
        remote = self.fake_github()
        # A skill installer copies this directory without the toolkit checkout.
        installed = self.root / "installed skills" / "syncretic-setup"
        shutil.copytree(COMMAND.resolve().parents[1], installed)
        program = installed / "scripts/syncretic-mind"
        first = self.root / "first"
        second = self.root / "second"
        self.command(sys.executable, program, "setup", first)
        head = self.command("git", "rev-parse", "HEAD", cwd=first)
        self.assertEqual(head, self.command("git", "rev-parse", "HEAD", cwd=remote))
        self.assertTrue((first / "index.md").is_file())
        self.command(sys.executable, program, "setup", first)
        self.command(sys.executable, program, "setup", second)
        self.assertEqual(head, self.command("git", "rev-parse", "HEAD", cwd=second))
        self.check_commits(second)

    def test_discovery_error_prevents_creation(self):
        remote = self.fake_github()
        (self.root / "denied").touch()
        destination = self.root / "brain"
        self.command(COMMAND, "setup", destination, success=False)
        self.assertFalse(remote.exists())
        self.assertFalse(destination.exists())

    def test_ambiguous_and_public_brains_are_rejected(self):
        remote = self.fake_github()
        self.command("git", "init", "--bare", remote)
        metadata = self.root / "metadata"
        record = json.loads(metadata.read_text())
        destination = self.root / "brain"
        metadata.write_text(json.dumps({**record, "private": False}))
        self.assertIn("Expected a private brain", self.command(COMMAND, "setup", destination, success=False))
        metadata.write_text("\n".join(map(json.dumps, [record, {**record, "full_name": "tester/notes"}])))
        self.assertIn("Multiple brain repositories", self.command(COMMAND, "setup", destination, success=False))
        self.assertFalse(destination.exists())


    def test_enable_sync_preserves_history_in_a_fresh_cloud_checkout(self):
        remote = self.fake_github()
        brain = self.root / "local"
        self.command(COMMAND, "create", brain)
        self.command("git", "switch", "-c", "early", cwd=brain)
        error = self.command(COMMAND, "enable-sync", brain, success=False)
        self.assertIn("Open the brain on main", error)
        self.assertFalse(remote.exists())
        self.command("git", "switch", "main", cwd=brain)
        self.command("git", "tag", "-am", "Start of brain", "first-note", cwd=brain)
        self.check_commits(brain)
        before = self.command("git", "log", "--format=%H", cwd=brain)
        self.command(COMMAND, "enable-sync", brain)
        self.command(COMMAND, "enable-sync", brain)
        self.assertEqual(self.command("git", "remote", cwd=brain).strip(), "origin")
        self.assertEqual(self.command("git", "rev-parse", "@{upstream}", cwd=brain),
                         self.command("git", "rev-parse", "HEAD", cwd=brain))
        cloud = self.root / "cloud"
        self.command(COMMAND, "setup", cloud)
        self.assertEqual(before, self.command("git", "log", "--format=%H", cwd=cloud))
        self.assertEqual(
            self.command("git", "for-each-ref", "--format=%(refname)", cwd=remote).splitlines(),
            ["refs/heads/main"],
        )
        self.assertTrue((cloud / "note.md").is_file())

    def test_enable_sync_leaves_existing_different_brain_untouched(self):
        remote = self.fake_github()
        other = self.root / "other"
        self.command(COMMAND, "setup", other)
        before = self.command("git", "show-ref", cwd=remote)
        brain = self.root / "local"
        self.command(COMMAND, "create", brain)
        self.check_commits(brain)
        error = self.command(COMMAND, "enable-sync", brain, success=False)
        self.assertIn("different history", error)
        self.assertEqual(self.command("git", "remote", cwd=brain), "")
        self.assertEqual(before, self.command("git", "show-ref", cwd=remote))

    def test_project_brain_uses_nearest_binding_and_fails_if_missing(self):
        outer = self.root / "project"
        inner = outer / "nested"
        outer_brain = self.root / "outer brain"
        inner_brain = self.root / "inner brain"
        self.command("git", "init", outer)
        self.command("git", "init", inner)
        self.command(COMMAND, "create", outer_brain)
        self.command(COMMAND, "create", inner_brain)
        self.command(COMMAND, "bind", outer, outer_brain)
        self.assertEqual(Path(self.command(COMMAND, "resolve", inner).strip()),
                         outer_brain.resolve())
        self.command(COMMAND, "bind", inner, inner_brain)
        self.assertEqual(Path(self.command(COMMAND, "resolve", cwd=inner).strip()),
                         inner_brain.resolve())
        worktree = self.root / "worktree"
        self.command("git", "commit", "--allow-empty", "-m", "Initial project commit", cwd=outer)
        self.command("git", "worktree", "add", "--detach", worktree, cwd=outer)
        self.assertEqual(Path(self.command(COMMAND, "resolve", worktree).strip()),
                         outer_brain.resolve())
        inner_brain.rename(self.root / "moved brain")
        error = self.command(COMMAND, "resolve", inner, success=False)
        self.assertIn("Brain checkout is unavailable", error)
        self.assertIn(str(inner_brain.resolve()), error)

    def test_unbound_project_uses_personal_brain(self):
        import runpy

        resolve_brain = runpy.run_path(str(COMMAND))["resolve_brain"]
        personal = self.root / "personal"
        project = self.root / "unbound"
        self.command(COMMAND, "create", personal)
        self.command("git", "init", project)
        self.assertEqual(resolve_brain(project, personal), personal)

    def test_dream_checkpoint_tracks_successful_reviews(self):
        review = COMMAND.parent.parent / "skills/syncretic-dream/scripts/review.py"
        brain = self.root / "dream brain"
        self.command(COMMAND, "create", brain)
        run = [sys.executable, review, brain]
        initial = json.loads(self.command(*run))
        self.assertTrue(initial["full"])
        self.assertIn("index.md", initial["paths"])
        self.command(*run, "--complete", initial["head"])
        self.assertEqual(json.loads(self.command(*run))["paths"], [])
        self.check_commits(brain)
        self.command(*run, "--complete", initial["head"], success=False)
        delta = json.loads(self.command(*run))
        self.assertEqual(delta["paths"], ["note.md"])
        self.assertEqual(delta["previous"], initial["head"])
        (brain / "note.md").write_text("# Pending edit\n")
        self.command(*run, "--complete", delta["head"], success=False)
        self.assertEqual((brain / "note.md").read_text(), "# Pending edit\n")
