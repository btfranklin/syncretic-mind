"""Select the review scope and record successful reviews in local Git metadata."""

import argparse
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brain", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--full", action="store_true")
    mode.add_argument("--complete", metavar="REVIEWED_COMMIT")
    args = parser.parse_args()
    root = args.brain.resolve()
    if not (root / ".git").exists() or not (root / "perfect-doc.toml").is_file():
        parser.error("Select an existing brain checkout.")

    def git(*arguments):
        return subprocess.check_output(["git", "-C", root, *arguments], text=True).rstrip("\n")

    if git("status", "--porcelain"):
        parser.error("The brain has pending edits. Resume after the checkout is clean.")
    branch = git("symbolic-ref", "HEAD")
    checkpoint = "refs/syncretic-mind/dream/" + branch[len("refs/heads/"):]
    previous = git("for-each-ref", "--format=%(objectname)", checkpoint)
    head = git("rev-parse", "HEAD")
    if args.complete:
        if args.complete != head:
            parser.error("The branch changed during review. Review the new commits first.")
        if git("remote") and git("rev-parse", "@{upstream}") != head:
            parser.error("Confirm synchronization before completing the review.")
        if previous != head:
            git("update-ref", checkpoint, head, previous)
        return

    full = args.full or not previous or bool(git("rev-list", "-1", head + ".." + previous))
    if full:
        files = git("ls-tree", "-rz", "--name-only", head)
    else:
        files = git("diff", "--name-only", "--no-renames", "-z", previous, head)
    print(json.dumps({"branch": branch, "head": head, "previous": previous,
                      "full": full, "paths": files.split("\0")[:-1]}))


if __name__ == "__main__":
    main()
