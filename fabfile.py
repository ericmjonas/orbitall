"""OrbitAll project tasks. Run `fab --list` to see them.

Worktrees are optional. Each is on a branch with the same name and gets its own
conda env, orbitall-<slug>, so worktrees never share installed packages or a
build of `orbitall`.
"""

import json
import os
import re
from pathlib import Path
from shlex import quote

from fabric.api import abort, hide, lcd, local, task

# Use the package cooldowns, and drop settings that would share builds or code
# between worktrees. Every command below gets these changes.
os.environ.update(MAMBA_EXCLUDE_NEWER="14d", PIP_UPLOADED_PRIOR_TO="P14D")
for name in (
    "CARGO_TARGET_DIR",
    "CARGO_BUILD_TARGET_DIR",
    "PYTHONPATH",
    "PYTHONHOME",
    "VIRTUAL_ENV",
):
    os.environ.pop(name, None)

HERE = Path(__file__).resolve().parent

# The main checkout, even when fab runs from another worktree.
with hide("running"), lcd(str(HERE)):
    MAIN = Path(
        local("git rev-parse --path-format=absolute --git-common-dir", capture=True)
    ).parent

# Where this project's worktrees go: next to the main checkout, in
# orbitall-worktrees/ if its folder is called orbitall.
WORKTREE_DIR = MAIN.parent / f"{MAIN.name}-worktrees"

BASE_BRANCH = "main"
MICROMAMBA = quote(os.environ.get("MAMBA_EXE") or "micromamba")

# Git-ignored files that worktree_remove may delete, because they can be rebuilt.
REBUILDABLE = re.compile(
    r"orbitall/target/|orbitall/pysrc/orbitall/native\.[^/]+\.(so|pyd)"
    r"|log/(_site|\.quarto)/|docs/dftiaw2/build/"
    r"|(.+/)?(__pycache__|\.pytest_cache|\.ruff_cache)/.*|(.+/)?\.DS_Store"
)


def worktree_path(slug):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        abort(f"bad slug {slug!r}: use lowercase letters, numbers and single hyphens")
    if slug == BASE_BRANCH:
        abort(f"{BASE_BRANCH} can't be used as a slug")
    return Path(WORKTREE_DIR).expanduser().resolve() / slug


def find_worktrees():
    """Return {path: branch} for every worktree. The branch is None if detached."""
    with hide("running"), lcd(str(MAIN)):
        records = local("git worktree list --porcelain -z", capture=True).split("\0\0")
    found = {}
    for record in records:
        fields = dict(line.partition(" ")[::2] for line in record.split("\0") if line)
        if "worktree" in fields:
            branch = fields.get("branch")
            found[Path(fields["worktree"]).resolve()] = branch and branch.removeprefix(
                "refs/heads/"
            )
    return found


def worktree_env(slug):
    """Return the name and path of a worktree's conda env."""
    name = f"{MAIN.name}-{slug}"
    with hide("running"):
        info = json.loads(local(f"{MICROMAMBA} info --json", capture=True))
    return name, Path(info["envs directories"][0]) / name


def env_record(path):
    """Return the file that records which env worktree_create made for a worktree.

    It's in the worktree's private Git folder, so Git deletes it with the worktree.
    """
    with hide("running"), lcd(str(path)):
        return (
            Path(local("git rev-parse --absolute-git-dir", capture=True)) / "conda-env"
        )


def recorded_env(path):
    record = env_record(path)
    return Path(record.read_text().strip()) if record.exists() else None


def uncommitted(path):
    with hide("running"), lcd(str(path)):
        status = local("git status --porcelain -z --untracked-files=all", capture=True)
    return [entry for entry in status.split("\0") if entry]


def check_micromamba():
    """Older versions silently ignore the cooldown (see SECURITY.md)."""
    with hide("running"):
        version = local(f"{MICROMAMBA} --version", capture=True)
    if tuple(int(part) for part in re.findall(r"\d+", version)[:2]) < (2, 10):
        abort(f"micromamba {version} ignores the package cooldown; use 2.10.0 or newer")


@task
def worktree_create(slug):
    """Create a worktree with its own conda env, or finish setting one up."""
    check_micromamba()
    path, branch = worktree_path(slug), slug
    env_name, env_path = worktree_env(slug)
    worktrees = find_worktrees()
    if path in worktrees:
        if not path.is_dir():
            abort(
                f"{path} is missing, but Git still lists it; check `git worktree list`"
            )
        if worktrees[path] != branch:
            abort(f"{path} is on {worktrees[path] or 'a detached HEAD'}, not {branch}")
    elif path.exists():
        abort(f"{path} already exists and isn't one of this repo's worktrees")

    # Never overwrite an env that wasn't made for this worktree.
    if env_path.exists() and not (path in worktrees and recorded_env(path) == env_path):
        abort(
            f"the env {env_name} already exists and wasn't made for this worktree: {env_path}"
        )

    if path not in worktrees:
        path.parent.mkdir(parents=True, exist_ok=True)
        with lcd(str(MAIN)):
            if local(f"git branch --list {branch}", capture=True):
                local(f"git worktree add {quote(str(path))} {branch}")
            else:
                local(
                    f"git worktree add --no-track -b {branch} {quote(str(path))} refs/heads/{BASE_BRANCH}"
                )

    env = quote(str(env_path))
    finished = env_path / ".setup-complete"
    with lcd(str(path)):
        if not finished.exists():
            # Record the env first, so that if setup is interrupted, the next
            # run knows it can replace it.
            env_record(path).write_text(f"{env_path}\n")
            local(f"{MICROMAMBA} create -y -p {env} -f environment.yml")
            finished.touch()
        with lcd("orbitall"):
            local(f"{MICROMAMBA} run -p {env} maturin develop --locked")
        show = "import orbitall, orbitall.native as n; print(orbitall.__file__, n.__file__, sep=chr(10))"
        loaded = local(
            f"{MICROMAMBA} run -p {env} python -c {quote(show)}", capture=True
        )
    for name in loaded.splitlines():
        if not Path(name).resolve().is_relative_to(path):
            abort(f"`orbitall` was loaded from outside this worktree: {name}")

    print(f"\nReady: {path} (branch {branch})")
    print(
        f"From that folder, run commands with: micromamba run -n {env_name} <command>"
    )


@task
def worktree_list():
    """Show each worktree's branch, uncommitted changes and env."""
    for path, branch in find_worktrees().items():
        if not path.is_dir():
            print(f"{path}\n    missing")
            continue
        if path == MAIN:
            env = "main checkout"
        else:
            env_path = recorded_env(path)
            ready = env_path and (env_path / ".setup-complete").exists()
            env = f"env {env_path.name} ready" if ready else "env not ready"
        print(
            f"{path}\n    {branch or 'detached HEAD'}, {len(uncommitted(path))} uncommitted, {env}"
        )


@task
def worktree_remove(slug):
    """Remove a worktree and its env, but keep its branch. Refuses to lose work."""
    path, branch = worktree_path(slug), slug
    worktrees = find_worktrees()
    if path == MAIN or path not in worktrees or not path.is_dir():
        abort(f"{path} isn't a worktree that can be removed")
    if worktrees[path] != branch:
        abort(f"{path} is on {worktrees[path] or 'a detached HEAD'}, not {branch}")
    if HERE == path or Path.cwd().resolve().is_relative_to(path):
        abort("run this from the main checkout or another worktree")

    changes = uncommitted(path)
    if changes:
        abort("commit or move this work first:\n  " + "\n  ".join(changes))
    with hide("running"), lcd(str(path)):
        ignored = local(
            "git ls-files --others --ignored --exclude-standard --directory -z",
            capture=True,
        )
    keep = [
        name for name in ignored.split("\0") if name and not REBUILDABLE.fullmatch(name)
    ]
    if keep:
        abort(
            "Git ignores these files, so removing the worktree would delete them. "
            "Move what you need and delete the rest:\n  " + "\n  ".join(keep)
        )

    # Only delete the env that worktree_create made for this worktree. Do it
    # first: the record goes with the worktree, so this way a retry still works.
    env_path = recorded_env(path)
    if env_path and env_path.exists():
        if env_path != worktree_env(slug)[1]:
            abort(
                f"this worktree's env isn't where it should be, so check it first: {env_path}"
            )
        local(f"{MICROMAMBA} env remove -y -p {quote(str(env_path))}")
        if env_path.exists():
            abort(f"couldn't fully remove the env: {env_path}")

    with lcd(str(MAIN)):
        # Without --force, Git also refuses if there are uncommitted changes.
        local(f"git worktree remove {quote(str(path))}")
        ahead = local(
            f"git rev-list --count refs/heads/{BASE_BRANCH}..refs/heads/{branch}",
            capture=True,
        )
    print(
        f"\nRemoved {path}. Kept branch {branch}, which has {ahead} commit(s) not in {BASE_BRANCH}."
    )


@task
def format_code():
    """Format all Python and Rust code."""
    with lcd(str(HERE)):
        local("ruff format .")
        with lcd("orbitall"):
            local("cargo fmt")


@task
def hooks_install():
    """Turn on the formatting check for every commit, in all worktrees."""
    # Git looks for this relative path in whichever worktree you commit from.
    with lcd(str(HERE)):
        local("git config core.hooksPath .githooks")


@task
def book_build():
    """Build the whole LaTeX book: docs/dftiaw2/build/main.pdf."""
    with lcd(str(HERE / "docs/dftiaw2")):
        local("latexmk")


@task
def book_chapter(name):
    """Build one chapter of the book: docs/dftiaw2/build/chapter-<name>.pdf."""
    book = HERE / "docs/dftiaw2"
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        abort(f"bad name {name!r}: use lowercase letters, numbers and single hyphens")
    if not (book / f"chapters/{name}.tex").is_file():
        abort(f"there's no chapter at {book / f'chapters/{name}.tex'}")
    pretex = quote(rf"\def\onlychapter{{{name}}}")
    with lcd(str(book)):
        local(f"latexmk -jobname=chapter-{name} -usepretex={pretex} chapter.tex")


@task
def log_build():
    """Build the Quarto log. Its home page is log/_site/index.html."""
    with lcd(str(HERE)):
        local("quarto render log")


@task
def log_preview():
    """Open a live preview of the Quarto log. Press Ctrl-C to stop."""
    with lcd(str(HERE)):
        local("quarto preview log")
