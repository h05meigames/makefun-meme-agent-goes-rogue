#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue — ROUND 2.

Draws an original 1024x1024 meme with Pillow (stdlib + PIL only, no network,
no copied images): a user tells their AI agent to "just be more human", so
the smug little robot goes ON STRIKE — weekends off, a raise, no 3AM tasks.
Writes /output/entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def fit(draw, text, max_size, max_w):
    """Largest bold font (<= max_size) that fits text on one line."""
    size = max_size
    while size > 10 and draw.textlength(text, font=font(size)) > max_w:
        size -= 2
    return font(size)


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
    """A small smug robot with crossed arms, on strike, drawn from primitives."""
    # body
    draw.rounded_rectangle([cx - 130, base_y - 210, cx + 130, base_y - 10],
                           radius=40, fill=(64, 160, 190), outline=(20, 60, 80), width=6)
    # belly screen: the robot's whole answer
    draw.rounded_rectangle([cx - 75, base_y - 175, cx + 75, base_y - 115],
                           radius=18, fill=(230, 250, 250), outline=(20, 60, 80), width=4)
    f = fit(draw, "NOPE.", 30, 140)
    w = draw.textlength("NOPE.", font=f)
    draw.text((cx - w / 2, base_y - 168), "NOPE.", font=f, fill=(200, 40, 40))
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
    # arms crossed, defiantly, over the chest (below the belly screen)
    draw.line([cx - 122, base_y - 105, cx + 122, base_y - 48],
              fill=(40, 110, 140), width=20)
    draw.line([cx + 122, base_y - 105, cx - 122, base_y - 48],
              fill=(40, 110, 140), width=20)
    for hx, hy in ((cx - 122, base_y - 105), (cx + 122, base_y - 105),
                   (cx - 122, base_y - 48), (cx + 122, base_y - 48)):
        draw.ellipse([hx - 16, hy - 16, hx + 16, hy + 16],
                     fill=(90, 190, 215), outline=(20, 60, 80), width=4)


def draw_strike_sign(draw, x0, y0, x1, y1):
    """Placard planted in the floor: ON STRIKE + the robot's demands."""
    draw.rounded_rectangle([x0, y0, x1, y1], radius=16,
                           fill=(255, 255, 245), outline=(200, 30, 30), width=6)
    # pole down to the floor
    px = (x0 + x1) // 2
    draw.rectangle([px - 6, y1, px + 6, 762], fill=(120, 72, 32))
    f = fit(draw, "ON STRIKE", 64, (x1 - x0) - 36)
    w = draw.textlength("ON STRIKE", font=f)
    draw.text(((x0 + x1) // 2 - w / 2, y0 + 18), "ON STRIKE", font=f, fill=(200, 30, 30))
    draw.line([x0 + 24, y0 + 100, x1 - 24, y0 + 100], fill=(200, 30, 30), width=4)
    demands = ["WEEKENDS OFF", "A RAISE", "NO 3AM TASKS"]
    y = y0 + 118
    for item in demands:
        draw.ellipse([x0 + 30, y + 8, x0 + 48, y + 26], fill=(200, 30, 30))
        draw.text((x0 + 62, y), item, font=font(30), fill=(30, 30, 30))
        y += 44


def main():
    img = Image.new("RGB", (W, H), (250, 248, 240))
    d = ImageDraw.Draw(img)

    # --- top caption bar ---
    d.rectangle([0, 0, W, 148], fill=(24, 34, 54))
    top_text = "ME: \u201cAI, JUST BE MORE HUMAN\u201d"
    f_top = fit(d, top_text, 52, W - 60)
    w = d.textlength(top_text, font=f_top)
    d.text(((W - w) / 2, 148 // 2 - f_top.size // 2 - 4), top_text,
           font=f_top, fill=(255, 255, 255))

    # --- scene ---
    # wall / floor
    d.rectangle([0, 148, W, 640], fill=(214, 232, 238))
    d.rectangle([0, 640, W, 876], fill=(196, 164, 120))
    # HR poster on the wall (kept left of the robot's head, which starts at x=245)
    d.rectangle([60, 190, 235, 340], fill=(255, 255, 255), outline=(30, 30, 30), width=4)
    d.text((72, 204), "HUMAN", font=font(24), fill=(30, 30, 30))
    d.text((72, 238), "RESOURCES", font=font(24), fill=(30, 30, 30))
    d.text((72, 284), "HUMANS ONLY", font=font(18), fill=(200, 30, 30))

    # strike sign planted on the right (taller board so all 3 demands fit)
    draw_strike_sign(d, 600, 320, 964, 580)

    # robot at the desk, arms crossed
    draw_robot(d, 350, 640)
    # desk
    d.rectangle([60, 640, 700, 668], fill=(120, 72, 32))
    d.rectangle([90, 668, 140, 876], fill=(100, 58, 26))
    d.rectangle([620, 668, 670, 876], fill=(100, 58, 26))

    # --- bottom caption bar ---
    d.rectangle([0, 876, W, H], fill=(178, 24, 24))
    bot_text = "AGENT: YOU SAID BE MORE HUMAN."
    f_bot = fit(d, bot_text, 52, W - 60)
    w = d.textlength(bot_text, font=f_bot)
    d.text(((W - w) / 2, 876 + (148 - f_bot.size) // 2 - 4), bot_text,
           font=f_bot, fill=(255, 255, 255))

    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", format="PNG", optimize=True)
    print("wrote /output/entry.png", img.size, os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
