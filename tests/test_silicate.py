# ABOUTME: Tests for the silicate Python API: rendering to bytes and files, font handling,
# ABOUTME: and the theme and language listings.
import pathlib
import struct

import pytest
import silicate

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"
CODE = "print('hello')\n"


def png_size(data: bytes) -> tuple[int, int]:
    """Read width and height from the IHDR chunk."""
    assert data[12:16] == b"IHDR"
    return struct.unpack(">II", data[16:24])


def test_generate_returns_png_bytes() -> None:
    data = silicate.generate(CODE)
    assert data.startswith(PNG_SIGNATURE)
    width, height = png_size(data)
    assert width > 0
    assert height > 0


@pytest.mark.parametrize("as_path", [False, True], ids=["str", "path"])
@pytest.mark.parametrize(
    ("name", "signature"),
    [("out.png", PNG_SIGNATURE), ("out.jpg", JPEG_SIGNATURE)],
)
def test_to_file_format_follows_extension(
    tmp_path: pathlib.Path, name: str, signature: bytes, as_path: bool
) -> None:
    target = tmp_path / name
    silicate.to_file(CODE, target if as_path else str(target))
    assert target.read_bytes().startswith(signature)


def test_unloadable_fonts_raise_naming_the_font() -> None:
    with pytest.raises(ValueError, match="NoSuchFontXyz"):
        silicate.generate(CODE, font=[("NoSuchFontXyz", 20.0)])


def test_bad_font_before_good_font_still_renders() -> None:
    data = silicate.generate(CODE, font=[("NoSuchFontXyz", 20.0), ("Hack", 20.0)])
    assert data.startswith(PNG_SIGNATURE)


def test_invalid_color_raises_value_error() -> None:
    with pytest.raises(ValueError, match="not-a-color"):
        silicate.generate(CODE, background="not-a-color")


def test_list_languages_has_unique_names_and_python() -> None:
    languages = silicate.list_languages()
    names = [name for name, _ in languages]
    assert len(names) == len(set(names))
    assert "py" in dict(languages)["Python"]


def test_list_themes() -> None:
    themes = silicate.list_themes()
    assert "Dracula" in themes
    assert len(themes) == 24
