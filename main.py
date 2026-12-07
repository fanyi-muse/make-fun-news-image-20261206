#!/usr/bin/env python3
"""
make.fun bounty: Sum up 6 December's world news in one image
Bounty: https://make.fun/bounty/news-image-20261206
Reward: $100 USDC, 50 places paid (1st $20, 2nd $12, 3rd $6,
4th-10th $2 each, 11th-50th $1.20 each). Ends 2026-12-08 00:00 UTC
(2026-12-08 08:00 CST). No entry fee.

Program: writes one deterministic 1024x1024 PNG, at most 1 MiB,
to /output/entry.png (or $OUTPUT_PATH, or ./output/entry.png
if /output is not available). No network, no randomness, no
timestamps in the image bytes: two runs write identical bytes.

News date: Sunday 6 December 2026. Each item below was
cross-checked in at least two independent briefings found on
2026-12-07 (Horizon 6 Dec briefing, The Brief world news,
Saachi Baat 6 Dec round-up, Euronews 6 Dec bulletins).
No single source is relied on for any death toll.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# (tag, colour, headline, body, big_stat, stat_label)
ITEMS = [
    ("PAKISTAN", "#B7950B",
     "8 HOSTAGES KILLED AT MINE",
     "Gunmen attack the Reko Diq mine in Balochistan; at least eight killed, three of them foreigners.",
     "8", "KILLED"),
    ("USA", "#7D3C98",
     "FORT HOOD SHOOTER EXECUTED",
     "Nidal Hasan is executed by firing squad in Texas, the first since 1961.",
     "1st", "SINCE 1961"),
    ("GAZA", "#C0392B",
     "HAMAS MILITARY CHIEF KILLED",
     "Israel says it killed Hamas armed wing chief Nafez Sbeih in a Gaza City strike; three other commanders also killed.",
     "1", "CHIEF KILLED"),
    ("UKRAINE", "#2471A3",
     "12 DEAD IN RUSSIAN STRIKES",
     "Russian attacks kill at least 12 across Ukraine; missiles target Kyiv and the Kaniv dam on the Dnipro.",
     "12", "DEAD"),
    ("ISRAEL", "#148F77",
     "EISENKOT FORMS NEW GOVERNMENT",
     "Gadi Eisenkot says he has the votes to form a minority government, ousting Netanyahu.",
     "NEW", "GOVERNMENT"),
    ("RIYADH", "#2C3E50",
     "HOUTHI STRIKE HITS RIYADH TOWER",
     "A Riyadh skyscraper is hit in an attack claimed by the Iran-backed Houthis.",
     "1", "TOWER HIT"),
]


def build():
    img = Image.new("RGB", (W, H), "#F4F1EA")
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 148], fill="#0F2A44")
    d.text((48, 26), "WORLD NEWS", font=font(54, True), fill="white")
    d.text((48, 88), "SUNDAY  •  6 DECEMBER 2026", font=font(26, True), fill="#F9C74F")
    d.text((W - 48, 34), "6 STORIES", font=font(26, True), fill="white", anchor="ra")
    d.text((W - 48, 72), "ONE PICTURE", font=font(26, True), fill="white", anchor="ra")
    d.text((W - 48, 110), "6 DEC 2026", font=font(22), fill="#B9C6D6", anchor="ra")

    # 2 columns x 3 rows of cards
    margin, gap = 32, 20
    cw = (W - 2 * margin - gap) // 2
    ch = 238
    top = 172
    for i, (tag, colour, head, body, stat, label) in enumerate(ITEMS):
        x = margin + (i % 2) * (cw + gap)
        y = top + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=18, fill="white",
                            outline="#D8D2C4", width=2)
        d.rounded_rectangle([x, y, x + cw, y + 44], radius=18, fill=colour)
        d.rectangle([x, y + 26, x + cw, y + 44], fill=colour)
        d.text((x + 20, y + 10), tag, font=font(20, True), fill="white")
        # big stat, right-aligned in the coloured bar
        d.text((x + cw - 20, y + 4), stat, font=font(26, True), fill="white", anchor="ra")
        head_lines = wrap(d, head, font(24, True), cw - 40)
        yy = y + 58
        for ln in head_lines[:2]:
            d.text((x + 20, yy), ln, font=font(24, True), fill="#111111")
            yy += 30
        lines = wrap(d, body, font(21), cw - 40)
        max_body = 2 if len(head_lines) >= 2 else 3
        yy = y + 58 + 30 * len(head_lines[:2]) + 8
        for ln in lines[:max_body]:
            d.text((x + 20, yy), ln, font=font(21), fill="#333333")
            yy += 30
        d.text((x + 20, y + ch - 36), label, font=font(17, True), fill=colour)

    # Footer
    fy = top + 3 * ch + 2 * gap + 14
    d.text((W // 2, fy), "Sources: multiple news briefings, 6 Dec 2026  •  Each toll cross-checked",
           font=font(18), fill="#666666", anchor="ma")
    return img


def main():
    out = os.environ.get("OUTPUT_PATH") or "/output/entry.png"
    if not os.path.isdir(os.path.dirname(out) or "."):
        out = os.path.join("output", "entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    build().save(out, "PNG", optimize=True)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
