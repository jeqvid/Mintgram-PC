"""Builds the Mintgram black and green theme from the stock night theme.

Usage: make_theme.py <night.tdesktop-theme in> <night.tdesktop-theme out>

Blue accents become green, the blue-grey surfaces become near-black and the
chat wallpaper becomes plain black. Everything else (contrast, alpha,
references between colors) is kept as in the original theme.
"""
import colorsys
import io
import re
import sys
import zipfile

from PIL import Image

ACCENT_HUE = 145 / 360.0
LINE = re.compile(r"^(\s*[A-Za-z0-9_]+\s*:\s*)#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?(\s*;.*)$")


def convert(r, g, b):
    h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
    hue = h * 360.0
    if 185 <= hue <= 245 and s > 0.08:
        if v < 0.30:
            # Dark blue-grey surfaces become near-black.
            h = ACCENT_HUE
            s = min(s, 0.30) * 0.25
            v = v * 0.38
        elif s >= 0.62 and v >= 0.35:
            # Strong blue: links, buttons, active areas.
            h = ACCENT_HUE
            s = min(1.0, s * 0.95)
        elif v < 0.55 and s >= 0.45:
            # Dark saturated blue: outgoing bubbles, active backgrounds.
            h = ACCENT_HUE
            s = s * 0.85
            v = v * 0.85
        elif v < 0.5:
            # Blue-grey surfaces become near-black.
            h = ACCENT_HUE
            s = min(s, 0.30) * 0.30
            v = v * 0.62
        elif s >= 0.45:
            # Light blue: links on dark surfaces, online status.
            h = ACCENT_HUE
        else:
            # Blue-grey text and icons become neutral with a green hint.
            h = ACCENT_HUE
            s = s * 0.30
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return round(r * 255), round(g * 255), round(b * 255)


def convert_line(line):
    m = LINE.match(line)
    if not m:
        return line
    prefix, rgb, alpha, suffix = m.groups()
    r, g, b = (int(rgb[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = convert(r, g, b)
    return "%s#%02x%02x%02x%s%s" % (prefix, r, g, b, alpha or "", suffix)


def main(src, dst):
    with zipfile.ZipFile(src) as zin:
        colors = zin.read("colors.tdesktop-theme").decode("utf-8")
        wallpaper = zin.read("background.png")
    out = "\n".join(convert_line(x) for x in colors.split("\n"))
    img = Image.open(io.BytesIO(wallpaper))
    black = Image.new("RGB", img.size, (0, 0, 0))
    buf = io.BytesIO()
    black.save(buf, "PNG")
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        zout.writestr("colors.tdesktop-theme", out)
        zout.writestr("background.png", buf.getvalue())
    print("Wrote", dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
