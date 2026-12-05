"""Replace Telegram Desktop's app icons with branding/icon.png.

Usage: python apply_icon.py <tdesktop dir> <icon.png>

Writes every icon size the Windows build uses (window, taskbar, tray and
the .exe icon). Does nothing if the icon file is missing, so the build
keeps the stock icon until you add one.
"""
import pathlib
import sys

from PIL import Image


def main() -> int:
    tdesktop = pathlib.Path(sys.argv[1])
    icon_path = pathlib.Path(sys.argv[2])
    if not icon_path.is_file():
        print(f"No {icon_path} found, keeping the stock icon.")
        return 0

    source = Image.open(icon_path).convert("RGBA")
    if source.width != source.height:
        print("Warning: icon is not square, it will be stretched.")

    art = tdesktop / "Telegram" / "Resources" / "art"
    for size in (16, 32, 48, 64, 128, 256, 512):
        for scale, suffix in ((1, ""), (2, "@2x")):
            target = art / f"icon{size}{suffix}.png"
            if target.exists() or suffix == "":
                resized = source.resize((size * scale, size * scale), Image.LANCZOS)
                resized.save(target)
                print(f"Wrote {target}")

    ico = art / "icon256.ico"
    source.resize((256, 256), Image.LANCZOS).save(
        ico,
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    print(f"Wrote {ico}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
