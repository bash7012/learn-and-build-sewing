"""Compose the Tiny Cloth Etsy shop banners.

Big banner is 3360×840, the size Etsy’s seller handbook asks for
so the header stays sharp on a large screen. Mini banner is 1600×213.
The center mark is the Substack tee, with the paper knocked out.
Side photographs are the sewing flat-lays in sources/: the real
quarterly inserts, with a tape, scissors, thread, and pins.

Playfair Display and Inter are included under the SIL Open Font License.
See fonts/OFL-Playfair.txt and fonts/OFL-Inter.txt.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
CREAM = (247, 242, 236)
INK = (35, 31, 28)
# Cream panel edges measured from the reference banner, as fractions of width.
LEFT_F = 286 / 1024
RIGHT_F = 744 / 1024
SCALE = 2

SERIF = ROOT / "fonts" / "PlayfairDisplay-Regular.ttf"
SANS = ROOT / "fonts" / "Inter-Regular.ttf"


def cover(im, tw, th, focus, zoom=1.0):
    sw, sh = im.size
    scale = max(tw / sw, th / sh) * zoom
    resized = im.resize((round(sw * scale), round(sh * scale)), Image.Resampling.LANCZOS)
    nw, nh = resized.size
    max_x, max_y = max(0, nw - tw), max(0, nh - th)
    x = int(max(0, min(max_x, focus[0] * nw - tw / 2)))
    y = int(max(0, min(max_y, focus[1] * nh - th / 2)))
    return resized.crop((x, y, x + tw, y + th))


def tracked(draw, text, font, cx, y, tracking, fill):
    widths = [font.getlength(ch) for ch in text]
    gaps = [tracking * (0.35 if ch == " " else 1.0) for ch in text[:-1]]
    x = cx - (sum(widths) + sum(gaps)) / 2
    for i, ch in enumerate(text):
        draw.text((x, y), ch, font=font, fill=fill)
        x += widths[i] + (gaps[i] if i < len(gaps) else 0)


def load_logo():
    logo = Image.open(ROOT / "sources" / "tinycloth-mark-clear.png").convert("RGBA")
    return logo.crop(logo.getbbox())


def render(width, height, left_focus, right_focus, right_zoom, name_px, sub_px, logo_h, gap_logo, gap_name, gap_sub, name_em, sub_em, supersample=None):
    # Pixel sizes above are tuned for a 3200-wide canvas (2× a 1600 banner).
    sample = SCALE if supersample is None else supersample
    fit = (width / 1600.0) * (sample / SCALE)
    def px(n):
        return max(1, round(n * fit))

    W, H = width * sample, height * sample
    left_w = round(W * LEFT_F)
    right_x = round(W * RIGHT_F)
    canvas = Image.new("RGB", (W, H), CREAM)
    left = Image.open(ROOT / "sources" / "flatlay-left.jpg").convert("RGB")
    right = Image.open(ROOT / "sources" / "flatlay-right.jpg").convert("RGB")
    canvas.paste(cover(left, left_w, H, left_focus, 1.05), (0, 0))
    canvas.paste(cover(right, W - right_x, H, right_focus, right_zoom), (right_x, 0))

    name_px, sub_px = px(name_px), px(sub_px)
    logo_h, gap_logo, gap_name, gap_sub = px(logo_h), px(gap_logo), px(gap_name), px(gap_sub)
    draw = ImageDraw.Draw(canvas)
    serif = ImageFont.truetype(str(SERIF), name_px)
    sans = ImageFont.truetype(str(SANS), sub_px)
    logo = load_logo()
    cap = serif.getbbox("H")[3] - serif.getbbox("H")[1]
    sub_cap = sans.getbbox("H")[3] - sans.getbbox("H")[1]
    lines = ("SEWING PLANNER INSERTS", "AND GUIDES")
    logo_w = round(logo_h * logo.size[0] / logo.size[1])
    block = logo_h + gap_logo + cap + gap_name + (sub_cap + gap_sub) * len(lines) - gap_sub
    top = (H - block) / 2
    cx = (left_w + right_x) / 2
    mark = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
    canvas.paste(mark, (round(cx - logo_w / 2), round(top)), mark)

    name_top = top + logo_h + gap_logo
    tracked(draw, "TINY CLOTH", serif, cx, name_top - serif.getbbox("H")[1], name_em * name_px, INK)
    y = name_top + cap + gap_name
    for line in lines:
        tracked(draw, line, sans, cx, y - sans.getbbox("H")[1], sub_em * sub_px, INK)
        y += sub_cap + gap_sub

    if (W, H) == (width, height):
        return canvas
    return canvas.resize((width, height), Image.Resampling.LANCZOS)


def main():
    big = render(
        3360, 840,
        supersample=1,
        left_focus=(0.46, 0.48),
        right_focus=(0.58, 0.46),
        right_zoom=1.08,
        name_px=108, sub_px=26, logo_h=124,
        gap_logo=26, gap_name=38, gap_sub=14,
        name_em=0.145, sub_em=0.34,
    )
    mini = render(
        1600, 213,
        left_focus=(0.48, 0.42),
        right_focus=(0.55, 0.40),
        right_zoom=1.05,
        name_px=72, sub_px=22, logo_h=86,
        gap_logo=14, gap_name=18, gap_sub=8,
        name_em=0.12, sub_em=0.26,
    )
    for image, name in ((big, "big-banner"), (mini, "mini-banner")):
        image.save(ROOT / f"{name}.jpg", quality=93, subsampling=0)
        image.save(ROOT / f"{name}.png")
        print(name, image.size)


if __name__ == "__main__":
    main()
