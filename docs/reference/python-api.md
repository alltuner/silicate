---
title: Python API
description: The four functions silicate exports, every option with its type and default, and the exceptions they raise.
sidebar:
  order: 1
---

Silicate exports four functions: `generate`, `to_file`, `list_themes` and `list_languages`. The package ships type stubs and a `py.typed` marker.

```python
import silicate
```

## `generate`

```python
def generate(
    code: str,
    *,
    language: str = "python",
    ...
) -> bytes
```

Renders `code` and returns the PNG image as `bytes`. Every option is keyword-only and listed in [Options](#options).

```python
png = silicate.generate(
    "console.log('hello')",
    language="js",
    theme="Nord",
)
```

## `to_file`

```python
def to_file(
    code: str,
    output: str,
    *,
    language: str = "python",
    ...
) -> None
```

Renders `code` and writes the image to `output`. It takes the same options as `generate`.

`output` is a `str` or any `os.PathLike`, such as a `pathlib.Path`. The file extension sets the format: `.png`, `.jpg` or `.jpeg`. An unsupported extension, or a path that cannot be written, raises a `ValueError`.

```python
silicate.to_file(
    "SELECT * FROM users WHERE active = true;",
    "query.png",
    language="sql",
    theme="GitHub",
    show_window_controls=False,
)
```

## `list_themes`

```python
def list_themes() -> list[str]
```

Returns the names of the 24 themes, sorted. Pass one to `theme`. The names are case-sensitive.

```python
>>> silicate.list_themes()[:3]
['1337', 'Coldark-Cold', 'Coldark-Dark']
```

## `list_languages`

```python
def list_languages() -> list[tuple[str, list[str]]]
```

Returns `(name, [extensions])` tuples, sorted by name without regard to case. Each language appears once. Pass a name or any extension to `language`.

```python
>>> silicate.list_languages()[0]
('ActionScript', ['as'])
```

## Options

`generate` and `to_file` take these options after `code` (and after `output` for `to_file`). All of them are keyword-only. Sizes are in pixels unless noted.

- `language`: type `str`, default `"python"`. Highlighting language, by name or file extension. The match ignores case.
- `theme`: type `str`, default `"Dracula"`. Color theme, from `list_themes()`.
- `font`: type `list[tuple[str, float]] | None`, default `None`. Fonts as `(name, size)` tuples, tried in order for each character. A font that does not load is skipped. `None` means `[("Hack", 26.0)]`.
- `show_line_numbers`: type `bool`, default `True`. Show line numbers.
- `show_window_controls`: type `bool`, default `True`. Show the three round window buttons.
- `window_title`: type `str | None`, default `None`. Text in the title bar.
- `round_corner`: type `bool`, default `True`. Round the window corners.
- `background`: type `str`, default `"#abb8c3"`. Color around the window, as a hex string.
- `shadow_color`: type `str`, default `"#707070"`. Shadow color, as a hex string.
- `shadow_blur_radius`: type `float`, default `50.0`. Gaussian blur radius of the shadow.
- `pad_horiz`: type `int`, default `80`. Space left and right of the window.
- `pad_vert`: type `int`, default `100`. Space above and below the window.
- `shadow_offset_x`: type `int`, default `0`. Horizontal shadow offset.
- `shadow_offset_y`: type `int`, default `0`. Vertical shadow offset.
- `code_pad_right`: type `int`, default `25`. Space to the right of the code, inside the window.
- `highlight_lines`: type `list[int] | None`, default `None`. Lines to highlight, counted from 1.
- `tab_width`: type `int`, default `4`. Spaces per tab character.
- `line_offset`: type `int`, default `1`. Number shown on the first line.
- `line_pad`: type `int`, default `2`. Space between lines.

Hex colors are `#RGB`, `#RGBA`, `#RRGGBB` or `#RRGGBBAA`.

The guides explain the options in use: [Window, background and shadow](/docs/guides/window-and-background/) and [Fonts, lines and spacing](/docs/guides/fonts-and-lines/).

## Exceptions

- `ValueError`: The language or theme is unknown, a color is not a valid hex string, no font in `font` loads (the message names the fonts), or `to_file` cannot save the image.
- `OverflowError`: A number is outside the range of its type. Negative padding is an example. `tab_width` is limited to 0 to 255.
- `TypeError`: An argument has the wrong type, such as an `int` for `output`.
