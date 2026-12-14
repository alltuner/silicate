---
tagline: Turn source code into an image from Python.
lede: Python bindings for Silicon's Rust renderer. Pass a string of code, get PNG bytes or a file back. It runs inside your Python process, with 24 themes and 195 languages.
install:
  - label: uv
    command: uv add silicate
  - label: From source
    command: git clone --recurse-submodules https://github.com/alltuner/silicate.git && cd silicate && uv sync
install_note: Or run a script once with `uv run --with silicate python script.py`.
usage:
  lang: python
  code: |
    import silicate

    silicate.to_file(
        open("app.py").read(),
        "app.png",
        window_title="app.py",
        highlight_lines=[4, 5, 6, 7, 8],
    )
  caption: Render a script to a PNG, with lines 4 to 8 highlighted.
demo:
  image: /assets/demo.png
  alt: A Python script in a window titled app.py, with line numbers and lines 4 to 8 highlighted, on a grey background.
  caption: The app.png that the example writes, in the default Dracula theme.
features:
  - title: It runs in your process
    body: Silicon's Rust library is called through PyO3. There is no command to shell out to and no temporary file.
  - title: 24 themes, 195 languages
    body: Pick a theme by name and a language by name or file extension. `list_themes()` and `list_languages()` show the choices.
  - title: Bytes or a file
    body: "`generate()` returns PNG bytes for a web response or a test. `to_file()` writes a PNG or JPEG file, chosen by its extension."
  - title: 19 keyword options
    body: Fonts, window title, line numbers, highlighted lines, background, shadow and padding. Type stubs ship with the package.
  - title: Wheels for the common platforms
    body: Prebuilt wheels for macOS, Linux and Windows. Anywhere else, the source distribution builds with a Rust toolchain.
faq:
  - q: Does it call the silicon command?
    a: No. Silicate links Silicon's Rust library into a Python extension module. Silicon is the work of Aloxaf, and Silicate vendors it as a git submodule.
  - q: Which image formats can it write?
    a: "`generate()` always returns PNG bytes. `to_file()` writes PNG or JPEG, chosen by the file extension. Other extensions, such as `.webp`, raise a `ValueError`."
  - q: What happens with a font that is not installed?
    a: Silicon skips it, prints a message on stderr and uses the next font in your list. If no font in the list loads, the call fails with a `PanicException`. Put `Hack`, which is bundled, at the end of the list.
---
