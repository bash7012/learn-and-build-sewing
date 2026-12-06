#!/usr/bin/env python3
"""Rasterize Tiny Cloth Substack banner and wordmark PNGs."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent

BG = (247, 244, 238)  # #f7f4ee
ACCENT = (85, 98, 70)  # #556246
MUTED = (88, 92, 84)  # #585c54
BORDER = (221, 216, 204)  # #ddd8cc

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def load(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size=size)


def draw_centered(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int],
    cx: float,
    cy: float,
) -> None:
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    # textbbox origin includes left/top offsets; compensate so the visual center hits (cx, cy)
    x = cx - w / 2 - bbox[0]
    y = cy - h / 2 - bbox[1]
    draw.text((x, y), text, font=font, fill=fill)


def render_banner(path: Path, width: int, height: int) -> None:
    scale = width / 1100
    img = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(img)

    # Canvas sizes chosen so phone (~370 CSS px ≈ 1/3 of 1100) still
    # lands near 12pt for the kicker and tagline.
    kicker_font = load(SANS, max(1, round(36 * scale)))
    word_font = load(SERIF, max(1, round(58 * scale)))
    tag_font = load(SERIF_ITALIC, max(1, round(32 * scale)))

    rule_w = round(780 * scale)
    rule_h = max(1, round(1 * scale))
    cx = width / 2
    mid = height / 2
    top_rule_y = round(22 * scale)
    bottom_rule_y = height - round(22 * scale) - rule_h
    kicker_cy = round(54 * scale)
    word_cy = mid + round(2 * scale)
    tag_cy = height - round(52 * scale)

    x0 = (width - rule_w) // 2
    draw.rectangle([x0, top_rule_y, x0 + rule_w, top_rule_y + rule_h - 1], fill=BORDER)
    draw.rectangle(
        [x0, bottom_rule_y, x0 + rule_w, bottom_rule_y + rule_h - 1], fill=BORDER
    )

    draw_centered(draw, "A SEWING JOURNAL", kicker_font, MUTED, cx, kicker_cy)
    draw_centered(draw, "tiny cloth", word_font, ACCENT, cx, word_cy)
    draw_centered(draw, "notes, patterns, and lessons", tag_font, MUTED, cx, tag_cy)

    img.save(path, format="PNG", optimize=True)
    print(f"Wrote {path.name} ({width}×{height})")


def render_wordmark(path: Path, width: int = 1344, height: int = 256) -> None:
    img = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(img)

    kicker_font = load(SANS, 28)
    word_font = load(SERIF, 84)
    cx = width / 2

    draw_centered(draw, "A SEWING JOURNAL", kicker_font, MUTED, cx, height * 0.36)
    draw_centered(draw, "tiny cloth", word_font, ACCENT, cx, height * 0.62)

    img.save(path, format="PNG", optimize=True)
    print(f"Wrote {path.name} ({width}×{height})")


def main() -> None:
    render_banner(OUT / "email-banner.png", 1100, 220)
    render_banner(OUT / "email-banner@2x.png", 2200, 440)
    render_wordmark(OUT / "wordmark.png")


if __name__ == "__main__":
    main()
