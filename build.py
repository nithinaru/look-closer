# turns the cut-outs in letters/ into the two fonts
import json
import cv2
import numpy as np
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.sbixGlyph import Glyph as Picture
from fontTools.ttLib.tables.sbixStrike import Strike

CAP, WIDE, GAP = 700, 900, 34      # letter height, widest a letter can get, space either side
places = json.load(open("places.json"))


def load(name):
    cut = cv2.imread(f"letters/{name}-cut.png", 0)
    y, x = np.where(cut > 127)
    box = x.min(), y.min(), x.max() + 1, y.max() + 1
    tall = 150 if name == "period" else CAP
    return cut, box, min(tall / (box[3] - box[1]), WIDE / (box[2] - box[0]))


def outline(cut, box, s):
    # trace the shoreline at 4x so it stays smooth
    big = cv2.resize(cut, None, fx=4, fy=4, interpolation=cv2.INTER_CUBIC)
    lines, tree = cv2.findContours((big > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    pen = TTGlyphPen(None)
    for line, (_, _, _, parent) in zip(lines, tree[0]):
        if cv2.contourArea(line) * (s / 4) ** 2 < 60:
            continue
        p = cv2.approxPolyDP(line, .7 * 4 / s, True)[:, 0] / 4
        p = [(round((x - box[0]) * s) + GAP, round((box[3] - y) * s)) for x, y in p]
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))
        if (area > 0) != (parent >= 0):          # outsides run clockwise, holes the other way
            p = p[::-1]
        pen.moveTo(p[0])
        for q in p[1:]:
            pen.lineTo(q)
        pen.closePath()
    return pen.glyph()


def picture(name, cut, box, s, size):
    # the photo itself, cut to the letter
    k = s * size / 1000
    x0, y0, x1, y1 = box
    photo = cv2.imread(f"letters/{name}.jpg")[y0:y1, x0:x1]
    lab = cv2.cvtColor(photo, cv2.COLOR_BGR2LAB).astype(np.float32)
    inside = lab[..., 0][cut[y0:y1, x0:x1] > 127]
    light = np.clip(inside.mean() * .35 + 136, 160, 222)          # bright enough to read on black and on white
    lab[..., 0] = np.clip((lab[..., 0] - inside.mean()) * min(1.8, 30 / (inside.std() + 1)) + light, 0, 255)
    lab[..., 1:] = np.clip((lab[..., 1:] - 128) * 1.6 + 128, 0, 255)
    photo = cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2BGR)
    w, h = max(1, round((x1 - x0) * k)), max(1, round((y1 - y0) * k))
    how = cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC
    png = cv2.merge([cv2.resize(photo, (w, h), interpolation=how), cv2.resize(cut[y0:y1, x0:x1], (w, h), interpolation=how)])
    return cv2.imencode(".png", png, [16, 9])[1].tobytes()


def font(family, photos):
    names = list(places)
    order = [".notdef", "space"] + names
    glyphs, widths = {".notdef": TTGlyphPen(None).glyph(), "space": TTGlyphPen(None).glyph()}, {".notdef": (500, 0), "space": (330, 0)}
    parts = {n: load(n) for n in names}
    for n, (cut, box, s) in parts.items():
        glyphs[n] = outline(cut, box, s)
        widths[n] = (round((box[2] - box[0]) * s) + 2 * GAP, GAP)
    chars = {32: "space", 46: "period"}
    for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        chars[ord(a)] = a
        chars[ord(a.lower())] = a
    f = FontBuilder(1000, isTTF=True)
    f.setupGlyphOrder(order)
    f.setupCharacterMap(chars)
    f.setupGlyf(glyphs)
    f.setupHorizontalMetrics(widths)
    f.setupHorizontalHeader(ascent=820, descent=-180)
    f.setupNameTable(dict(
        familyName=family, styleName="Regular", uniqueFontIdentifier=family + " 1.0", fullName=family,
        psName=family.replace(" ", "") + "-Regular", version="Version 1.000", designer="Nithin Aruswamy",
        copyright="Copyright 2026 Nithin Aruswamy. Contains modified Copernicus Sentinel data.",
        licenseDescription="SIL Open Font License 1.1", licenseInfoURL="https://openfontlicense.org"))
    f.setupOS2(sTypoAscender=820, sTypoDescender=-180, usWinAscent=820, usWinDescent=180, sCapHeight=CAP, sxHeight=CAP, fsType=0)
    f.setupPost()
    # doubles: "oo" and "ll" use two different places, never the same one twice in a row
    f.addOpenTypeFeatures("""
        lookup second { sub O by O2; sub E by E2; sub L by L2; sub R by R2; } second;
        lookup third { sub O by O3; sub E by E3; } third;
        @any = [A B C D E E2 E3 F G H I J K L L2 M N O O2 O3 P Q R R2 S T U V W X Y Z space];
        feature calt {
            sub C L' lookup second O' lookup third S E R;          # type "closer" and you get the places from the film
            sub O2 O' lookup third;  sub E2 E' lookup third;
            sub O O' lookup second;  sub E E' lookup second;  sub L L' lookup second;  sub R R' lookup second;
            sub O @any O' lookup second;  sub E @any E' lookup second;  sub L @any L' lookup second;  sub R @any R' lookup second;
        } calt;
        feature ss01 { sub O by O2; sub E by E2; sub L by L2; sub R by R2; } ss01;
        feature ss02 { sub O by O3; sub E by E3; } ss02;
    """)
    if photos:
        t = newTable("sbix")
        t.version, t.flags, t.numStrikes = 1, 1, 2
        t.strikes = {}
        for size in (128, 400):
            strike = Strike(ppem=size, resolution=72)
            for n in order:
                if n in parts:
                    strike.glyphs[n] = Picture(glyphName=n, graphicType="png ", originOffsetX=0, originOffsetY=0, imageData=picture(n, *parts[n], size))
                else:
                    strike.glyphs[n] = Picture(glyphName=n)
            t.strikes[size] = strike
        f.font["sbix"] = t
    file = "fonts/" + family.replace(" ", "")
    f.save(file + ".ttf")
    f.font.flavor = "woff2"
    f.font.save(file + ".woff2")


font("Look Closer", photos=False)
font("Look Closer Photo", photos=True)
