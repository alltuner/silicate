---
title: Themes and languages
description: Choose a color theme and a highlighting language, and see what the built-in themes look like.
sidebar:
  order: 2
---

## Choose a theme

Pass a theme name to `theme`. The default is `"Dracula"`.

```python
png = silicate.generate(code, theme="Nord")
```

`list_themes()` returns the 24 theme names as a sorted list.

```python
for theme in silicate.list_themes():
    print(theme)
```

The names are `1337`, `Coldark-Cold`, `Coldark-Dark`, `DarkNeon`, `Dracula`, `GitHub`, `Monokai Extended`, `Monokai Extended Bright`, `Monokai Extended Light`, `Monokai Extended Origin`, `Nord`, `OneHalfDark`, `OneHalfLight`, `Solarized (dark)`, `Solarized (light)`, `Sublime Snazzy`, `TwoDark`, `Visual Studio Dark+`, `ansi`, `base16`, `base16-256`, `gruvbox-dark`, `gruvbox-light` and `zenburn`. Write a name exactly as listed: `"dracula"` raises a `ValueError`.

## Choose a language

Pass a language name or a file extension to `language`. The default is `"python"`. The match ignores case.

```python
png = silicate.generate(code, language="rust")
png = silicate.generate(code, language="rs")
```

`list_languages()` returns `(name, [extensions])` tuples. Some names appear more than once in the list. To get each name once, use a set.

```python
names = sorted({name for name, _ in silicate.list_languages()})
print(len(names))  # 195
```

An unknown language raises a `ValueError`.

## Gallery

Each image below uses a different theme and language.

### Dracula, Python

Lines 4 to 8 are set with `highlight_lines`. The window title is set with `window_title`.

![A Python script in a window titled app.py, in the Dracula theme, with lines 4 to 8 highlighted.](/assets/hero-example.png)

### Nord, Rust

![A Rust word-count function in a window titled main.rs, in the Nord theme.](/assets/example-nord.png)

### Monokai Extended, TypeScript

![A TypeScript User interface and a getUsers function in a window titled api.ts, in the Monokai Extended theme.](/assets/example-monokai.png)

### GitHub, SQL

The GitHub theme is light.

![A SQL query in a window titled query.sql, in the light GitHub theme.](/assets/example-github.png)

### Solarized (dark), Go

![A Go HTTP server in a window titled main.go, in the Solarized (dark) theme.](/assets/example-solarized.png)

### Dracula, silicate itself

![A window titled generate.py with a call to silicate.generate and code that writes the PNG to hello.png, in the Dracula theme.](/assets/example-usage.png)
