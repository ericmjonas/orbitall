# The image for workcontainers (see "Workcontainers" in README.md). Build it
# with `fab workcontainer_image`, which sets the build arguments.
#
# Every pinned version here was released at least 14 days before it was pinned
# (see SECURITY.md). When updating one, check its release date first.

FROM mambaorg/micromamba:2.10.0 AS micromamba

FROM ubuntu:resolute-20261105.1

# The container's user is you: the same name, home folder path and user and
# group IDs as on the host. Files made in the container are then yours, and paths
# under ~ mean the same inside and out. fab workcontainer_image sets these.
ARG USER_NAME
ARG HOME_DIR
ARG USER_ID
ARG GROUP_ID
ARG CLAUDE_CODE_VERSION=2.1.327
# The project's env, named like the main env on the host (PROJECT in fabfile.py).
ARG ENV_NAME

# A C compiler and linker (Rust needs one), Git, and sudo for installing more
# with apt.
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        build-essential ca-certificates curl git less nano procps sudo \
    && rm -rf /var/lib/apt/lists/*

COPY --from=micromamba /bin/micromamba /usr/local/bin/micromamba

# Ubuntu's image has a user called ubuntu with ID 1000, which is often yours too.
RUN test -n "$USER_NAME" && test -n "$HOME_DIR" && test -n "$USER_ID" \
    && test -n "$GROUP_ID" && test "$USER_ID" != 0 \
    && if id ubuntu >/dev/null 2>&1; then userdel -r ubuntu; fi \
    && if ! getent group "$GROUP_ID" >/dev/null; then groupadd -g "$GROUP_ID" "$USER_NAME"; fi \
    && mkdir -p "$(dirname "$HOME_DIR")" \
    && useradd -m -d "$HOME_DIR" -s /bin/bash -u "$USER_ID" -g "$GROUP_ID" "$USER_NAME" \
    && echo "$USER_NAME ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/workcontainer \
    && mkdir /opt/conda && chown "$USER_ID:$GROUP_ID" /opt/conda

# The 14-day package cooldowns (see SECURITY.md), for every command in the
# container. Claude Code stays at the version above instead of updating itself.
ENV MAMBA_EXE=/usr/local/bin/micromamba \
    MAMBA_ROOT_PREFIX=/opt/conda \
    MAMBA_EXCLUDE_NEWER=14d \
    PIP_UPLOADED_PRIOR_TO=P14D \
    CARGO_REGISTRY_GLOBAL_MIN_PUBLISH_AGE="14 days" \
    CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=deny \
    DISABLE_AUTOUPDATER=1 \
    LANG=C.UTF-8

USER $USER_ID:$GROUP_ID
WORKDIR $HOME_DIR

# The project's env. It has the same name as the main env on the host, so the
# project's instructions work unchanged inside the container.
COPY --chown=$USER_ID:$GROUP_ID environment.yml /tmp/environment.yml
RUN test -n "$ENV_NAME" \
    && micromamba create -y -n "$ENV_NAME" -f /tmp/environment.yml \
    && micromamba clean -a -y \
    && rm /tmp/environment.yml

# Claude Code. The installer checks the download's checksum. pipefail makes a
# failed download fail the build, instead of running an empty script.
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN curl -fsSL https://claude.ai/install.sh | bash -s "$CLAUDE_CODE_VERSION" \
    && "$HOME_DIR/.local/bin/claude" --version

# Cloudflare's Wrangler, with Node.js and npm from Ubuntu. Ubuntu's npm has no
# cooldown setting, so the version is pinned, and --before limits its
# dependencies to versions released before that date. Keep the date at least
# 14 days in the past, and on or after the day the pinned version came out.
ARG WRANGLER_VERSION=4.165.0
ARG WRANGLER_BEFORE=2026-11-19
RUN sudo apt-get update \
    && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        nodejs npm \
    && sudo rm -rf /var/lib/apt/lists/* \
    && sudo npm install -g --before="$WRANGLER_BEFORE" "wrangler@$WRANGLER_VERSION" \
    && sudo rm -rf /root/.npm \
    && wrangler --version

# Interactive shells activate the env, which also sets variables that Rust and
# Quarto need. For other commands, such as `docker exec <name> <command>`, use
# `micromamba run -n <env> <command>`. The PATH and CONDA_PREFIX below are a
# fallback, so the env's programs are found even without it.
#
# fab copies a Claude Code token into ~/.claude-token; shells read it from there,
# unless one was passed in.
RUN micromamba shell init -s bash -r /opt/conda \
    && echo "micromamba activate $ENV_NAME" >> ~/.bashrc \
    && sed -i '1i [ -z "$CLAUDE_CODE_OAUTH_TOKEN" ] && [ -r ~/.claude-token ] && export CLAUDE_CODE_OAUTH_TOKEN="$(cat ~/.claude-token)"' ~/.bashrc
ENV PATH=/opt/conda/envs/$ENV_NAME/bin:$HOME_DIR/.local/bin:$PATH \
    CONDA_PREFIX=/opt/conda/envs/$ENV_NAME

CMD ["sleep", "infinity"]
