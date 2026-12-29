---
tagline: Turn source code into an image from Python.
lede: Python bindings for Silicon's Rust renderer. Pass a string of code, get PNG bytes or a file back. It runs inside your Python process, with all of Silicon's themes and languages.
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
  - label: Default theme
    image: /assets/demo.png
    alt: A Python script in a window titled app.py, with line numbers and lines 4 to 8 highlighted, on a grey background.
    caption: The `app.png` that the example writes, in the default Dracula theme.
  - label: Light theme
    image: /assets/theme-github.png
    alt: A Python dataclass and a greet function in the light GitHub theme.
    caption: The same kind of render with `theme="GitHub"`.
facts:
  - MIT license
  - Python 3.11 or newer
  - Prebuilt wheels for common platforms
  - Themes and languages from Silicon
features:
  - title: It runs in your process
    body: Silicon's Rust library is called through PyO3. There is no command to shell out to and no temporary file.
  - title: Silicon's themes and languages
    body: Pick a theme by name and a language by name or file extension. `list_themes()` and `list_languages()` show the choices.
  - title: Bytes or a file
    body: "`generate()` returns PNG bytes for a web response or a test. `to_file()` writes a PNG or JPEG file, chosen by its extension."
  - title: 19 keyword options
    body: Fonts, window title, line numbers, highlighted lines, background, shadow and padding. Type stubs ship with the package.
  - title: Wheels for the common platforms
    body: Prebuilt wheels for macOS, Linux and Windows. Anywhere else, the source distribution builds with a Rust toolchain.
steps:
  - title: Install it
    body: Add silicate to your project with uv. Prebuilt wheels cover macOS, Linux and Windows.
    code: |
      uv add silicate
    lang: sh
  - title: Render a line of code
    body: "`to_file()` writes a PNG or JPEG. The file extension sets the format."
    code: |
      import silicate

      silicate.to_file("print('Hello, World!')", "hello.png")
    lang: python
  - title: Get the bytes instead
    body: "`generate()` takes the same options and returns PNG bytes, for a web response or a test."
    code: |
      import silicate

      png = silicate.generate("print('Hello, World!')", theme="Nord")
    lang: python
faq:
  - q: Does it call the silicon command?
    a: No. Silicate links Silicon's Rust library into a Python extension module. Silicon is the work of Aloxaf, and Silicate vendors it as a git submodule.
  - q: Which image formats can it write?
    a: "`generate()` always returns PNG bytes. `to_file()` writes PNG or JPEG, chosen by the file extension. Other extensions, such as `.webp`, raise a `ValueError`."
  - q: What happens with a font that is not installed?
    a: Silicate skips it and uses the next font in your list. If no font in the list loads, the call raises a `ValueError` that names the fonts. `Hack` is bundled, so it always loads.
---
