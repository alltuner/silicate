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

## Pass a string or a path

`to_file()` takes `output` as a `str` or as any `os.PathLike`, such as a `pathlib.Path`.

```python
from pathlib import Path

silicate.to_file(code, Path("images") / "hello.png")
```

`to_file()` does not create folders. A path in a folder that does not exist raises a `ValueError`.

## Handle errors

An invalid argument raises an exception.

- Unknown `language` or `theme`: `ValueError`.
- A `background` or `shadow_color` that is not a hex color: `ValueError`.
- An extension that is not PNG or JPEG, or a path that cannot be written: `ValueError`.
- A number outside the range of its type, such as a negative `pad_horiz`: `OverflowError`.
- A `font` list in which no font loads, or an empty `font` list: `ValueError`, with the names of the fonts in the message.

```python
try:
    silicate.generate(code, theme="dracula")
except ValueError as error:
    print(error)
```

```text
Unknown theme: 'dracula'. Use list_themes() to see available themes.
```

Theme names are case-sensitive. Language names are not: `"PY"`, `"py"` and `"python"` all work.
