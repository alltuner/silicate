---
title: Build from source
description: Build the extension module yourself, for a platform without a wheel or to work on silicate.
sidebar:
  order: 5
---

## Requirements

- Git, to fetch the Silicon submodule.
- Python 3.11 or newer.
- A Rust toolchain, version 1.85 or newer. [Install it with rustup](https://rustup.rs).
- [uv](https://docs.astral.sh/uv/).

macOS and Windows need no other library. On Linux, install `pkg-config` and the development files for fontconfig and freetype. On Debian and Ubuntu:

```sh
sudo apt-get install pkg-config libfontconfig1-dev libfreetype-dev
```

## Get the code

Silicon is a git submodule, so clone with `--recurse-submodules`.

```sh
git clone --recurse-submodules \
  https://github.com/alltuner/silicate.git
cd silicate
```

If you cloned without the flag, run `git submodule update --init`.

## Build and install

`uv sync` builds the extension with maturin and installs it into `.venv`.

```sh
uv sync
```

## Rebuild while you work

`maturin develop` rebuilds the extension into your virtual environment. It builds in debug mode, which compiles faster and renders more slowly. Add `--release` for an optimized build.

```sh
uv venv
VIRTUAL_ENV=.venv uvx maturin develop
```

Check that the module loads.

```sh
uv run python -c "import silicate; print(len(silicate.list_themes()))"
```

The command prints the number of themes.
