---
title: Window, background and shadow
description: Change the window frame, the background color, the shadow and the padding around the code.
sidebar:
  order: 3
---

## Window

The image shows a window with three round buttons and an optional title.

```python
# Set the title bar text
png = silicate.generate(code, window_title="main.py")

# Hide the three round buttons
png = silicate.generate(code, show_window_controls=False)

# Hide the line numbers
png = silicate.generate(code, show_line_numbers=False)

# Use square corners
png = silicate.generate(code, round_corner=False)
```

`window_title` still shows when you hide the buttons.

## Background and shadow

The background is the color around the window. The shadow sits between the two.

```python
png = silicate.generate(
    code,
    background="#2e3440",
    shadow_color="#1a1a2e",
    shadow_blur_radius=80.0,
)
```

Write each color as a hex string: `#RGB`, `#RGBA`, `#RRGGBB` or `#RRGGBBAA`. A color name such as `"red"` raises a `ValueError`.

Move the shadow with `shadow_offset_x` and `shadow_offset_y`, in pixels. Both default to 0, which centers it under the window.

To remove the shadow, set the blur radius to 0 and use the background color as the shadow color.

```python
png = silicate.generate(
    code,
    background="#282a36",
    shadow_color="#282a36",
    shadow_blur_radius=0.0,
)
```

## Padding

`pad_horiz` and `pad_vert` set the space between the window and the edge of the image. Both are in pixels.

```python
png = silicate.generate(
    code,
    pad_horiz=40,  # default 80
    pad_vert=60,   # default 100
)
```

`code_pad_right` sets the space to the right of the code inside the window. It defaults to 25 pixels. A value of 0 can clip the end of the longest line.
