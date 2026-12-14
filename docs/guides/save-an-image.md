---
title: Save an image
description: Get a rendered image as bytes or as a file, and handle the errors a call can raise.
sidebar:
  order: 1
---

## Choose bytes or a file

`generate()` returns the PNG as `bytes`. `to_file()` writes the image to a path and returns `None`. Both take the same options.

```python
import silicate

code = "print('Hello!')"

png = silicate.generate(code)

silicate.to_file(code, "hello.png")
```

To write the bytes yourself, open the file in binary mode.

```python
with open("hello.png", "wb") as f:
    f.write(png)
```

## Pick a file format

`to_file()` reads the format from the file extension. Two formats work: PNG (`.png`) and JPEG (`.jpg` or `.jpeg`).

```python
silicate.to_file(code, "hello.jpg")
```

Any other extension, such as `.webp`, `.gif` or `.bmp`, raises a `ValueError`. A path with no extension does too. `generate()` has no format option and always returns PNG.

## Pass the path as a string

`to_file()` takes `output` as a `str`. A `pathlib.Path` raises a `TypeError`, so convert it.

```python
from pathlib import Path

silicate.to_file(code, str(Path("images") / "hello.png"))
```

`to_file()` does not create folders. A path in a folder that does not exist raises a `ValueError`.

## Handle errors

An invalid argument raises an exception.

- Unknown `language` or `theme`: `ValueError`.
- A `background` or `shadow_color` that is not a hex color: `ValueError`.
- An extension that is not PNG or JPEG, or a path that cannot be written: `ValueError`.
- A number outside the range of its type, such as a negative `pad_horiz`: `OverflowError`.
- A `font` list in which no font loads: `pyo3_runtime.PanicException`.

```python
try:
    silicate.generate(code, theme="dracula")
except ValueError as error:
    print(error)
```

```text
Unknown theme: 'dracula'. Use list_themes() to see available themes.
```

`PanicException` derives from `BaseException`, so `except Exception` does not catch it. Avoid it by ending every font list with `Hack` (see [Fonts and lines](/docs/guides/fonts-and-lines/)).

Theme names are case-sensitive. Language names are not: `"PY"`, `"py"` and `"python"` all work.
