"""Check the formatting of staged Python and Rust files, without changing them.

This checks what will be committed, which can differ from the files on disk.
"""

import subprocess
import sys
import tomllib
from pathlib import Path


def git(*args):
    return subprocess.run(["git", *args], check=True, stdout=subprocess.PIPE).stdout


def formatter(name, edition):
    """Return the command that checks a file's contents from stdin, if any."""
    if name.endswith((".py", ".pyi", ".ipynb")):
        # Ruff ignores ruff.toml's excludes for a file it is given directly,
        # unless told to apply them.
        return [
            "ruff",
            "format",
            "--check",
            "--quiet",
            "--force-exclude",
            "--stdin-filename",
            name,
            "-",
        ]
    if name.endswith(".rs"):
        return ["rustfmt", "--check", "--edition", edition]
    return None


def main():
    # Git runs hooks from the top of the worktree, where project.toml is.
    package = tomllib.loads(Path("project.toml").read_text(encoding="utf-8"))["package"]
    manifest = tomllib.loads(Path(package, "Cargo.toml").read_text(encoding="utf-8"))
    edition = manifest["package"]["edition"]
    staged = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z")

    failed = False
    for name in staged.decode().split("\0"):
        command = formatter(name, edition)
        if command is None:
            continue
        try:
            result = subprocess.run(
                command,
                input=git("show", f":{name}"),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
        except FileNotFoundError:
            sys.exit(f"pre-commit: {command[0]} isn't installed in the project's env")
        if result.returncode:
            failed = True
            print(f"pre-commit: {name} failed {command[0]}", file=sys.stderr)
            sys.stderr.write(result.stderr.decode(errors="replace"))

    if failed:
        sys.exit("Run `fab format_code`, then stage the changes and commit again.")


if __name__ == "__main__":
    main()
