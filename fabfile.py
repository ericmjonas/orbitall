"""OrbitAll project tasks. Run `fab --list` to see them.

Worktrees are optional. Each is on a branch with the same name and gets its own
conda env, <main>-<slug>, so worktrees never share installed packages or a
build of the package. <main> is the main checkout's folder name, so two
checkouts of the project never share envs either.
"""

import getpass
import hashlib
import json
import os
import re
import shutil
import subprocess
import tomllib
from pathlib import Path
from shlex import quote

from fabric.api import abort, hide, lcd, local, settings, task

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

# Slugs name worktrees, workcontainers and their branches.
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")

# The project's names, from project.toml. PROJECT names the main env, and starts
# the names of workcontainers' folders, image, containers and labels. PACKAGE is
# the Rust/Python package's folder and import name. They go into shell commands
# and Python code, so check them first.
NAMES = tomllib.loads((HERE / "project.toml").read_text(encoding="utf-8"))
PROJECT, PACKAGE = NAMES["name"], NAMES["package"]
if not SLUG.fullmatch(PROJECT):
    abort(
        f"project.toml: bad name {PROJECT!r}; use lowercase letters, numbers and "
        "single hyphens"
    )
if not (PACKAGE.isidentifier() and PACKAGE.isascii()):
    abort(f"project.toml: bad package {PACKAGE!r}; it must be a valid Python name")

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
    rf"{PACKAGE}/target/|{PACKAGE}/pysrc/{PACKAGE}/native\.[^/]+\.(so|pyd)"
    r"|log/(_site|\.quarto)/|docs/dftiaw2/build/|\.wrangler/"
    r"|(.+/)?[^/]+\.egg-info/.*"
    r"|(.+/)?(__pycache__|\.pytest_cache|\.ruff_cache)/.*|(.+/)?\.DS_Store"
)


# Python code that prints where the package and its Rust module were loaded from.
SHOW_PACKAGE = (
    f"import {PACKAGE}, {PACKAGE}.native as n; "
    f"print({PACKAGE}.__file__, n.__file__, sep=chr(10))"
)


def check_slug(slug):
    if not SLUG.fullmatch(slug):
        abort(f"bad slug {slug!r}: use lowercase letters, numbers and single hyphens")
    if slug == BASE_BRANCH:
        abort(f"{BASE_BRANCH} can't be used as a slug")


def worktree_path(slug):
    check_slug(slug)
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


def check_nothing_lost(path, kind):
    """Abort if deleting the checkout at path would lose uncommitted work or
    files that Git ignores and that can't be rebuilt."""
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
            f"Git ignores these files, so removing the {kind} would delete them. "
            "Move what you need and delete the rest:\n  " + "\n  ".join(keep)
        )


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
        with lcd(PACKAGE):
            local(f"{MICROMAMBA} run -p {env} maturin develop --locked")
        show = SHOW_PACKAGE
        loaded = local(
            f"{MICROMAMBA} run -p {env} python -c {quote(show)}", capture=True
        )
    for name in loaded.splitlines():
        if not Path(name).resolve().is_relative_to(path):
            abort(f"`{PACKAGE}` was loaded from outside this worktree: {name}")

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

    check_nothing_lost(path, "worktree")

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


# Workcontainers are like worktrees, but each is a full clone of the repo, with
# its own Git data, used inside its own Docker container. Agents in one can't
# damage the main repo or other workcontainers.
#
# Each folder in WORKCONTAINER_DIR holds one: the clone, orbitall/, and the
# clone's own worktrees, in orbitall-worktrees/. The container's user is you,
# with the same home folder path, and it mounts those two folders in that home
# folder: ~/orbitall and ~/orbitall-worktrees. Git uses relative paths for the
# clone's worktrees, so they work both inside and out. The container also
# mounts the main checkout read-only at MAIN_MOUNT, and its Git config sends the
# clone's origin there, so `git fetch origin` works inside.
WORKCONTAINER_DIR = Path(f"~/{PROJECT}-workcontainers")
WORKCONTAINER_IMAGE = f"{PROJECT}-workcontainer"
DOCKERFILE = "workcontainer/Dockerfile"
MAIN_MOUNT = f"/mnt/{PROJECT}-main"

# Docker labels: the recipe an image was built from (see image_recipe), and the
# slug of a workcontainer's container.
RECIPE_LABEL = f"{PROJECT}.recipe"
SLUG_LABEL = f"{PROJECT}.workcontainer"

# The clone's folder name. Inside the container, fab names the clone's own
# worktrees and envs after it, as orbitall-<slug>.
CLONE_NAME = PROJECT
CONTAINER_HOME = Path.home()
CONTAINER_CLONE = CONTAINER_HOME / CLONE_NAME

# Keys that workcontainer_shell and workcontainer_claude pass into the container,
# if they're set in your terminal. They're only set for that session.
PASSED_ENV = (
    "CLAUDE_CODE_OAUTH_TOKEN",
    "ANTHROPIC_API_KEY",
    "OPENAI_API_KEY",
    "GEMINI_API_KEY",
    "ZOTERO_API_KEY",
    "ZOTERO_LIBRARY",
)

# A Claude Code token from `claude setup-token`, which logs Claude Code in inside
# workcontainers. fab workcontainer_claude_token saves it here, and copies it
# into each container's home folder, outside the clone. The image's .bashrc
# reads it from there.
CLAUDE_TOKEN_FILE = Path(f"~/.config/{PROJECT}/claude-token").expanduser()
CONTAINER_TOKEN_FILE = CONTAINER_HOME / ".claude-token"

# Your Claude Code settings, which workcontainer_create copies into the container.
CLAUDE_SETTINGS = Path("~/.claude/settings.json").expanduser()


def workcontainer_paths(slug):
    """Return a workcontainer's folder, which its container mounts, and the clone
    inside it."""
    check_slug(slug)
    folder = Path(WORKCONTAINER_DIR).expanduser().resolve() / slug
    return folder, folder / CLONE_NAME


def container_name(slug):
    return f"{PROJECT}-wc-{slug}"


def quiet(command, path=None):
    """Run a command and return its output, or None if it fails."""
    with hide("everything"), settings(warn_only=True), lcd(str(path or HERE)):
        result = local(command, capture=True)
    return None if result.failed else result


def container_status(slug):
    """Return the container's status, such as running or exited, or None."""
    return quiet(
        "docker container inspect -f '{{.State.Status}}' " + container_name(slug)
    )


def image_recipe():
    """Return a hash of what the image is built from, to tell when it's outdated."""
    digest = hashlib.sha256(PROJECT.encode())  # the env's name
    for name in (DOCKERFILE, "environment.yml"):
        digest.update((HERE / name).read_bytes())
    return digest.hexdigest()[:16]


def built_recipe(kind, name):
    """Return the recipe an image or container was built from, or None."""
    labels = "'{{index .Config.Labels \"" + RECIPE_LABEL + "\"}}'"
    return quiet(f"docker {kind} inspect -f {labels} {quote(name)}")


def check_docker():
    if quiet("docker version") is None:
        abort("can't run docker; check that it's installed and running")
    if os.getuid() == 0:
        abort("run this as yourself, not as root")
    # Older Git can't read a repo whose worktrees use relative paths.
    version = quiet("git --version") or ""
    if tuple(int(part) for part in re.findall(r"\d+", version)[:2]) < (2, 48):
        abort(f"workcontainers need Git 2.48 or newer; this is {version}")


def check_saved(clone, slug):
    """Abort if removing the clone would lose work, including branches whose
    commits aren't in the main repo."""
    check_nothing_lost(clone, "workcontainer")
    worktrees = quiet("git worktree list --porcelain", clone).count("\nworktree ")
    if worktrees:
        abort(
            f"the clone has {worktrees} worktree(s) of its own; remove them first, "
            "inside the container"
        )
    if quiet("git stash list", clone):
        abort(f"the clone has stashed changes; check `git stash list` in {clone}")

    # Every ref made in the clone, such as branches, tags and notes, with the
    # commit it points to. Its remote branches are copies of the main repo's, and
    # stashes are checked above.
    commit = "%(if)%(*objectname)%(then)%(*objectname)%(else)%(objectname)%(end)"
    refs = quiet(f"git for-each-ref --format={quote(f'{commit} %(refname)')}", clone)
    tips = [
        line.split(" ", 1)
        for line in refs.splitlines()
        if not line.split(" ", 1)[1].startswith(("refs/remotes/", "refs/stash"))
    ]
    tips = [
        [commit, ref.removeprefix("refs/heads/").removeprefix("refs/")]
        for commit, ref in tips
    ]
    tips.append([quiet("git rev-parse HEAD", clone), "HEAD"])
    # A commit is saved if some branch, tag or remote branch in the main repo has it.
    unsaved = [
        ref
        for commit, ref in tips
        if not quiet(f"git for-each-ref --count=1 --contains {commit}", MAIN)
    ]
    if unsaved:
        abort(
            "these have commits that aren't in the main repo: "
            + ", ".join(unsaved)
            + f"\nTo keep branch {slug}, run `fab workcontainer_fetch:{slug}`. "
            "Copy other work out of the clone first."
        )


def workcontainer_slugs():
    """Return the slugs of all workcontainers, from their folders and containers."""
    root = Path(WORKCONTAINER_DIR).expanduser().resolve()
    folders = root.iterdir() if root.is_dir() else []
    slugs = {path.name for path in folders if SLUG.fullmatch(path.name)}
    labels = "'{{.Label \"" + SLUG_LABEL + "\"}}'"
    found = quiet(f"docker ps -a --filter label={SLUG_LABEL} --format {labels}")
    slugs.update((found or "").split())
    return sorted(slugs)


def copy_claude_token(slug):
    """Copy the Claude Code token into a workcontainer, if there is one."""
    if not CLAUDE_TOKEN_FILE.is_file():
        return
    if CLAUDE_TOKEN_FILE.stat().st_mode & 0o077:
        abort(f"others can read {CLAUDE_TOKEN_FILE}; run `chmod 600` on it")
    # -a keeps it yours, and private; the container's user has your user ID.
    target = quote(f"{container_name(slug)}:{CONTAINER_TOKEN_FILE}")
    local(f"docker cp -a {quote(str(CLAUDE_TOKEN_FILE))} {target}")


# Credentials from project.toml, which workcontainer_credentials writes into a
# container: CONTAINER_CREDENTIALS sets the environment variables, and files that
# are copied whole go in CONTAINER_CREDENTIAL_FILES. Both are readable only by you.
CREDENTIALS = NAMES.get("credentials", {})

# Folders on the host that new workcontainers mount read-only, from project.toml.
READ_ONLY_MOUNTS = NAMES.get("workcontainers", {}).get("read_only", {})

# The size of /dev/shm in new workcontainers, from project.toml.
SHM_SIZE = str(NAMES.get("workcontainers", {}).get("shm_size", "64m"))
if not re.fullmatch(r"[0-9]+[bkmg]?", SHM_SIZE):
    abort(f"project.toml: bad shm_size {SHM_SIZE!r}; use a size such as 8g")
CONTAINER_CREDENTIALS = CONTAINER_HOME / "credentials.sh"
CONTAINER_CREDENTIAL_FILES = CONTAINER_HOME / ".credentials"
LOAD_CREDENTIALS = "[ -r ~/credentials.sh ] && . ~/credentials.sh"
ENV_VAR = re.compile(r"[A-Z_][A-Z0-9_]*")
# A shell line that sets a variable, such as `export NAME="value"`.
SHELL_ASSIGNMENT = re.compile(
    r"(?:export\s+)?[A-Za-z_][A-Za-z0-9_]*=(?P<quote>[\"']?)(?P<value>[^\s\"']*)(?P=quote)"
)


def expand_path(raw, where):
    """Return a path from project.toml, with ~ and $USER expanded."""
    path = Path(os.path.expandvars(os.path.expanduser(raw)))
    if "$" in str(path):
        abort(f"project.toml: {where}: can't expand {raw!r}")
    return path


def read_only_mounts():
    """Return the -v options for the folders in project.toml that new
    workcontainers mount read-only. Folders that don't exist here are skipped."""
    options = []
    for raw, inside in READ_ONLY_MOUNTS.items():
        host = expand_path(raw, "workcontainers.read_only")
        if not inside.startswith("/") or ":" in inside or ":" in str(host):
            abort(
                f"project.toml: workcontainers.read_only: bad mount {raw!r} = {inside!r}"
            )
        if not host.is_dir():
            print(f"Warning: not mounting {host}, since it isn't a folder here")
            continue
        options.append(f"-v {quote(f'{host.resolve()}:{inside}:ro')}")
    return " ".join(options)


def credentials_script(only=None):
    """Return the text of ~/credentials.sh, the names it sets, and the files to
    copy in, as {path in the container: path here}. With only, a list of names,
    use just those credentials."""
    header = (
        "# Written by `fab workcontainer_credentials`. Secrets: don't print or share."
    )
    lines = [header]
    names, copies = [], {}
    unknown = sorted(set(only or []) - set(CREDENTIALS))
    if unknown:
        abort(f"project.toml has no credentials called {', '.join(unknown)}")
    for name, spec in CREDENTIALS.items():
        if only is not None and name not in only:
            continue
        exports = spec.get("export", [])
        bad = [var for var in [name, *exports] if not ENV_VAR.fullmatch(var)]
        if bad or not exports or not isinstance(spec.get("file"), str):
            abort(f"project.toml: credentials.{name} needs a file and export names")
        path = expand_path(spec["file"], f"credentials.{name}")
        if not path.is_file():
            print(f"Warning: skipping {name}, since there's no {path}")
            continue
        if path.stat().st_mode & 0o077:
            abort(f"others can read {path}; run `chmod 600` on it")
        if spec.get("copy"):
            target = CONTAINER_CREDENTIAL_FILES / path.name
            copies[target] = path
            value = str(target)
        else:
            # The file can hold just the key, or a shell line that sets it, such
            # as `export NAME="key"`: then use the key from it. Blank lines and
            # lines starting with # are skipped.
            text = path.read_text(encoding="utf-8").splitlines()
            kept = [
                s.strip() for s in text if s.strip() and not s.lstrip().startswith("#")
            ]
            value = "\n".join(kept)
            line = SHELL_ASSIGNMENT.fullmatch(value)
            if line:
                value = line["value"]
            # Keys never have spaces or quotes.
            if not value or re.search(r"[\s'\"]", value):
                abort(
                    f"{path} should hold just the key, or one line such as "
                    '`export NAME="key"`. For a file such as JSON, set copy = true.'
                )
        lines += [f"export {var}={quote(value)}" for var in exports]
        names.append(name)
    return "\n".join(lines) + "\n", names, copies


def write_in_container(slug, path, data):
    """Write data to a file in the container that only you can read. It goes
    straight in, not through a file or a command line here."""
    target = quote(str(path))
    script = (
        f"umask 077 && mkdir -p {quote(str(path.parent))} && "
        f"cat > {target}.new && mv {target}.new {target}"
    )
    command = ["docker", "exec", "-i", container_name(slug), "sh", "-c", script]
    subprocess.run(command, input=data, check=True)


def start_container(slug):
    status = container_status(slug)
    if status is None:
        abort(f"there's no container for {slug}; run `fab workcontainer_create:{slug}`")
    if status != "running":
        local(f"docker start {container_name(slug)}")


def exec_command(slug, command, pass_env=True):
    """Return the docker command that runs a command in a workcontainer's clone,
    in a terminal. With pass_env, it passes in the keys in PASSED_ENV that are set
    here, by name, so their values come from the environment it runs in."""
    names = PASSED_ENV if pass_env else ()
    passed = "".join(f" -e {name}" for name in names if name in os.environ)
    workdir = quote(str(CONTAINER_CLONE))
    return f"docker exec -it -w {workdir}{passed} {container_name(slug)} {command}"


def run_in_container(slug, command):
    start_container(slug)
    local(exec_command(slug, command))


def open_tmux_window(slug):
    """Open a tmux window called <slug> with a shell in the workcontainer, if fab
    is running in tmux and there isn't one already."""
    if not os.environ.get("TMUX"):
        return
    if slug in (quiet("tmux list-windows -F '#W'") or "").splitlines():
        print(f"There's already a tmux window called {slug}.")
        return
    # -d opens it without switching to it. tmux runs the command in its own
    # environment, not this one, so keys aren't passed in; the shell gets Claude
    # Code's token from ~/.claude-token.
    clone = workcontainer_paths(slug)[1]
    local(
        f"tmux new-window -d -n {slug} -c {quote(str(clone))} "
        f"{quote(exec_command(slug, 'bash', pass_env=False))}"
    )


@task
def workcontainer_image():
    """Build the image for new workcontainers. Existing ones keep theirs."""
    check_docker()
    build_args = (
        f"--build-arg ENV_NAME={PROJECT} "
        f"--build-arg USER_NAME={quote(getpass.getuser())} "
        f"--build-arg HOME_DIR={quote(str(CONTAINER_HOME))} "
        f"--build-arg USER_ID={os.getuid()} --build-arg GROUP_ID={os.getgid()} "
        f"--label {RECIPE_LABEL}={image_recipe()}"
    )
    with lcd(str(HERE)):
        local(f"docker build -t {WORKCONTAINER_IMAGE} -f {DOCKERFILE} {build_args} .")


@task
def workcontainer_create(slug):
    """Create a workcontainer on branch <slug>, or finish setting one up."""
    check_docker()
    folder, clone = workcontainer_paths(slug)
    name = container_name(slug)

    if not clone.exists():
        if folder.exists() and any(folder.iterdir()):
            abort(f"{folder} already exists and doesn't have a clone in it")
        folder.mkdir(parents=True, exist_ok=True)
        # Without --no-hardlinks, the clone would share files with the main repo.
        local(
            f"git clone --no-hardlinks --branch {BASE_BRANCH} "
            f"{quote(str(MAIN))} {quote(str(clone))}"
        )
    elif not (clone / ".git").is_dir():
        abort(f"{clone} isn't a clone of the repo")

    branch = quiet("git branch --show-current", clone)
    if branch != slug:
        # Only a new clone, still on main, is switched to the branch.
        if branch != BASE_BRANCH or quiet(f"git branch --list {slug}", clone):
            abort(f"{clone} is on {branch or 'a detached HEAD'}, not {slug}")
        if uncommitted(clone):
            abort(f"{clone} has uncommitted changes on {BASE_BRANCH}; check it first")
        with lcd(str(clone)):
            if quiet(f"git branch --remotes --list origin/{slug}", clone):
                local(f"git switch {slug}")  # the main repo's branch
            else:
                local(f"git switch --no-track -c {slug}")

    install_hooks(clone)
    with lcd(str(clone)):
        local("git config worktree.useRelativePaths true")

    status = container_status(slug)
    # Build the image if it's missing or older than environment.yml or the
    # Dockerfile, so that new containers get the current env.
    if status is None and built_recipe("image", WORKCONTAINER_IMAGE) != image_recipe():
        workcontainer_image()
    if status is None:
        worktrees = folder / f"{CLONE_NAME}-worktrees"
        worktrees.mkdir(exist_ok=True)
        mounts = (
            f"-v {quote(f'{clone}:{CONTAINER_CLONE}')} "
            f"-v {quote(f'{worktrees}:{CONTAINER_HOME / worktrees.name}')} "
            f"-v {quote(f'{MAIN}:{MAIN_MOUNT}:ro')} {read_only_mounts()} "
            f"-w {quote(str(CONTAINER_CLONE))}"
        )
        labels = (
            f"--label {SLUG_LABEL}={slug} --label {quote(f'{PROJECT}.main={MAIN}')}"
        )
        local(
            f"docker run -d --init --shm-size {SHM_SIZE} --name {name} "
            f"--hostname {slug} {labels} "
            f"-e WORKCONTAINER={slug} {mounts} {WORKCONTAINER_IMAGE}"
        )
    elif status != "running":
        local(f"docker start {name}")

    # The container can't see your Git config, so copy what commits need into its
    # own global config. It then covers the clone, its worktrees and other repos.
    # Also send the clone's origin, the main checkout, to where it's mounted.
    origin = quote(f"url.{MAIN_MOUNT}.insteadOf")
    local(f"docker exec {name} git config --global {origin} {quote(str(MAIN))}")
    for key in ("user.name", "user.email"):
        value = quiet(f"git config {key}", MAIN)
        if value:
            local(f"docker exec {name} git config --global {key} {quote(value)}")
        else:
            print(
                f"\nWarning: Git's {key} isn't set, so commits in the container will "
                f"fail. Set it with `git config --global {key} ...`, then run this "
                "again.\n"
            )

    if CLAUDE_SETTINGS.is_file():
        # -a keeps the file yours; the container's user has your user ID.
        claude_dir = CONTAINER_HOME / ".claude"
        settings_path = quote(f"{name}:{claude_dir / 'settings.json'}")
        local(f"docker exec {name} mkdir -p {quote(str(claude_dir))}")
        local(f"docker cp -a {quote(str(CLAUDE_SETTINGS))} {settings_path}")
    copy_claude_token(slug)

    package = quote(str(CONTAINER_CLONE / PACKAGE))
    show = SHOW_PACKAGE
    run = f"docker exec -w {package} {name} micromamba run -n {PROJECT}"
    local(f"{run} maturin develop --locked")
    loaded = local(f"{run} python -c {quote(show)}", capture=True)
    for path in loaded.splitlines():
        if not Path(path).is_relative_to(CONTAINER_CLONE):
            abort(f"`{PACKAGE}` was loaded from outside the clone: {path}")

    open_tmux_window(slug)
    print(f"\nReady: {clone} (branch {slug}), in container {name} at ~/{CLONE_NAME}")
    print(f"Shell: fab workcontainer_shell:{slug}")
    print(f"Claude Code: fab workcontainer_claude:{slug}")
    print(f"Bring its branch into the main repo: fab workcontainer_fetch:{slug}")


@task
def workcontainer_shell(slug):
    """Open a shell in a workcontainer."""
    run_in_container(slug, "bash")


@task
def workcontainer_claude(slug):
    """Start Claude Code in a workcontainer, without permission prompts."""
    run_in_container(slug, "bash -ic 'exec claude --dangerously-skip-permissions'")


@task
def workcontainer_claude_token(new="yes"):
    """Save a Claude Code token for workcontainers, and copy it into each one.

    It runs `claude setup-token` to make the token. To save one you already
    have, use `fab workcontainer_claude_token:new=no`.
    """
    if new == "yes":
        local("claude setup-token")
    elif new != "no":
        abort("use new=yes or new=no")
    token = getpass.getpass("Paste the token (it won't be shown): ").strip()
    if not token:
        abort("no token given")
    CLAUDE_TOKEN_FILE.parent.mkdir(parents=True, exist_ok=True)
    # Create it private, before writing the token, and keep it private if it
    # already existed.
    handle = os.open(CLAUDE_TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    os.fchmod(handle, 0o600)
    with os.fdopen(handle, "w") as file:
        file.write(token + "\n")
    print(f"Saved it in {CLAUDE_TOKEN_FILE}")
    for slug in workcontainer_slugs():
        if container_status(slug) is not None:
            copy_claude_token(slug)


@task
def workcontainer_credentials(slug=None, only=None):
    """Write project.toml's credentials into a workcontainer, or every running one.

    They go in ~/credentials.sh, which shells there load, replacing what was
    there. To write only some, name them, separated by +:
    `fab workcontainer_credentials:<slug>,only=GOOGLE_SERVICE_KEY+OPENAI_KEY`.
    Only run this when the user asks for it.
    """
    check_docker()
    if slug:
        workcontainer_paths(slug)  # checks the slug
        start_container(slug)
        slugs = [slug]
    else:
        slugs = [
            one for one in workcontainer_slugs() if container_status(one) == "running"
        ]
        if not slugs:
            abort("there are no running workcontainers")
    script, names, copies = credentials_script(only and only.split("+"))
    if not names:
        abort("none of the credentials in project.toml were found")
    load = quote(LOAD_CREDENTIALS)
    for one in slugs:
        for target, source in copies.items():
            write_in_container(one, target, source.read_bytes())
        write_in_container(one, CONTAINER_CREDENTIALS, script.encode())
        local(
            f"docker exec {container_name(one)} sh -c "
            + quote(f"grep -qxF {load} ~/.bashrc || printf '%s\\n' {load} >> ~/.bashrc")
        )
        print(f"{one}: wrote {CONTAINER_CREDENTIALS} with {', '.join(names)}")
    print(
        "New shells in the container load them. Restart Claude Code there to give "
        "it them."
    )


@task
def workcontainer_fetch(slug):
    """Copy a workcontainer's branch <slug> into the main repo, ready to merge."""
    clone = workcontainer_paths(slug)[1]
    if not (clone / ".git").is_dir():
        abort(f"there's no workcontainer clone at {clone}")
    with lcd(str(MAIN)):
        # Without a +, this only updates the branch if no commits would be lost.
        local(
            f"git fetch --no-tags {quote(str(clone))} refs/heads/{slug}:refs/heads/{slug}"
        )
        ahead = local(
            f"git rev-list --count refs/heads/{BASE_BRANCH}..refs/heads/{slug}",
            capture=True,
        )
    print(f"\nBranch {slug} has {ahead} commit(s) not in {BASE_BRANCH}.")


@task
def workcontainer_list():
    """Show each workcontainer's branch, uncommitted changes and container."""
    recipe = image_recipe()
    for slug in workcontainer_slugs():
        clone = workcontainer_paths(slug)[1]
        if (clone / ".git").is_dir():
            branch = quiet("git branch --show-current", clone) or "detached HEAD"
            state = f"{branch}, {len(uncommitted(clone))} uncommitted"
        else:
            state = "no clone"
        status = container_status(slug)
        if status is None:
            container = "no container"
        else:
            container = f"container {status}"
            if built_recipe("container", container_name(slug)) != recipe:
                container += ", older image"
        print(f"{clone}\n    {state}, {container}")


@task
def workcontainer_remove(slug):
    """Remove a workcontainer's container and clone. Refuses to lose work."""
    check_docker()
    folder, clone = workcontainer_paths(slug)
    if HERE.is_relative_to(folder) or Path.cwd().resolve().is_relative_to(folder):
        abort("run this from outside the workcontainer")
    if folder.exists():
        worktrees = folder / f"{CLONE_NAME}-worktrees"
        if worktrees.is_dir() and any(worktrees.iterdir()):
            abort(
                f"the clone has worktrees in {worktrees}; remove them first, inside "
                f"the container, with `fab worktree_remove:<name>`"
            )
        others = [
            path.name for path in folder.iterdir() if path not in (clone, worktrees)
        ]
        if others:
            abort(f"{folder} has more than the clone in it: {', '.join(others)}")
    if clone.exists():
        if not (clone / ".git").is_dir():
            abort(f"{clone} isn't a clone of the repo; check it by hand")
        check_saved(clone, slug)

    if container_status(slug) is not None:
        # This also deletes any packages installed in the container.
        local(f"docker rm -f {container_name(slug)}")
    if folder.exists():
        # Delete as root in a container, since some files may not be yours, such
        # as ones made with sudo.
        if built_recipe("image", WORKCONTAINER_IMAGE) is not None:
            local(
                f"docker run --rm -u 0 -v {quote(f'{folder}:/remove')} "
                f"{WORKCONTAINER_IMAGE} find /remove -mindepth 1 -delete"
            )
        else:
            shutil.rmtree(folder)
        if folder.exists():
            folder.rmdir()
    print(f"\nRemoved the workcontainer {slug}.")


@task
def format_code():
    """Format all Python and Rust code."""
    with lcd(str(HERE)):
        local("ruff format .")
        with lcd(PACKAGE):
            local("cargo fmt")


def install_hooks(path):
    """Turn on the Git hooks for the repo at path, in all its worktrees."""
    with lcd(str(path)):
        # Git looks for this relative path in whichever worktree you commit from.
        local("git config core.hooksPath .githooks")
        # The pre-commit hook is a shell script, so it reads the main env's name
        # from here rather than from project.toml.
        local(f"git config project.env {PROJECT}")


@task
def hooks_install():
    """Turn on the formatting check for every commit, in all worktrees."""
    install_hooks(HERE)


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


@task
def log_deploy():
    """Put the built log on Cloudflare: live from main, a preview from a branch."""
    branch = quiet("git branch --show-current")
    with lcd(str(HERE)):
        local("wrangler deploy" if branch == "main" else "wrangler preview")
