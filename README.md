<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://brand.alltuner.com/logos/silicate/carved/horizontal-on-dark-plate.svg">
    <img src="https://brand.alltuner.com/logos/silicate/carved/horizontal.svg" alt="silicate">
  </picture>
</p>

Silicate turns a string of source code into an image from Python. It binds [Silicon](https://github.com/Aloxaf/silicon)'s Rust renderer through [PyO3](https://pyo3.rs), so the rendering runs inside your Python process with no command to shell out to. You choose from Silicon's themes and languages, and you get PNG bytes or a PNG or JPEG file. It is for Python programs that make code screenshots: documentation tools, bots, web services and scripts.

## Install

```sh
uv add silicate
```

## Example

```python
import silicate

silicate.to_file(
    "print('Hello, World!')",
    "hello.png",
    language="python",
    theme="Dracula",
)
```

<p align="center">
  <img src="https://raw.githubusercontent.com/alltuner/silicate/main/docs/assets/hello.png" alt="The line print('Hello, World!') rendered in a Dracula theme window." width="300">
</p>

## Learn more

- [silicate.alltuner.com](https://silicate.alltuner.com/): the project site.
- [Getting started](https://silicate.alltuner.com/docs/getting-started/): install and render your first image.
- [Themes and languages](https://silicate.alltuner.com/docs/guides/themes-and-languages/): the themes, with a gallery.
- [Python API](https://silicate.alltuner.com/docs/reference/python-api/): every function and option.
- [Changelog](https://silicate.alltuner.com/docs/changelog/)
- [Contributing](https://github.com/alltuner/.github/blob/main/CONTRIBUTING.md)
- [License](https://github.com/alltuner/silicate/blob/main/LICENSE): MIT.
- [Sponsor the project](https://alltuner.com/sponsor/)

Silicate is an open source project by [All Tuner Labs](https://www.alltuner.com/).
