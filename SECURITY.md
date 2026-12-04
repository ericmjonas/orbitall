# Security

## Package cooldowns

Always use a 14-day cooldown when installing new packages. Skipping recent
releases gives the community time to catch compromised packages before we
install them. This reduces risk, but doesn't prove a package is safe.

Each tool needs its own setting. Config files in your home directory aren't
part of this repo, so set them up on every machine and in CI.

| Tool       | Version          | Setting                                        |
|------------|------------------|------------------------------------------------|
| pip        | 26.1 or newer    | `uploaded-prior-to = P14D`                     |
| micromamba | 2.10.0 or newer  | `exclude_newer: 14d`                           |
| cargo      | 1.100 or newer   | `global-min-publish-age = "14 days"`           |

**Check versions first.** Older versions may silently ignore these settings.
For example, micromamba 2.1.1 ignores `MAMBA_EXCLUDE_NEWER` and installs the
newest packages without a warning.

The duration formats differ: `P14D`, `14d` and `"14 days"` are not
interchangeable. Cargo, for example, rejects `"14d"`.

### pip

Add this to `~/.config/pip/pip.conf`. If pip doesn't read that file, run
`python -m pip config debug` to see which locations it uses.

```ini
[install]
uploaded-prior-to = P14D
```

The `[install]` section only applies to `pip install`. In CI, or to cover other
pip commands that support the option, use the environment variable:

```sh
export PIP_UPLOADED_PRIOR_TO=P14D
```

For a single install:

```sh
python -m pip install --uploaded-prior-to=P14D <package>
```

Check the setup:

```sh
python -m pip --version      # must be 26.1 or newer, in every environment
python -m pip config list    # should show the 14-day setting
```

- The package index must provide upload times. Check this before relying on the
  cooldown with a private index or mirror.
- This option can't go in a requirements file or in the `pip:` section of
  `environment.yml`.

### micromamba

Add this to `~/.mambarc`:

```yaml
exclude_newer: 14d
```

In CI, use the environment variable:

```sh
export MAMBA_EXCLUDE_NEWER=14d
```

For a single install:

```sh
micromamba install --exclude-newer 14d <package>
```

Check the setup:

```sh
micromamba --version                                # 2.10.0 or newer
micromamba config list --sources | grep exclude_newer
```

With the environment variable, only the version check applies.

- **This only covers conda packages.** Packages in the `pip:` section of
  `environment.yml` are installed by pip, so set up the pip cooldown too. To
  create an environment with both cooldowns set explicitly:

  ```sh
  MAMBA_EXCLUDE_NEWER=14d PIP_UPLOADED_PRIOR_TO=P14D \
    micromamba create -n <name> -f environment.yml
  ```

- These settings haven't been tested with `conda` or the separate `mamba`
  command. Don't rely on them there.

### cargo

Add this to `~/.cargo/config.toml` to cover all your projects. For a single
project, commit it as `.cargo/config.toml` in the repo instead:

```toml
[registry]
global-min-publish-age = "14 days"

[resolver]
incompatible-publish-age = "deny"  # the default; set explicitly
```

In CI, use environment variables:

```sh
export CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE="14 days"
export CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=deny
```

A `min-publish-age` set under `[registries.<name>]` overrides the global value
for that registry.

Check the setup:

```sh
cargo --version    # 1.100 or newer
cargo update --dry-run --verbose
```

When the cooldown affects the result, Cargo's output includes "as of 14 days
ago" or lists the newer versions it held back. If it doesn't, check the config
files and environment variables above.

- **`cargo install` ignores the cooldown**, both for the crate and for its
  dependencies. Choose a version that is at least 14 days old. Use `--locked`
  to install the dependency versions in the crate's published `Cargo.lock`, if
  it has one:

  ```sh
  cargo install --locked <crate>@<version>
  ```

  `--locked` doesn't check the age of those dependencies, so check that too.

- **Versions already in `Cargo.lock` can be newer than the cooldown allows.**
  Commit `Cargo.lock`, review changes to it, and use `--locked` in CI (for
  example, `cargo build --locked`).
- **`cargo update` can downgrade locked versions** that are newer than the
  cutoff, which can undo an urgent security fix. Review the `Cargo.lock` diff
  after each update. See
  [rust-lang/cargo#17642](https://github.com/rust-lang/cargo/issues/17642),
  which was open when last checked on 2026-12-01.
- Versions without a publish time are never held back. Check that any other
  registry you use provides publish times.

### Workcontainer image

`workcontainer/Dockerfile` sets all three cooldowns with environment variables,
so they apply to every install inside a workcontainer. It also pins the Ubuntu
base image, the micromamba image and Claude Code to versions that were at least
14 days old when pinned. Check the release date before updating any of them.
Claude Code's updater is off, so it stays at that version. `apt` packages have
no cooldown; they come from Ubuntu's own repositories.

Wrangler is installed with Ubuntu's npm 9.2, which has no cooldown setting. The
Dockerfile pins its version, and npm's `--before` option limits its dependencies
to versions released before a date at least 14 days in the past. npm installs
inside a workcontainer get no cooldown: pin an exact version at least 14 days
old, and pass `--before` with a date at least 14 days ago.

## Urgent security fixes

The cooldown also delays security fixes. If you can't wait 14 days for one:

1. Confirm the fix using the project's official advisory or release notes.
2. Get approval from a project maintainer, and record the package, version and
   reason in the commit or pull request.
3. Override the cooldown for that one command, and pin the exact version. Don't
   change your saved settings.
4. Before installing, review every package that will change. The pip and
   micromamba overrides below also lift the cooldown for dependencies. With
   Cargo, check the `Cargo.lock` diff before building, because building can run
   code from dependencies.

Preview the change first:

```sh
# pip
python -m pip install --dry-run --uploaded-prior-to=P0D "<package>==<version>"

# micromamba
micromamba install --dry-run --exclude-newer 0 "<package>=<version>"

# cargo
CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow \
  cargo update <crate> --precise <version> --dry-run
```

A pip dry run can still download packages and run build code from source
distributions. Add `--only-binary=:all:` to both the preview and the install to
allow only prebuilt wheels.

If the changes look right, run the same command without `--dry-run`. For
packages listed in `environment.yml`, also pin the fixed version there.

## References

- [pip user guide](https://pip.pypa.io/en/stable/user_guide/) and
  [configuration](https://pip.pypa.io/en/stable/topics/configuration/)
- [mamba releases](https://github.com/mamba-org/mamba/releases); run
  `micromamba config describe --long-descriptions exclude_newer` for accepted
  values
- [Cargo configuration](https://doc.rust-lang.org/cargo/reference/config.html)
  and the
  [Rust 1.100 announcement](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/)
