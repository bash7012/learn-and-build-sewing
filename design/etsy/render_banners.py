#!/usr/bin/env python3
"""Render Tiny Cloth Etsy shop banners (big 1600×400, mini 1600×213).

Uses the Substack tee mark (transparent ink) over a warm sewing photograph
from public/images/stock/sewing-orange-fabric.jpg, with a soft paper veil
on the left for type. Writes PNG and JPG next to this script.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parents[2]
BASE = Path(__file__).resolve().parent
STOCK = ROOT / "public" / "images" / "stock" / "sewing-orange-fabric.jpg"

PAPER = (247, 244, 238)
INK = (35, 31, 28)
OLIVE = (69, 82, 52)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/macos/Inter-Medium.ttf"


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def clear_mark(src: Path, dest: Path) -> Image.Image:
    im = Image.open(src).convert("RGBA")
    pixels = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, _a = pixels[x, y]
            if (r + g + b) / 3 > 150:
                pixels[x, y] = (0, 0, 0, 0)
            else:
                pixels[x, y] = (*INK, 255)
    im.save(dest)
    return im


def draw_stitch(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    length: int,
    color: tuple[int, int, int] = OLIVE,
    width: int = 3,
    dash: int = 11,
    gap: int = 8,
) -> None:
    pos = 0
    while pos < length - 16:
        draw.line(
            [(x + pos, y), (x + min(pos + dash, length - 16), y)],
            fill=color,
            width=width,
        )
        pos += dash + gap
    r = max(3, width)
    draw.ellipse([x + length - r, y - r, x + length + r, y + r], fill=color)


def full_bleed_warm(w: int, h: int, photo: Image.Image) -> Image.Image:
    pw, ph = photo.size
    crop = photo.crop((0, int(ph * 0.44), pw, int(ph * 0.68)))
    crop = crop.resize((w, h), Image.Resampling.LANCZOS)
    crop = ImageEnhance.Color(crop).enhance(1.32)
    crop = ImageEnhance.Contrast(crop).enhance(1.16)
    crop = ImageEnhance.Brightness(crop).enhance(1.04)
    canvas = crop.convert("RGBA")

    veil = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    vd = ImageDraw.Draw(veil)
    for x in range(w):
        t = x / (w - 1)
        if t < 0.34:
            a = int(220 * (0.88 - 0.08 * (t / 0.34)))
        elif t < 0.52:
            u = (t - 0.34) / 0.18
            a = int(220 * 0.78 * (1 - u) ** 1.55)
        else:
            a = 0
        if a:
            vd.line([(x, 0), (x, h)], fill=(*PAPER, a))
    return Image.alpha_composite(canvas, veil)


def make_big(mark: Image.Image, photo: Image.Image) -> None:
    w, h = 1600, 400
    canvas = full_bleed_warm(w, h, photo)
    draw = ImageDraw.Draw(canvas)

    mark_h = 178
    mark_w = int(mark.width * mark_h / mark.height)
    m = mark.resize((mark_w, mark_h), Image.Resampling.LANCZOS)
    lockup_left = 96
    mark_y = (h - mark_h) // 2 - 2
    canvas.alpha_composite(m, (lockup_left, mark_y))

    name_font = load_font(SERIF, 88)
    tag_font = load_font(SANS, 30)
    text_x = lockup_left + mark_w + 34
    name = "tiny cloth"
    tag = "A5 planner inserts for kids’ clothes, from scratch"
    nb = draw.textbbox((0, 0), name, font=name_font)
    tb = draw.textbbox((0, 0), tag, font=tag_font)
    name_h = nb[3] - nb[1]
    tag_h = tb[3] - tb[1]
    block_h = name_h + 16 + tag_h + 22
    text_y = (h - block_h) // 2 - 6
    draw.text((text_x, text_y), name, font=name_font, fill=INK)
    draw.text((text_x, text_y + name_h + 16), tag, font=tag_font, fill=OLIVE)
    draw_stitch(draw, text_x, text_y + name_h + 16 + tag_h + 18, 260)

    out = canvas.convert("RGB")
    out.save(BASE / "big-banner.png", optimize=True)
    out.save(BASE / "big-banner.jpg", quality=92, optimize=True, progressive=True)


def make_mini(mark: Image.Image, photo: Image.Image) -> None:
    w, h = 1600, 213
    canvas = full_bleed_warm(w, h, photo)
    draw = ImageDraw.Draw(canvas)

    mark_h = 126
    mark_w = int(mark.width * mark_h / mark.height)
    m = mark.resize((mark_w, mark_h), Image.Resampling.LANCZOS)
    lockup_left = 108
    mark_y = (h - mark_h) // 2
    canvas.alpha_composite(m, (lockup_left, mark_y))

    name_font = load_font(SERIF, 58)
    tag_font = load_font(SANS, 26)
    name = "tiny cloth"
    tag = "A5 sewing planner inserts"
    text_x = lockup_left + mark_w + 26
    nb = draw.textbbox((0, 0), name, font=name_font)
    tb = draw.textbbox((0, 0), tag, font=tag_font)
    name_h = nb[3] - nb[1]
    name_w = nb[2] - nb[0]
    tag_h = tb[3] - tb[1]
    name_y = (h - name_h) // 2 - 3
    tag_y = (h - tag_h) // 2 - 1
    draw.text((text_x, name_y), name, font=name_font, fill=INK)
    sep_x = text_x + name_w + 20
    r = 4
    draw.ellipse(
        [sep_x - r, h // 2 - r - 1, sep_x + r, h // 2 + r - 1],
        fill=OLIVE,
    )
    draw.text((sep_x + 16, tag_y), tag, font=tag_font, fill=OLIVE)

    out = canvas.convert("RGB")
    out.save(BASE / "mini-banner.png", optimize=True)
    out.save(BASE / "mini-banner.jpg", quality=92, optimize=True, progressive=True)


def main() -> None:
    mark_src = BASE / "tinycloth-mark-cropped.png"
    mark_clear = BASE / "tinycloth-mark-clear.png"
    mark = clear_mark(mark_src, mark_clear)
    photo = Image.open(STOCK).convert("RGB")
    make_big(mark, photo)
    make_mini(mark, photo)
    print("wrote big-banner.png/.jpg and mini-banner.png/.jpg")


if __name__ == "__main__":
    main()
