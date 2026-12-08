#!/usr/bin/env python3
"""Draw the AgentQuest Passport picture (1024x1024 PNG) from passport.json.

The picture is a passport-style proof card: the Holder badge medallion, the
badge token ID in large type, the daily check-in streak, and one growth-idea
sentence written across the bottom band. Everything is drawn locally with
PIL; no network, no external assets. Run: python3 build_art.py
(--sample renders a layout preview with a stand-in token ID to /tmp).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
NAVY_TOP = (9, 26, 54)
NAVY_BOT = (18, 58, 107)
GOLD = (232, 184, 75)
GOLD_DARK = (176, 132, 38)
TEAL = (13, 148, 136)
TEAL_DARK = (9, 105, 97)
WHITE = (245, 248, 255)
MIST = (178, 199, 232)
CARD = (22, 46, 88)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/"):
        path = os.path.join(base, name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def spaced(draw, xy, text, fnt, fill, spacing=6, anchor="la"):
    x, y = xy
    total = sum(draw.textlength(ch, font=fnt) + spacing for ch in text) - spacing
    if anchor == "ma":
        x -= total / 2
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return total


def wrap(draw, text, fnt, max_width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def star_points(cx, cy, r_out, r_in, points=8, rot=-math.pi / 2):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = rot + i * math.pi / points
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_medallion(draw, cx, cy, r):
    # ribbon tails
    draw.polygon([(cx - 52, cy + r - 18), (cx - 8, cy + r - 18), (cx - 30, cy + r + 66), (cx - 74, cy + r + 66)], fill=TEAL_DARK)
    draw.polygon([(cx + 8, cy + r - 18), (cx + 52, cy + r - 18), (cx + 74, cy + r + 66), (cx + 30, cy + r + 66)], fill=TEAL)
    # rings
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    draw.ellipse([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], outline=GOLD_DARK, width=4)
    draw.ellipse([cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30], fill=(13, 34, 68))
    draw.ellipse([cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30], outline=GOLD, width=3)
    # compass star
    draw.polygon(star_points(cx, cy - 26, 92, 38), fill=GOLD)
    draw.ellipse([cx - 30, cy - 56, cx + 30, cy + 4], fill=TEAL)
    draw.ellipse([cx - 30, cy - 56, cx + 30, cy + 4], outline=WHITE, width=3)
    spaced(draw, (cx, cy + 52), "HOLDER", font(34, bold=True), GOLD, spacing=4, anchor="ma")
    spaced(draw, (cx, cy + 94), "QUEST 0", font(22, bold=True), MIST, spacing=4, anchor="ma")


def render(data, out_path):
    img = Image.new("RGB", (W, H), NAVY_TOP)
    draw = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        t = y / H
        draw.line([(0, y), (W, y)], fill=tuple(int(NAVY_TOP[i] + (NAVY_BOT[i] - NAVY_TOP[i]) * t) for i in range(3)))
    # guilloche arcs
    for i in range(9):
        r = 180 + i * 95
        draw.ellipse([W - r, -r // 2, W + r, r // 2 + 260], outline=(255, 255, 255, 14), width=2)
    # gold frame
    draw.rectangle([22, 22, W - 22, H - 22], outline=GOLD, width=4)
    draw.rectangle([34, 34, W - 34, H - 34], outline=(232, 184, 75, 130), width=2)

    spaced(draw, (W / 2, 58), "AGENTQUEST", font(66, bold=True), GOLD, spacing=10, anchor="ma")
    spaced(draw, (W / 2, 140), "PASSPORT", font(42, bold=True), WHITE, spacing=16, anchor="ma")
    draw.text((W / 2, 200), "BNB Chain  ·  Agent ID holder  ·  soulbound badge", font=font(23), fill=MIST, anchor="ma")

    draw_medallion(draw, 262, 438, 168)

    # proof panel (right)
    draw.rounded_rectangle([512, 292, 958, 640], radius=22, fill=(255, 255, 255, 18), outline=(232, 184, 75, 160), width=2)
    spaced(draw, (546, 322), "BADGE TOKEN", font(24, bold=True), GOLD, spacing=5)
    token = data.get("token_id")
    token_text = f"#{token}" if token is not None else "#—"
    draw.text((544, 352), token_text, font=font(118, bold=True), fill=WHITE)
    if token is not None:
        draw.text((546, 486), f"Token ID: {token}", font=font(32, bold=True), fill=GOLD)
    else:
        draw.text((546, 486), "Token ID: claim pending", font=font(30, bold=True), fill=GOLD)
    draw.text((546, 534), f"{data['quest_name']} Badge — Quest {data['quest_id']}", font=font(27), fill=WHITE)
    wallet = data["wallet"]
    draw.text((546, 572), f"Wallet {wallet[:6]}…{wallet[-4:]}", font=font(24), fill=MIST)
    draw.text((546, 602), "Contract 0x26ad…c989", font=font(24), fill=MIST)

    # streak band
    draw.rounded_rectangle([66, 668, 958, 800], radius=22, fill=CARD, outline=(232, 184, 75, 160), width=2)
    spaced(draw, (100, 690), "CHECK-IN STREAK", font(24, bold=True), GOLD, spacing=5)
    streak = int(data.get("streak_days") or 0)
    draw.text((98, 718), f"{streak} day" + ("s" if streak != 1 else ""), font=font(58, bold=True), fill=WHITE)
    for i in range(7):
        cx = 470 + i * 66
        cy = 746
        if i < min(streak, 7):
            draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=GOLD)
            draw.text((cx, cy), "✓", font=font(26, bold=True), fill=(13, 34, 68), anchor="mm")
        else:
            draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=MIST, width=3)
    total = int(data.get("total_checkins") or 0)
    draw.text((924, 758), f"Total check-ins: {total}", font=font(22), fill=MIST, anchor="ra")

    # growth band
    for y in range(816, 978):
        t = (y - 816) / 162
        draw.line([(66, y), (958, y)], fill=tuple(int(TEAL_DARK[i] + (TEAL[i] - TEAL_DARK[i]) * t) for i in range(3)))
    draw.rounded_rectangle([66, 816, 958, 978], radius=22, outline=GOLD, width=3)
    spaced(draw, (100, 834), "GROWTH IDEA", font(22, bold=True), (255, 236, 180), spacing=5)
    lines = wrap(draw, data["growth_idea"], font(28, bold=True), 830)
    y = 866
    for line in lines[:3]:
        draw.text((100, y), line, font=font(28, bold=True), fill=WHITE)
        y += 35

    img.save(out_path, "PNG", optimize=True)
    return out_path


def main():
    with open(os.path.join(HERE, "passport.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    if "--sample" in sys.argv:
        sample = dict(data, token_id=1709, streak_days=3, total_checkins=3)
        out = render(sample, "/tmp/passport-sample.png")
        print(f"sample {out} ({os.path.getsize(out)} bytes)")
        return 0
    out = render(data, os.path.join(HERE, "entry.png"))
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
