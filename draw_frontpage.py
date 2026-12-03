#!/usr/bin/env python3
"""Draw the front page of THE GLOBAL LEDGER for Thursday 3 December 2026.

Pure Pillow drawing: masthead, lead story, and five more stories from the
day's verified news. Writes entry.png (1024x1024) next to this script.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
NAVY = (26, 47, 90)
RED = (163, 22, 33)
GREY = (90, 86, 76)
GREEN = (34, 120, 70)
LIGHT_RULE = (180, 172, 150)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, max_size, width):
    """Largest font size (<= max_size) at which `text` fits `width`."""
    size = max_size
    while size > 10 and draw.textlength(text, font=font(path, size)) > width:
        size -= 1
    return font(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words, line = para.split(), ""
        for w in words:
            trial = (line + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = w
        if line:
            lines.append(line)
    return lines


def para(draw, xy, text, fnt, width, leading, fill=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def centered(draw, y, text, fnt, fill=INK, cx=W // 2):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    cw = W - 2 * mx

    # ---------- masthead ----------
    y = 20
    small = font(SANS_B, 14)
    d.text((mx, y), "THE WORLD IN ONE PAGE", font=small, fill=GREY)
    right = "EST. MMXXVI  •  LONDON — NEW YORK — SINGAPORE"
    d.text((W - mx - d.textlength(right, font=small), y), right, font=small, fill=GREY)
    y += 22
    rule(d, mx, W - mx, y, 3)
    y += 8
    mast = fit(d, "THE GLOBAL LEDGER", SERIF_B, 84, cw)
    y = centered(d, y, "THE GLOBAL LEDGER", mast)
    y += 0
    rule(d, mx, W - mx, y, 3)
    y += 6
    y = centered(d, y, "THURSDAY, 3 DECEMBER 2026", font(SERIF_B, 25))
    y += 0
    sub = "No. 337  •  PRICE: ONE DAY'S NEWS  •  THE DAY, IN FULL, ON ONE PAGE"
    y = centered(d, y, sub, font(SANS, 14), fill=GREY)
    y += 4
    rule(d, mx, W - mx, y, 2)

    # ---------- lead story: Buffett ----------
    y += 10
    d.text((mx, y), "THE ORACLE OF OMAHA  •  1930–2026", font=font(SANS_B, 16), fill=RED)
    y += 23
    lead_head = fit(d, "BUFFETT DEAD AT 96", SERIF_B, 74, cw)
    d.text((mx, y), "BUFFETT DEAD AT 96", font=lead_head, fill=INK)
    y += lead_head.size + 8
    deck = ("Tributes pour in for the investor who built Berkshire Hathaway into an "
            "empire — as his successor Greg Abel pledges the culture will endure.")
    y = para(d, (mx, y), deck, font(SERIF_I, 21), cw, 26) + 4

    # lead art (right) + lead body (left)
    art_x0, art_w = W - mx - 280, 280
    art_y0 = y
    cx, cy, r = art_x0 + 140, art_y0 + 88, 82
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=4)
    for k in (-46, -23, 0, 23, 46):
        d.ellipse([cx - r, cy - r + k, cx + r, cy + r + k], outline=NAVY, width=1)
    for rx in (30, 56, 76):
        d.ellipse([cx - rx, cy - r, cx + rx, cy + r], outline=NAVY, width=1)
    d.line([(cx - r, cy), (cx + r, cy)], fill=NAVY, width=1)
    base = art_y0 + 196
    bars = [22, 36, 32, 52, 48, 70, 80]
    bx = art_x0 + 8
    for h in bars:
        d.rectangle([bx, base - h, bx + 26, base], fill=GREEN)
        bx += 38
    d.line([(art_x0, base), (art_x0 + 272, base)], fill=INK, width=2)
    cap = "Berkshire Hathaway: from a struggling textile mill to an empire."
    y_cap = para(d, (art_x0, base + 6), cap, font(SERIF_I, 13), 272, 17, fill=GREY)

    body_w = art_x0 - mx - 22
    body = font(SERIF, 16)
    yb = y
    yb = para(d, (mx, yb),
              "Warren Buffett, the billionaire investor who built Berkshire Hathaway "
              "from a struggling textile maker into one of the world's biggest "
              "companies, died peacefully on Tuesday at 96, the company said.",
              body, body_w, 21) + 6
    yb = para(d, (mx, yb),
              "Tributes poured in from world leaders and corporate America for the "
              "\u201cOracle of Omaha\u201d. Berkshire said its chief executive, "
              "Greg Abel, would maintain the company's culture.",
              body, body_w, 21) + 6
    yb = para(d, (mx, yb),
              "Buffett stepped down as chief executive at the end of 2025 and as "
              "chairman in September. His fortune, put at more than $150 billion, "
              "and his plain-spoken annual letters made him a folk hero far beyond "
              "Wall Street.",
              body, body_w, 21)
    y = max(yb, y_cap) + 10
    rule(d, mx, W - mx, y, 2)

    # ---------- second story: Epstein bill ----------
    y += 10
    d.text((mx, y), "WASHINGTON", font=font(SANS_B, 15), fill=RED)
    y += 21
    ep = fit(d, "EPSTEIN FILES BILL REACHES TRUMP'S DESK", SERIF_B, 36, cw)
    d.text((mx, y), "EPSTEIN FILES BILL REACHES TRUMP'S DESK", font=ep, fill=INK)
    y += ep.size + 6
    y = para(d, (mx, y),
             "The Senate passed the Epstein Files Transparency Act II by unanimous "
             "consent on Wednesday, a day after the House approved it 419–4, sending "
             "the bill to President Donald Trump. The measure lets victims, state "
             "attorneys general and members of Congress sue the Justice Department "
             "over files it withholds, and lets victims demand their own complete "
             "files. Mr. Trump has 10 days, Sundays excluded, to sign or "
             "veto; if he does nothing, it becomes law.",
             font(SERIF, 16), cw, 21) + 8
    rule(d, mx, W - mx, y, 2)

    # ---------- two-column row ----------
    y += 10
    col_w = (cw - 24) // 2
    x2 = mx + col_w + 24
    d.line([(mx + col_w + 12, y), (mx + col_w + 12, y + 108)], fill=LIGHT_RULE, width=1)
    y1 = para(d, (mx, y), "NEPAL FLOOD TOLL NEARLY DOUBLES TO 5,366",
              font(SERIF_B, 22), col_w, 27)
    y1 = para(d, (mx, y1 + 3),
              "Nepal has nearly doubled the death toll from August's floods to "
              "5,366, declaring thousands of missing people dead.",
              font(SERIF, 14), col_w, 19)
    y2 = para(d, (x2, y), "STORM DROWNS 20,000 GAZA SHELTERS",
              font(SERIF_B, 22), col_w, 27)
    y2 = para(d, (x2, y2 + 3),
              "Severe weather has submerged 20,000 makeshift shelters housing "
              "displaced Palestinians in Gaza, the government said.",
              font(SERIF, 14), col_w, 19)
    y = max(y1, y2) + 10
    rule(d, mx, W - mx, y, 2)

    # ---------- bottom briefs: three columns ----------
    y += 10
    bw = (cw - 48) // 3
    briefs = [
        ("KIM MEETS XI IN BEIJING",
         "Kim Jong Un met Xi Jinping in Beijing on his first state visit to "
         "China, the two leaders pledging closer ties."),
        ("MICHAEL CAINE DEAD AT 93",
         "Sir Michael Caine, the two-time Oscar winner, star of "
         "\u201cZulu\u201d and \u201cThe Dark Knight\u201d, has died at 93."),
        ("PAPUA NEW GUINEA SAYS NO TO BOUGAINVILLE",
         "Papua New Guinea's parliament voted against Bougainville's bid for "
         "independence, keeping the region within the country."),
    ]
    ymax = y
    for i, (head, text) in enumerate(briefs):
        bx = mx + i * (bw + 24)
        if i:
            d.line([(bx - 12, y), (bx - 12, y + 96)], fill=LIGHT_RULE, width=1)
        yb = para(d, (bx, y), head, font(SERIF_B, 19), bw, 24)
        yb = para(d, (bx, yb + 3), text, font(SERIF, 13), bw, 18)
        ymax = max(ymax, yb)
    y = ymax + 6
    rule(d, mx, W - mx, y, 3)
    y += 4
    centered(d, y, "THE GLOBAL LEDGER  •  THURSDAY 3 DECEMBER 2026  •  THE DAY'S NEWS, IN FULL, ON ONE PAGE",
             font(SANS, 13), fill=GREY)
    y += 13
    print("final y:", y, "of", H)
    assert y <= H - 4, "layout overflows page"

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
