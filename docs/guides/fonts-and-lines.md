---
title: Fonts, lines and spacing
description: Set the font, highlight lines, number the lines from another value and change the tab width and line spacing.
sidebar:
  order: 4
---

## Fonts

`font` takes a list of `(name, size)` tuples. The default is `[("Hack", 26.0)]`. Hack is bundled with silicate, so the default works on every platform.

```python
png = silicate.generate(code, font=[("Menlo", 24.0)])
```

Other fonts must be installed on the machine that runs the code. When the first font lacks a character, silicate tries the next font in the list.

```python
png = silicate.generate(
    code,
    font=[("Fira Code", 24.0), ("Hack", 24.0)],
)
```

:::caution[A font list needs one font that loads]
Silicate skips a font it cannot load. If no font in the list loads, the call raises a `ValueError` that names the fonts, such as `Could not load any font: Fira Code`. An empty list raises a `ValueError` too. `Hack` always loads, so end the list with it when the other fonts may be missing.
:::

## Highlight lines

`highlight_lines` takes a list of line numbers that start at 1. A number outside the code is ignored.

```python
png = silicate.generate(code, highlight_lines=[3, 4, 5])
```

The numbers count from the first line of the code, whatever `line_offset` is.

## Number the lines from another value

`line_offset` sets the number shown on the first line. The default is 1.

```python
png = silicate.generate(code, line_offset=10)
```

## Tabs and line spacing

`tab_width` sets how many spaces a tab character takes. The default is 4. `line_pad` sets the space between lines in pixels. The default is 2.

```python
png = silicate.generate(code, tab_width=2, line_pad=4)
```

## A complete example

```python
import silicate

code = """\
async def fetch_data(url: str) -> dict:
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            response.raise_for_status()
            return await response.json()
"""

silicate.to_file(
    code,
    "api_call.png",
    language="python",
    theme="Nord",
    font=[("Fira Code", 24.0), ("Hack", 24.0)],
    window_title="api.py",
    highlight_lines=[4],
    background="#2e3440",
    shadow_color="#1a1a2e",
    shadow_blur_radius=60.0,
    pad_horiz=60,
    pad_vert=80,
)
```
