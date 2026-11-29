"""Build-time renderer for the news-image-20261128 entry.

Draws entry.png (1024x1024) from news_data.py with Pillow. This script
runs only while building the entry; the submitted program (main.py)
ships the rendered PNG and copies it into place, so the grading
sandbox needs nothing beyond the Python standard library.
"""

from PIL import Image, ImageDraw, ImageFont

import news_data

W = 1024
H = 1024
MARGIN = 30

BG = (247, 243, 234)
INK = (24, 24, 28)
ACCENT = (179, 35, 42)
CARD_BG = (255, 253, 248)
CARD_EDGE = (203, 196, 178)
TAG_BG = (24, 24, 28)
TAG_FG = (247, 243, 234)
SUMMARY = (62, 60, 56)
BRIEF_INK = (38, 37, 34)

FONT_DIR = "/usr/share/fonts/truetype/noto"
F_BLACK = FONT_DIR + "/NotoSans-Bold.ttf"
F_BOLD = FONT_DIR + "/NotoSans-Bold.ttf"
F_SEMI = FONT_DIR + "/NotoSans-SemiBold.ttf"
F_REG = FONT_DIR + "/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap by pixel width."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_header(draw):
    draw.rectangle([0, 0, W, 10], fill=ACCENT)
    y = 22
    draw.text((MARGIN, y), news_data.TITLE, font=font(F_BOLD, 23), fill=ACCENT)
    y += 32
    draw.text(
        (MARGIN, y),
        "Saturday 28 November 2026",
        font=font(F_BLACK, 52),
        fill=INK,
    )
    y += 64
    draw.text((MARGIN, y), news_data.SUBTITLE, font=font(F_SEMI, 19), fill=SUMMARY)
    y += 30
    draw.line([MARGIN, y, W - MARGIN, y], fill=INK, width=3)
    return y + 12


def draw_cards(draw, top):
    cols = 3
    rows = 4
    gap = 10
    card_w = (W - 2 * MARGIN - (cols - 1) * gap) // cols
    card_h = 120
    for idx, (tag, headline, summary, source) in enumerate(news_data.MAIN):
        col = idx % cols
        row = idx // cols
        x = MARGIN + col * (card_w + gap)
        y = top + row * (card_h + gap)
        draw.rounded_rectangle(
            [x, y, x + card_w, y + card_h], radius=8, fill=CARD_BG, outline=CARD_EDGE, width=1
        )
        # Section tag chip
        tag_f = font(F_BOLD, 12)
        tw = draw.textlength(tag, font=tag_f)
        draw.rounded_rectangle([x + 10, y + 9, x + 18 + tw, y + 29], radius=5, fill=TAG_BG)
        draw.text((x + 14, y + 12), tag, font=tag_f, fill=TAG_FG)
        src = "(" + source + ")"
        sw = draw.textlength(src, font=font(F_REG, 11))
        draw.text((x + card_w - 10 - sw, y + 12), src, font=font(F_REG, 11), fill=SUMMARY)
        # Headline
        hy = y + 34
        for line in wrap(draw, headline, font(F_BOLD, 16), card_w - 20)[:2]:
            draw.text((x + 10, hy), line, font=font(F_BOLD, 16), fill=INK)
            hy += 19
        # Summary (kept inside the card: 3 lines of 13px from y+74)
        sy = y + 74
        for line in wrap(draw, summary, font(F_REG, 12), card_w - 20)[:3]:
            draw.text((x + 10, sy), line, font=font(F_REG, 12), fill=SUMMARY)
            sy += 13
    return top + rows * card_h + (rows - 1) * gap + 14


def draw_briefs(draw, top):
    draw.line([MARGIN, top, W - MARGIN, top], fill=INK, width=3)
    top += 10
    draw.text(
        (MARGIN, top), "AROUND THE WORLD IN BRIEF", font=font(F_BOLD, 20), fill=ACCENT
    )
    top += 32
    col_w = (W - 2 * MARGIN - 24) // 2
    line_h = 12
    f_brief = ImageFont.truetype(F_REG, 10)
    half = (len(news_data.BRIEFS) + 1) // 2
    for col_idx, chunk in enumerate(
        (news_data.BRIEFS[:half], news_data.BRIEFS[half:])
    ):
        x = MARGIN + col_idx * (col_w + 24)
        y = top
        for text, source in chunk:
            line = "• " + text + " (" + source + ")"
            for piece in wrap(draw, line, f_brief, col_w):
                draw.text((x, y), piece, font=f_brief, fill=BRIEF_INK)
                y += line_h
    return y


def draw_footer(draw, top):
    top = max(top + 6, H - 44)
    draw.line([MARGIN, top, W - MARGIN, top], fill=CARD_EDGE, width=1)
    draw.text(
        (MARGIN, top + 8), news_data.FOOTER, font=font(F_REG, 11), fill=SUMMARY
    )


def render(path):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    y = draw_header(draw)
    y = draw_cards(draw, y)
    y = draw_briefs(draw, y)
    draw_footer(draw, y)
    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    render("entry.png")
    print("wrote entry.png")
