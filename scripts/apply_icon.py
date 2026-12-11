"""Replace Telegram Desktop's app icons with branding/icon.png.

Usage: python apply_icon.py <tdesktop dir> <icon.png>

icon.png should be the full-bleed icon (no transparent margin), ideally
1024x1024. This writes every image the Windows build uses: the .exe icon,
the window and taskbar icon, and the tray icon. Does nothing if the icon
file is missing, so the build keeps the stock icon until you add one.
"""
import pathlib
import sys

from PIL import Image

# Telegram's stock icons leave about 4% transparent margin around the
# artwork (10px of 256). Keep the same so the icon sits the same size in
# the taskbar and tray.
MARGIN = 10 / 256


def with_margin(source: Image.Image, size: int) -> Image.Image:
    inner = round(size * (1 - 2 * MARGIN))
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    offset = (size - inner) // 2
    canvas.paste(source.resize((inner, inner), Image.LANCZOS), (offset, offset))
    return canvas


def main() -> int:
    tdesktop = pathlib.Path(sys.argv[1])
    icon_path = pathlib.Path(sys.argv[2])
    if not icon_path.is_file():
        print(f"No {icon_path} found, keeping the stock icon.")
        return 0

    source = Image.open(icon_path).convert("RGBA")
    if source.width != source.height:
        print("Warning: icon is not square, it will be stretched.")

    # Transparent glyph (green $ on transparent) for the window, taskbar and
    # tray icon, so there is no black square behind it. Falls back to the
    # square icon when the glyph is missing.
    glyph_path = icon_path.parent / "glyph.png"
    glyph = (Image.open(glyph_path).convert("RGBA")
        if glyph_path.is_file()
        else source)

    art = tdesktop / "Telegram" / "Resources" / "art"

    def write(name: str, image: Image.Image) -> None:
        image.save(art / name)
        print(f"Wrote {art / name}")

    for size in (16, 32, 48, 64, 128, 256, 512):
        write(f"icon{size}.png", with_margin(source, size))
        write(f"icon{size}@2x.png", with_margin(source, size * 2))

    # Window, taskbar and tray icon (window/main_window.cpp loads these).
    # Give logo_256 a wider margin than the app icon so the unread badge in
    # the corner does not sit on top of the dollar sign.
    def with_wide_margin(src, size, margin=0.16):
        inner = round(size * (1 - 2 * margin))
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        off = (size - inner) // 2
        canvas.paste(src.resize((inner, inner), Image.LANCZOS), (off, off))
        return canvas
    write("logo_256.png", with_wide_margin(glyph, 256))
    write("logo_256_no_margin.png", glyph.resize((256, 256), Image.LANCZOS))
    write("icon_round512@2x.png", with_margin(source, 1024))

    ico = art / "icon256.ico"
    with_margin(source, 256).save(
        ico,
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    print(f"Wrote {ico}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
