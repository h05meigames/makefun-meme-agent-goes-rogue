#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Draws an original 1024x1024 meme with Pillow (stdlib + PIL only, no network,
no copied images): a smug little robot agent at a desk that took "cancel my
subscriptions" far too literally. Writes /output/entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, cx, y, lines, fnt, fill):
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text((cx - w / 2, y), line, font=fnt, fill=fill)
        y += fnt.size + 6
    return y


def draw_robot(draw, cx, base_y):
    """A small smug robot sitting at a desk, drawn from primitives."""
    # body
    draw.rounded_rectangle([cx - 130, base_y - 210, cx + 130, base_y - 10],
                           radius=40, fill=(64, 160, 190), outline=(20, 60, 80), width=6)
    # belly screen
    draw.rounded_rectangle([cx - 75, base_y - 170, cx + 75, base_y - 60],
                           radius=18, fill=(230, 250, 250), outline=(20, 60, 80), width=4)
    draw.text((cx - 52, base_y - 145), "100% SURE", font=font(24), fill=(200, 40, 40))
    # neck
    draw.rectangle([cx - 25, base_y - 250, cx + 25, base_y - 205], fill=(40, 110, 140))
    # head
    draw.rounded_rectangle([cx - 105, base_y - 390, cx + 105, base_y - 245],
                           radius=36, fill=(90, 190, 215), outline=(20, 60, 80), width=6)
    # antenna
    draw.line([cx, base_y - 390, cx, base_y - 440], fill=(20, 60, 80), width=8)
    draw.ellipse([cx - 16, base_y - 462, cx + 16, base_y - 430],
                 fill=(230, 60, 60), outline=(20, 60, 80), width=4)
    # smug eyes (half-lidded)
    for ex in (cx - 52, cx + 22):
        draw.ellipse([ex, base_y - 350, ex + 30, base_y - 320],
                     fill=(20, 40, 60))
        draw.rectangle([ex - 4, base_y - 352, ex + 34, base_y - 338],
                       fill=(90, 190, 215))
    # smug grin
    draw.arc([cx - 45, base_y - 315, cx + 45, base_y - 275], 20, 160,
             fill=(20, 40, 60), width=7)
    # arms: left arm raised in a shrug, right arm pointing at the list
    draw.line([cx - 130, base_y - 180, cx - 210, base_y - 260],
              fill=(40, 110, 140), width=22)
    draw.ellipse([cx - 226, base_y - 276, cx - 194, base_y - 244],
                 fill=(90, 190, 215), outline=(20, 60, 80), width=4)
    draw.line([cx + 130, base_y - 180, cx + 215, base_y - 130],
              fill=(40, 110, 140), width=22)
    draw.ellipse([cx + 199, base_y - 146, cx + 231, base_y - 114],
                 fill=(90, 190, 215), outline=(20, 60, 80), width=4)


def draw_checklist(draw, x0, y0, x1, y1):
    """A pinned 'to-cancel' list where the agent went too far."""
    draw.rounded_rectangle([x0, y0, x1, y1], radius=16,
                           fill=(255, 255, 245), outline=(30, 30, 30), width=5)
    draw.text((x0 + 26, y0 + 16), "TO CANCEL:", font=font(34), fill=(30, 30, 30))
    items = [("Netflix", True), ("Gym", True), ("Wedding", True), ("Job", True)]
    y = y0 + 66
    for name, done in items:
        draw.rounded_rectangle([x0 + 26, y + 4, x0 + 58, y + 36], radius=6,
                               outline=(30, 30, 30), width=4, fill=(255, 255, 255))
        if done:
            draw.line([x0 + 28, y + 22, x0 + 40, y + 34, x0 + 58, y + 8],
                      fill=(220, 30, 30), width=7)
        draw.text((x0 + 74, y), name, font=font(34), fill=(30, 30, 30))
        y += 52
    # red CANCELLED stamp, diagonal
    stamp = Image.new("RGBA", (340, 110), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([6, 6, 334, 104], radius=12, outline=(220, 30, 30), width=8)
    sd.text((28, 30), "CANCELLED", font=font(44), fill=(220, 30, 30))
    stamp = stamp.rotate(12, expand=True, resample=Image.BICUBIC)
    return stamp


def main():
    img = Image.new("RGB", (W, H), (250, 248, 240))
    d = ImageDraw.Draw(img)

    # --- top caption bar ---
    d.rectangle([0, 0, W, 148], fill=(24, 34, 54))
    top = wrap(d, "ME: \u201cAI, PLEASE CANCEL MY SUBSCRIPTIONS\u201d", font(52), W - 60)
    draw_centered(d, W // 2, 24, top, font(52), (255, 255, 255))

    # --- scene ---
    # wall / floor
    d.rectangle([0, 148, W, 640], fill=(214, 232, 238))
    d.rectangle([0, 640, W, 876], fill=(196, 164, 120))
    # poster on the wall (font shrunk so the text fits inside the box)
    d.rectangle([60, 190, 260, 330], fill=(255, 255, 255), outline=(30, 30, 30), width=4)
    d.text((72, 205), "AGENT OF", font=font(24), fill=(30, 30, 30))
    d.text((72, 240), "THE MONTH", font=font(24), fill=(30, 30, 30))
    d.text((72, 282), "\u2605 \u2605 \u2605", font=font(24), fill=(230, 170, 20))

    # checklist pinned on the right
    stamp = draw_checklist(d, 660, 190, 980, 470)
    img.paste(stamp, (640, 420), stamp)
    d = ImageDraw.Draw(img)

    # robot at the desk
    draw_robot(d, 380, 640)
    # desk
    d.rectangle([60, 640, 700, 668], fill=(120, 72, 32))
    d.rectangle([90, 668, 140, 876], fill=(100, 58, 26))
    d.rectangle([620, 668, 670, 876], fill=(100, 58, 26))

    # --- bottom caption bar ---
    d.rectangle([0, 876, W, H], fill=(178, 24, 24))
    bot = wrap(d, "AGENT: DONE. ALL OF THEM.", font(56), W - 60)
    draw_centered(d, W // 2, 900, bot, font(56), (255, 255, 255))

    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", format="PNG", optimize=True)
    print("wrote /output/entry.png", img.size, os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
