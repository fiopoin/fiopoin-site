#!/usr/bin/env python3
"""Weekly LinkedIn feature graphic (1080x1350) for the four brand pages.

Usage: python3 tools/features/make_feature.py spec.json out.png

spec.json keys:
  brand    water-capital-wire | utica-midstream | carbon-energy-nexus | fiopoin
  kicker   "Company of the Week", "Leader of the Week", ...
  week_of  "Week of December 7"
  name     the featured company, person, book list or place
  sub      one line under the name (role, organization or what they do)
  figs     up to two {"v": "$1.51B", "l": "Q3 sales, up 7.5%"}
  lines    two or three short lines of copy
  credit   optional image credit line (text only graphics leave it out)
  site     brand website shown in the footer

Text only by design: photos of people, book covers and posters are never used.
Every line is measured with textlength and wrapped to fit inside 60 px margins.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
W, H, M = 1080, 1350, 72

BRANDS = {
    "water-capital-wire": dict(bg=(11, 26, 43), band=[(46, 155, 230), (122, 60, 194), (140, 198, 63)],
                               accent=(233, 162, 59), hi=(46, 155, 230), soft=(198, 222, 245), logo_h=84),
    "utica-midstream": dict(bg=(20, 33, 52), band=[(233, 162, 59), (140, 198, 63), (46, 155, 230)],
                            accent=(233, 162, 59), hi=(140, 198, 63), soft=(214, 222, 232), logo_h=84),
    "carbon-energy-nexus": dict(bg=(14, 32, 30), band=[(140, 198, 63), (46, 155, 230), (233, 162, 59)],
                                accent=(140, 198, 63), hi=(233, 162, 59), soft=(214, 232, 222), logo_h=84),
    "fiopoin": dict(bg=(27, 42, 74), band=[(233, 162, 59), (0, 145, 210), (140, 198, 63)],
                    accent=(233, 162, 59), hi=(0, 145, 210), soft=(214, 222, 240), logo_h=84),
}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def wrap(draw, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, name, size, width, max_lines, min_size=28):
    while size >= min_size:
        f = font(name, size)
        lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines and all(draw.textlength(l, font=f) <= width for l in lines):
            return f, lines
        size -= 2
    raise SystemExit(f"TEXT DOES NOT FIT: {text!r}")


def main(spec_path, out):
    s = json.load(open(spec_path))
    b = BRANDS[s["brand"]]
    img = Image.new("RGB", (W, H), b["bg"])
    d = ImageDraw.Draw(img)
    inner = W - 2 * M

    # logo and color band
    logo_path = os.path.join(HERE, "brands", s["brand"] + ".png")
    y = 40
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        lw = int(logo.width * b["logo_h"] / logo.height)
        logo = logo.resize((lw, b["logo_h"]), Image.LANCZOS)
        img.paste(logo, (M - 8, y), logo)
    y = 150
    seg = W // len(b["band"])
    for i, c in enumerate(b["band"]):
        d.rectangle([i * seg, y, (i + 1) * seg if i < len(b["band"]) - 1 else W, y + 8], fill=c)

    # kicker and week
    y = 210
    kf = font("archivo-latin-800-normal.ttf", 34)
    d.text((M, y), s["kicker"].upper(), font=kf, fill=b["accent"])
    wf = font("archivo-latin-400-normal.ttf", 28)
    d.text((M, y + 50), s.get("week_of", ""), font=wf, fill=b["soft"])

    # name
    y += 120
    # one line first when it stays large; a two line name pushes copy into the footer
    try:
        nf, nl = fit(d, s["name"], "newsreader-latin-700-normal.ttf", 150, inner, 1, 90)
    except SystemExit:
        nf, nl = fit(d, s["name"], "newsreader-latin-700-normal.ttf", 150, inner, 2, 60)
    for l in nl:
        d.text((M, y), l, font=nf, fill=(255, 255, 255))
        y += int(nf.size * 1.05)
    y += 10
    sf, sl = fit(d, s.get("sub", ""), "archivo-latin-600-normal.ttf", 38, inner, 2)
    for l in sl:
        d.text((M, y), l, font=sf, fill=b["soft"])
        y += int(sf.size * 1.3)

    # figure tiles
    figs = s.get("figs", [])[:2]
    if figs:
        y += 40
        gap = 28
        tw = (inner - gap * (len(figs) - 1)) // len(figs)
        th = 210
        for i, fg in enumerate(figs):
            x = M + i * (tw + gap)
            d.rounded_rectangle([x, y, x + tw, y + th], radius=18, fill=tuple(min(255, c + 22) for c in b["bg"]))
            d.rectangle([x, y, x + 8, y + th], fill=b["hi"] if i == 0 else b["accent"])
            vf, vl = fit(d, fg["v"], "archivo-latin-800-normal.ttf", 84, tw - 64, 1, 40)
            d.text((x + 36, y + 30), vl[0], font=vf, fill=(255, 255, 255))
            lf, ll = fit(d, fg["l"], "archivo-latin-400-normal.ttf", 30, tw - 64, 2, 22)
            ly = y + 130
            for l in ll:
                d.text((x + 36, ly), l, font=lf, fill=b["soft"])
                ly += int(lf.size * 1.25)
        y += th

    # copy lines
    y += 50
    foot_top = H - 170
    cf = font("archivo-latin-400-normal.ttf", 34)
    for line in s.get("lines", [])[:3]:
        top = y
        for l in wrap(d, line, cf, inner - 30):
            if y + cf.size > foot_top - 20:
                raise SystemExit("COPY RUNS INTO FOOTER: shorten lines")
            d.text((M + 30, y), l, font=cf, fill=(255, 255, 255))
            y += int(cf.size * 1.32)
        d.rectangle([M, top + 8, M + 6, y - 12], fill=b["accent"])
        y += 18

    # footer
    d.line([M, foot_top, W - M, foot_top], fill=tuple(min(255, c + 40) for c in b["bg"]), width=2)
    if s.get("credit"):
        crf = font("archivo-latin-400-normal.ttf", 22)
        d.text((M, foot_top + 18), s["credit"], font=crf, fill=b["soft"])
    ff = font("archivo-latin-800-normal.ttf", 44)
    d.text((M, H - 110), s["site"], font=ff, fill=(255, 255, 255))
    img.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
