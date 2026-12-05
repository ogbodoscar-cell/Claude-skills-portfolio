#!/usr/bin/env python3
"""Automation Walkthrough renderer: a storyboard JSON in, a narrated MP4 out.

  walkthrough_engine.py check  storyboard.json
  walkthrough_engine.py stills storyboard.json [--format landscape|portrait|both] [--out sheet]
  walkthrough_engine.py render storyboard.json [--format landscape|portrait|both] [--out name]

Paths inside the storyboard are relative to the storyboard's folder.
See references/storyboard.md for the schema.
"""
import argparse, json, math, os, re, shutil, subprocess, sys, tempfile, wave
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

FPS = 30
SIZES = {"landscape": (1920, 1080), "portrait": (1080, 1920)}
SLIDE = 0.45          # seconds for a scene-to-scene slide
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_BRAND = os.path.join(HERE, "..", "assets", "brand.json")
TYPES = ("title", "points", "workflow", "screenshot", "slides", "compare", "stats", "outro")

FONT_DIRS = {
    "regular": ["/usr/share/fonts/opentype/inter/Inter-Regular.otf",
                "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],
    "semi": ["/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "bold": ["/usr/share/fonts/opentype/inter/Inter-Bold.otf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
}


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 4*x*x*x if x < .5 else 1 - (-2*x + 2)**3 / 2
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, f): return tuple(int(a[i] + (b[i]-a[i])*f) for i in range(3))


_FONTS = {}
def font(weight, size):
    key = (weight, int(size))
    if key not in _FONTS:
        for p in FONT_DIRS[weight]:
            if os.path.exists(p):
                _FONTS[key] = ImageFont.truetype(p, int(size)); break
        else:
            _FONTS[key] = ImageFont.load_default(int(size))
    return _FONTS[key]


# ------------------------------------------------------------------ text
def wrap(text, f, max_w):
    lines = []
    for para in str(text).split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if f.getlength(trial) <= max_w:
                cur = trial; continue
            if cur: lines.append(cur)
            cur = word
            while f.getlength(cur) > max_w and len(cur) > 1:   # break a very long word
                n = len(cur)
                while n > 1 and f.getlength(cur[:n]) > max_w: n -= 1
                lines.append(cur[:n]); cur = cur[n:]
        lines.append(cur)
    return lines


class Ctx:
    """Per-format render context."""
    def __init__(self, story, base, fmt):
        self.story, self.base, self.fmt = story, base, fmt
        self.W, self.H = SIZES[fmt]
        self.U = min(self.W, self.H) / 1080
        self.portrait = self.H > self.W
        self.cache, self.warnings = {}, set()
        brand = json.load(open(DEFAULT_BRAND, encoding="utf-8"))
        brand_base = os.path.dirname(os.path.abspath(DEFAULT_BRAND))
        over = story.get("brand")
        if isinstance(over, str):
            p = self.path(over); over = json.load(open(p, encoding="utf-8"))
            if over.get("logo"): over["logo"] = os.path.join(os.path.dirname(p), over["logo"])
        elif isinstance(over, dict) and over.get("logo"):
            over = dict(over, logo=self.path(over["logo"]))
        if brand.get("logo"): brand["logo"] = os.path.join(brand_base, brand["logo"])
        brand.update(over or {})
        self.brand = brand
        self.bg, self.ink = rgb(brand["background"]), rgb(brand["ink"])
        self.muted, self.card = rgb(brand["muted"]), rgb(brand["card"])
        self.accent = rgb(brand["accent"])
        self.line = mix(self.card, self.ink, .14)
        self.tint = mix(self.card, self.accent, .10)

    def px(self, v): return int(round(v * self.U))
    def path(self, p): return p if os.path.isabs(p) else os.path.join(self.base, p)

    def memo(self, key, make):
        if key not in self.cache: self.cache[key] = make()
        return self.cache[key]

    def text(self, text, weight, size, max_w, max_h=10**6, color=None, align="left", min_size=None, spacing=1.25):
        """Sprite of wrapped text that shrinks to fit its box."""
        color = color or self.ink
        key = ("text", str(text), weight, size, int(max_w), int(max_h), color, align)
        def make():
            s = self.px(size); lo = self.px(min_size or max(18, size*.6))
            while True:
                f = font(weight, s); lines = wrap(text, f, max_w); lh = int(s*spacing)
                if lh*len(lines) <= max_h or s <= lo: break
                s -= 2
            if lh*len(lines) > max_h + 2:
                self.warnings.add(f"[{self.fmt}] text too long for its space, shorten it: {str(text)[:60]!r}")
            w = max(1, int(max(f.getlength(l) for l in lines)) + 4)
            im = Image.new("RGBA", (w, lh*len(lines) + int(s*.25)), color + (0,))
            d = ImageDraw.Draw(im)
            for i, l in enumerate(lines):
                x = {"left": 0, "center": (w - f.getlength(l))/2, "right": w - f.getlength(l)}[align]
                d.text((x, i*lh), l, font=f, fill=color + (255,))
            return im
        return self.memo(key, make)

    def box(self, w, h, fill=None, radius=24, outline=None, width=2, shadow=True):
        """Rounded card sprite. Returns (sprite, padding)."""
        fill = fill or self.card
        key = ("box", int(w), int(h), fill, radius, outline, width, shadow)
        def make():
            w_, h_ = int(w), int(h); pad = self.px(40) if shadow else 2
            im = Image.new("RGBA", (w_ + 2*pad, h_ + 2*pad), (0, 0, 0, 0))
            if shadow:
                a = Image.new("L", im.size, 0)
                ImageDraw.Draw(a).rounded_rectangle([pad, pad + self.px(10), pad+w_, pad+h_+self.px(10)], self.px(radius), fill=38)
                im = Image.new("RGBA", im.size, (15, 23, 42, 0)); im.putalpha(a.filter(ImageFilter.GaussianBlur(self.px(14))))
            big = Image.new("RGBA", (w_*2, h_*2), (0, 0, 0, 0))
            ImageDraw.Draw(big).rounded_rectangle([0, 0, w_*2-1, h_*2-1], self.px(radius)*2, fill=fill + (255,),
                                                  outline=(outline + (255,)) if outline else None, width=self.px(width)*2)
            im.alpha_composite(big.resize((w_, h_), Image.LANCZOS), (pad, pad))
            return im, pad
        return self.memo(key, make)


def put(canvas, sprite, x, y, alpha=1.0):
    if alpha <= 0: return
    mask = sprite.getchannel("A")
    if alpha < 1: mask = mask.point(lambda v: int(v*alpha))
    canvas.paste(sprite, (int(round(x)), int(round(y))), mask)


def put_box(ctx, canvas, x, y, w, h, alpha=1.0, **kw):
    s, pad = ctx.box(w, h, **kw); put(canvas, s, x - pad, y - pad, alpha)


def appear(ctx, t, at, dur=0.45):
    """(alpha, rise offset) for an element that enters at time `at`."""
    p = ease((t - at) / dur)
    return p, ctx.px(34) * (1 - p)


def times(items, scene, key="at", lead=0.5):
    """Explicit `at` times, otherwise spread evenly over the first 75% of the scene."""
    t0, t1 = scene["start"], scene["end"]
    span = max(0.1, (t1 - t0 - lead) * .75)
    return [it.get(key, t0 + lead + span*i/max(1, len(items))) if isinstance(it, dict)
            else t0 + lead + span*i/max(1, len(items)) for i, it in enumerate(items)]


# ------------------------------------------------------------------ icons (drawn, no third-party logos)
def icon(ctx, name, size, bg=None, fg=(255, 255, 255)):
    bg = bg or ctx.accent
    def make():
        S = 400; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse([0, 0, S-1, S-1], fill=bg + (255,))
        k = 4  # 100-unit design grid
        c = fg + (255,); w = 6*k
        def L(*p): d.line([(x*k, y*k) for x, y in p], fill=c, width=w, joint="curve")
        def R(a, b, e, f, r=4, fill=None): d.rounded_rectangle([a*k, b*k, e*k, f*k], r*k, outline=c, width=w, fill=fill)
        def E(a, b, e, f, fill=None): d.ellipse([a*k, b*k, e*k, f*k], outline=c, width=w, fill=fill)
        def P(*p): d.polygon([(x*k, y*k) for x, y in p], fill=c)
        if name == "trigger": P((56, 18), (30, 55), (47, 55), (42, 82), (70, 43), (52, 43))
        elif name == "email": R(22, 32, 78, 68); L((24, 35), (50, 54), (76, 35))
        elif name == "form": R(30, 20, 70, 80); L((39, 36), (61, 36)); L((39, 50), (61, 50)); L((39, 64), (52, 64))
        elif name == "ai":
            P((43, 22), (50, 43), (71, 50), (50, 57), (43, 78), (36, 57), (15, 50), (36, 43))
            P((70, 18), (73, 27), (82, 30), (73, 33), (70, 42), (67, 33), (58, 30), (67, 27))
        elif name == "database":
            E(28, 20, 72, 36); L((28, 28), (28, 72)); L((72, 28), (72, 72))
            for y in (42, 64): d.arc([28*k, (y-8)*k, 72*k, (y+8)*k], 0, 180, fill=c, width=w)
        elif name == "sheet": R(22, 24, 78, 76); L((22, 42), (78, 42)); L((22, 59), (78, 59)); L((44, 24), (44, 76))
        elif name == "chat": R(20, 26, 80, 66, 12); P((32, 63), (32, 80), (50, 64)); [d.ellipse([(x-4)*k, 42*k, (x+4)*k, 50*k], fill=c) for x in (36, 50, 64)]
        elif name == "person": E(38, 20, 62, 44); d.arc([26*k, 52*k, 74*k, 104*k], 180, 360, fill=c, width=w); L((26, 78), (74, 78))
        elif name == "clock": E(22, 22, 78, 78); L((50, 34), (50, 50), (63, 58))
        elif name == "check": d.line([(26*k, 52*k), (43*k, 68*k), (74*k, 34*k)], fill=c, width=w*2, joint="curve")
        elif name == "bell":
            d.arc([31*k, 24*k, 69*k, 66*k], 180, 360, fill=c, width=w); L((31, 45), (31, 64), (24, 68), (76, 68), (69, 64), (69, 45)); E(45, 71, 55, 81, fill=c)
        elif name == "document": L((58, 20), (30, 20), (30, 80), (70, 80), (70, 32), (58, 20), (58, 32), (70, 32)); L((40, 52), (60, 52)); L((40, 64), (60, 64))
        elif name == "calendar": R(22, 28, 78, 78); L((22, 43), (78, 43)); L((36, 20), (36, 33)); L((64, 20), (64, 33)); [d.rectangle([x*k, y*k, (x+8)*k, (y+8)*k], fill=c) for x in (33, 46, 59) for y in (52, 63)]
        elif name == "code": L((38, 32), (20, 50), (38, 68)); L((62, 32), (80, 50), (62, 68)); L((56, 26), (44, 74))
        elif name == "filter": P((20, 26), (80, 26), (57, 52), (57, 76), (43, 68), (43, 52))
        elif name == "web": E(22, 22, 78, 78); E(38, 22, 62, 78); L((22, 50), (78, 50))
        elif name == "phone": R(35, 18, 65, 82, 8); L((45, 72), (55, 72))
        elif name == "chart": L((22, 22), (22, 78), (80, 78)); [d.rectangle([x*k, y*k, (x+10)*k, 74*k], fill=c) for x, y in ((32, 56), (48, 44), (64, 30))]
        elif name == "search": E(22, 22, 62, 62); L((57, 57), (78, 78))
        else:  # gear
            for i in range(8):
                a = i*math.pi/4; L((50 + 20*math.cos(a), 50 + 20*math.sin(a)), (50 + 31*math.cos(a), 50 + 31*math.sin(a)))
            E(30, 30, 70, 70); E(43, 43, 57, 57)
        return im.resize((int(size), int(size)), Image.LANCZOS)
    return ctx.memo(("icon", name, int(size), bg, fg), make)


ICONS = ("trigger", "email", "form", "ai", "database", "sheet", "chat", "person", "clock", "check", "bell",
         "document", "calendar", "code", "filter", "web", "phone", "chart", "search", "gear")


# ------------------------------------------------------------------ layout helpers
def regions(ctx):
    mx = ctx.px(60 if ctx.portrait else 96)
    top = ctx.px(110 if ctx.portrait else 62)
    head_h = ctx.px(230 if ctx.portrait else 150)
    foot = ctx.px(270 if ctx.portrait else 105)
    caps = ctx.px(150 if ctx.portrait else 105) if ctx.story.get("captions") else 0
    return mx, top, head_h, (mx, top + head_h + ctx.px(20), ctx.W - mx, ctx.H - foot - caps)


def header(ctx, canvas, scene, t):
    mx, top, head_h, _ = regions(ctx)
    a, dy = appear(ctx, t, scene["start"] + .1)
    y = top
    kicker = scene.get("kicker") or (f"STEP {scene['step']}" if scene.get("step") is not None else None)
    if kicker:
        k = ctx.text(str(kicker).upper(), "bold", 26, ctx.W - 2*mx, color=ctx.accent)
        put(canvas, k, mx, y + dy, a); y += ctx.px(40)
    if scene.get("heading"):
        h = ctx.text(scene["heading"], "bold", 60 if ctx.portrait else 54, ctx.W - 2*mx, top + head_h - y, spacing=1.16)
        put(canvas, h, mx, y + dy, a)


def load_image(ctx, path, redact=()):
    """Image with redaction boxes burned in (solid fill, so it cannot be recovered)."""
    def make():
        im = ImageOps.exif_transpose(Image.open(ctx.path(path))).convert("RGBA")
        base = Image.new("RGB", im.size, (255, 255, 255)); base.paste(im, (0, 0), im)
        d = ImageDraw.Draw(base)
        for x, y, w, h in redact:
            d.rectangle([x*base.width, y*base.height, (x+w)*base.width, (y+h)*base.height], fill=(60, 66, 78))
        return base
    return ctx.memo(("img", path, json.dumps(list(redact))), make)


def fit_inside(im, w, h):
    s = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width*s)), max(1, int(im.height*s))), Image.LANCZOS)


# ------------------------------------------------------------------ scenes
def scene_title(ctx, canvas, sc, t):
    W, H, t0 = ctx.W, ctx.H, sc["start"]
    mx = ctx.px(60 if ctx.portrait else 140); w = W - 2*mx
    y = H*(.2 if ctx.portrait else .15)
    logo = ctx.brand.get("logo")
    if logo:
        im = ctx.memo(("logo", logo), lambda: fit_inside(Image.open(logo).convert("RGBA"), ctx.px(360), ctx.px(110)))
        put(canvas, im, (W - im.width)/2, y - ctx.px(140), appear(ctx, t, t0)[0])
    for text, weight, size, color, delay, maxh in (
            (sc.get("kicker") or ctx.brand.get("name", ""), "bold", 30, ctx.accent, .1, ctx.px(90)),
            (sc.get("title", ""), "bold", 88 if ctx.portrait else 92, ctx.ink, .25, H*.28),
            (sc.get("subtitle", ""), "regular", 38, ctx.muted, .55, H*.16)):
        if not text: continue
        s = ctx.text(text, weight, size, w, maxh, color=color, align="center", spacing=1.18)
        a, dy = appear(ctx, t, t0 + delay)
        put(canvas, s, (W - s.width)/2, y + dy, a); y += s.height + ctx.px(26)
    if sc.get("client"):
        s = ctx.text("Prepared for " + sc["client"], "semi", 28, w - ctx.px(60), color=ctx.ink)
        a, dy = appear(ctx, t, t0 + .8); bw, bh = s.width + ctx.px(60), s.height + ctx.px(30)
        put_box(ctx, canvas, (W - bw)/2, y + dy, bw, bh, a, radius=36)
        put(canvas, s, (W - s.width)/2, y + dy + ctx.px(15), a); y += bh + ctx.px(30)
    names = sc.get("icons") or []
    if names:                                   # small illustration: a connected chain of icons
        n = len(names); size = ctx.px(120); gap = min(ctx.px(110), (w - n*size)/max(1, n-1))
        x = (W - (n*size + (n-1)*gap))/2; iy = max(y + ctx.px(30), H*(.68 if ctx.portrait else .72))
        for i, name in enumerate(names):
            a, dy = appear(ctx, t, t0 + .9 + .3*i)
            if i:
                p = ease((t - (t0 + .75 + .3*i))/.3)
                if p > 0:
                    ImageDraw.Draw(canvas).line([(x - gap + ctx.px(14), iy + size/2), (x - gap + ctx.px(14) + (gap - ctx.px(28))*p, iy + size/2)],
                                                fill=ctx.line, width=ctx.px(6))
            put(canvas, icon(ctx, name, size), x, iy + dy, a); x += size + gap


def scene_points(ctx, canvas, sc, t):
    header(ctx, canvas, sc, t)
    _, _, _, (x0, y0, x1, y1) = regions(ctx)
    items = sc.get("items", []); ats = times(items, sc)
    if sc.get("image"):
        src = load_image(ctx, sc["image"], sc.get("redact", ()))
        if ctx.portrait: bw, bh = x1 - x0, (y1 - y0)*.40; bx, by = x0, y0; y0 = y0 + bh + ctx.px(40)
        else: bw, bh = (x1 - x0)*.44, y1 - y0; bx, by = x1 - bw, y0; x1 = bx - ctx.px(60)
        im = ctx.memo(("fit", sc["image"], int(bw), int(bh)), lambda: fit_inside(src, bw, bh).convert("RGBA"))
        a, dy = appear(ctx, t, sc["start"] + .25, .6)
        put(canvas, im, bx + (bw - im.width)/2, by + (bh - im.height)/2 + dy, a)
    n = max(1, len(items)); gap = ctx.px(24)
    rh = min(ctx.px(210 if ctx.portrait else 150), (y1 - y0 - gap*(n-1))/n)
    y = y0 + max(0, ((y1 - y0) - (rh*n + gap*(n-1)))/2)
    for i, it in enumerate(items):
        it = it if isinstance(it, dict) else {"text": it}
        a, dy = appear(ctx, t, ats[i])
        put_box(ctx, canvas, x0, y + dy, x1 - x0, rh, a)
        d = min(ctx.px(80), rh*.65)
        if it.get("icon"): put(canvas, icon(ctx, it["icon"], d), x0 + ctx.px(28), y + (rh - d)/2 + dy, a)
        else:
            put(canvas, icon_number(ctx, i + 1, d), x0 + ctx.px(28), y + (rh - d)/2 + dy, a)
        s = ctx.text(it["text"], "semi", 36, x1 - x0 - d - ctx.px(90), rh - ctx.px(24))
        put(canvas, s, x0 + d + ctx.px(56), y + (rh - s.height)/2 + dy, a)
        y += rh + gap


def icon_number(ctx, n, d):
    def make():
        S = 400; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.ellipse([0, 0, S-1, S-1], fill=ctx.tint + (255,))
        dr.text((S/2, S/2), str(n), font=font("bold", 200), fill=ctx.accent + (255,), anchor="mm")
        return im.resize((int(d), int(d)), Image.LANCZOS)
    return ctx.memo(("num", n, int(d)), make)


def workflow_layout(ctx, sc):
    nodes = sc["nodes"]; n = len(nodes)
    _, _, _, (x0, y0, x1, y1) = regions(ctx)
    if any("col" in nd or "row" in nd for nd in nodes):
        grid = [(nd.get("col", 0), nd.get("row", 0)) for nd in nodes]
        if ctx.portrait: grid = [(r, c) for c, r in grid]
    else:
        if ctx.portrait: cols = 1 if n <= 5 else 2
        else: cols = n if n <= 4 else min(4, math.ceil(n/2))
        rows = math.ceil(n/cols)
        grid = []
        for i in range(n):
            r, c = divmod(i, cols)
            grid.append((cols - 1 - c if r % 2 else c, r))   # snake order
    cols = max(c for c, _ in grid) + 1; rows = max(r for _, r in grid) + 1
    gx, gy = ctx.px(90 if cols < 4 else 64), ctx.px(70)
    if any(e.get("label") for e in sc.get("edges", [])):     # leave room for Yes/No labels on links
        gx, gy = ctx.px(170 if not ctx.portrait else 130), ctx.px(130)
    cw = min((x1 - x0 - gx*(cols-1))/cols, ctx.px(960 if ctx.portrait and cols == 1 else 500))
    ch = min((y1 - y0 - gy*(rows-1))/rows, ctx.px(210 if ctx.portrait and cols == 1 else 330))
    ox = x0 + ((x1 - x0) - (cw*cols + gx*(cols-1)))/2
    oy = y0 + ((y1 - y0) - (ch*rows + gy*(rows-1)))/2
    return [(ox + c*(cw+gx), oy + r*(ch+gy), cw, ch) for c, r in grid]


def node_sprite(ctx, nd, w, h, active):
    def make():
        w_, h_ = int(w), int(h)
        box, pad = ctx.box(w_, h_, outline=ctx.accent if active else ctx.line, width=5 if active else 2)
        im = box.copy(); name = nd.get("icon", "gear")
        if w_/h_ > 1.9:                                                    # wide card: icon left
            d = int(min(ctx.px(100), h_*.55)); tx = pad + d + ctx.px(56); tw = w_ - d - ctx.px(80)
            im.alpha_composite(icon(ctx, name, d), (pad + ctx.px(28), pad + (h_ - d)//2))
            lab = ctx.text(nd["label"], "bold", 36, tw, h_*(.5 if nd.get("detail") else .8))
            det = ctx.text(nd["detail"], "regular", 27, tw, h_ - lab.height - ctx.px(28), color=ctx.muted) if nd.get("detail") else None
            y = pad + (h_ - lab.height - (det.height if det else 0))//2
            im.alpha_composite(lab, (tx, y))
            if det: im.alpha_composite(det, (tx, y + lab.height))
        else:                                                              # tall card: icon on top
            d = int(min(ctx.px(100), h_*.32, w_*.45)); tw = w_ - ctx.px(36)
            lab = ctx.text(nd["label"], "bold", 36, tw, h_*.28, align="center", min_size=22)
            det = ctx.text(nd["detail"], "regular", 28, tw, h_ - d - lab.height - ctx.px(40), color=ctx.muted, align="center", min_size=20) if nd.get("detail") else None
            total = d + ctx.px(14) + lab.height + (det.height if det else 0)
            y = pad + max(ctx.px(10), (h_ - total)//2)
            im.alpha_composite(icon(ctx, name, d), (pad + (w_ - d)//2, y)); y += d + ctx.px(14)
            im.alpha_composite(lab, (pad + (w_ - lab.width)//2, y)); y += lab.height
            if det: im.alpha_composite(det, (pad + (w_ - det.width)//2, y))
        return im, pad
    return ctx.memo(("node", json.dumps(nd, sort_keys=True), int(w), int(h), active), make)


def border_point(rect, toward, gap):
    x, y, w, h = rect; cx, cy = x + w/2, y + h/2
    dx, dy = toward[0] - cx, toward[1] - cy
    k = min((w/2 + gap)/abs(dx) if dx else 1e9, (h/2 + gap)/abs(dy) if dy else 1e9)
    return (cx + dx*k, cy + dy*k)


def scene_workflow(ctx, canvas, sc, t):
    header(ctx, canvas, sc, t)
    nodes = sc["nodes"]; rects = workflow_layout(ctx, sc); ats = times(nodes, sc)
    idx = {nd.get("id", str(i)): i for i, nd in enumerate(nodes)}
    edges = sc.get("edges")
    pairs = [(idx[e["from"]], idx[e["to"]], e.get("label")) for e in edges] if edges is not None \
        else [(i, i+1, None) for i in range(len(nodes)-1)]
    arr = np.array(canvas); labels = []
    for a, b, label in pairs:
        when = max(ats[a], ats[b])
        p = ease((t - (when - .45))/.45)
        if p <= 0: continue
        ra, rb = rects[a], rects[b]
        ca = (ra[0] + ra[2]/2, ra[1] + ra[3]/2); cb = (rb[0] + rb[2]/2, rb[1] + rb[3]/2)
        s = border_point(ra, cb, ctx.px(8)); e = border_point(rb, ca, ctx.px(10))
        q = (s[0] + (e[0]-s[0])*p, s[1] + (e[1]-s[1])*p)
        col = ctx.accent
        cv2.line(arr, (int(s[0]), int(s[1])), (int(q[0]), int(q[1])), col, ctx.px(6), cv2.LINE_AA)
        ang = math.atan2(e[1]-s[1], e[0]-s[0]); L = ctx.px(22)
        tri = np.array([q, (q[0] - L*math.cos(ang - .55), q[1] - L*math.sin(ang - .55)),
                        (q[0] - L*math.cos(ang + .55), q[1] - L*math.sin(ang + .55))], np.int32)
        cv2.fillConvexPoly(arr, tri, col, cv2.LINE_AA)
        if t > when + .5:                                  # data dot flowing along the link
            f = ((t - when - .5) / 1.6) % 1
            cv2.circle(arr, (int(s[0] + (e[0]-s[0])*f), int(s[1] + (e[1]-s[1])*f)), ctx.px(10), col, -1, cv2.LINE_AA)
        if label: labels.append((label, ((s[0]+e[0])/2, (s[1]+e[1])/2), p))
    canvas.paste(Image.fromarray(arr))
    shown = [i for i in range(len(nodes)) if t >= ats[i]]
    latest = max(shown, key=lambda i: ats[i]) if shown else None
    for i, nd in enumerate(nodes):
        a, dy = appear(ctx, t, ats[i])
        if a <= 0: continue
        x, y, w, h = rects[i]
        spr, pad = node_sprite(ctx, nd, w, h, i == latest)
        put(canvas, spr, x - pad, y - pad + dy, a)
    for label, (mxp, myp), p in labels:
        s = ctx.text(label, "bold", 24, ctx.px(240), color=ctx.accent)
        bw, bh = s.width + ctx.px(28), s.height + ctx.px(12)
        put_box(ctx, canvas, mxp - bw/2, myp - bh/2, bw, bh, p, radius=18, outline=ctx.line, shadow=False)
        put(canvas, s, mxp - s.width/2, myp - bh/2 + ctx.px(6), p)


def screenshot_viewport(ctx, sc):
    _, _, _, (x0, y0, x1, y1) = regions(ctx)
    cap = ctx.px(150 if ctx.portrait else 100) if (sc.get("caption") or any(f.get("caption") for f in sc.get("focus", []))) else 0
    bar = ctx.px(46)
    h = y1 - y0 - cap
    if ctx.portrait:                       # keep the window near square so wide screens stay large
        tall = min(h, (x1 - x0)*1.05 + bar); y0 += (h - tall)/2; h = tall
    return x0, y0, x1 - x0, h, bar, cap


def view_for(ctx, im, box, vw, vh):
    """Camera view (centre x, centre y, screen px per image px) for a relative box or the whole image."""
    iw, ih = im.size
    fit = min(vw/iw, vh/ih)
    if box is None: return (iw/2, ih/2, fit)
    x, y, w, h = box[0]*iw, box[1]*ih, box[2]*iw, box[3]*ih
    s = min(vw/(w*(1.08 if ctx.portrait else 1.45)), vh/(h*1.9))
    s = clamp(s, fit, max(fit, 2.4*ctx.U))
    def centre(c, view, size): return size/2 if view >= size else clamp(c, view/2, size - view/2)
    return (centre(x + w/2, vw/s, iw), centre(y + h/2, vh/s, ih), s)


def scene_screenshot(ctx, canvas, sc, t):
    header(ctx, canvas, sc, t)
    x, y, w, h, bar, cap = screenshot_viewport(ctx, sc)
    vw, vh = int(w), int(h - bar)
    im = load_image(ctx, sc["image"], sc.get("redact", ()))
    levels = ctx.memo(("levels", sc["image"], json.dumps(sc.get("redact", []))), lambda: [
        (f, np.array(im if f == 1 else im.resize((max(1, int(im.width*f)), max(1, int(im.height*f))), Image.LANCZOS)))
        for f in (1, .5, .25)])
    focus = sc.get("focus", []); ats = times(focus, sc, lead=1.2)
    view = view_for(ctx, im, None, vw, vh); active = None
    for i, f in enumerate(focus):
        if t < ats[i]: break
        target = view_for(ctx, im, f["box"] if f.get("zoom", True) else None, vw, vh)
        p = ease((t - ats[i])/.8)
        view = tuple(view[k] + (target[k] - view[k])*p for k in range(2)) + \
               (math.exp(math.log(view[2]) + (math.log(target[2]) - math.log(view[2]))*p),)
        active = i
    cx, cy, s = view
    f_, arr = next(((f, a) for f, a in reversed(levels) if f >= min(1, s)), levels[0])
    k = s / f_
    M = np.float32([[k, 0, vw/2 - cx*s], [0, k, vh/2 - cy*s]])
    shot = cv2.warpAffine(arr, M, (vw, vh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(238, 240, 244))
    box_px = None
    if active is not None:
        b = focus[active]["box"]; p = ease((t - ats[active] - .35)/.45)
        bx0 = (b[0]*im.width - cx)*s + vw/2; by0 = (b[1]*im.height - cy)*s + vh/2
        box_px = (bx0, by0, bx0 + b[2]*im.width*s, by0 + b[3]*im.height*s, p)
        if p > 0:
            ix0, iy0 = int(clamp(bx0, 0, vw)), int(clamp(by0, 0, vh))
            ix1, iy1 = int(clamp(box_px[2], 0, vw)), int(clamp(box_px[3], 0, vh))
            keep = shot[iy0:iy1, ix0:ix1].copy()
            shot = (shot*(1 - .42*p)).astype(np.uint8)
            shot[iy0:iy1, ix0:ix1] = keep
            cv2.rectangle(shot, (ix0, iy0), (ix1, iy1), ctx.accent, ctx.px(6), cv2.LINE_AA)
    a, dy = appear(ctx, t, sc["start"] + .15, .55)
    def frame_sprite():
        spr, pad = ctx.box(w, h, radius=20)
        spr = spr.copy(); d = ImageDraw.Draw(spr)
        for i, c in enumerate(((237, 106, 94), (245, 191, 79), (98, 197, 84))):   # plain window dots
            cxd = pad + ctx.px(30) + i*ctx.px(28); cyd = pad + bar//2
            d.ellipse([cxd - ctx.px(8), cyd - ctx.px(8), cxd + ctx.px(8), cyd + ctx.px(8)], fill=c)
        return spr, pad
    spr, pad = ctx.memo(("window", int(w), int(h)), frame_sprite)
    put(canvas, spr, x - pad, y - pad + dy, a)
    mask = ctx.memo(("round", vw, vh), lambda: _bottom_round(vw, vh, ctx.px(20)))
    put_img = Image.fromarray(shot)
    canvas.paste(put_img, (int(x), int(y + bar + dy)), mask if a >= 1 else mask.point(lambda v: int(v*a)))
    caption = sc.get("caption")
    if box_px and box_px[4] > 0:
        f = focus[active]; p = box_px[4]; caption = f.get("caption", caption)
        if f.get("label"):
            lab = ctx.text(f["label"], "bold", 30, min(ctx.px(560), vw*.8), color=(255, 255, 255))
            bw, bh = lab.width + ctx.px(36), lab.height + ctx.px(18)
            lx = clamp((box_px[0] + box_px[2])/2 - bw/2, ctx.px(10), vw - bw - ctx.px(10))
            ly = box_px[1] - bh - ctx.px(14)
            if ly < ctx.px(8): ly = box_px[3] + ctx.px(14)
            ly = clamp(ly, ctx.px(8), vh - bh - ctx.px(8))
            put_box(ctx, canvas, x + lx, y + bar + ly, bw, bh, p, fill=ctx.accent, radius=14)
            put(canvas, lab, x + lx + ctx.px(18), y + bar + ly + ctx.px(9), p)
    if caption and cap:
        c = ctx.text(caption, "regular", 32, w, cap - ctx.px(16), color=ctx.muted, align="center")
        put(canvas, c, x + (w - c.width)/2, y + h + ctx.px(20), a)


def _bottom_round(w, h, r):
    m = Image.new("L", (w*2, h*2), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, -r*4, w*2 - 1, h*2 - 1], r*2, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def scene_slides(ctx, canvas, sc, t):
    header(ctx, canvas, sc, t)
    _, _, _, (x0, y0, x1, y1) = regions(ctx)
    imgs = sc["images"]; ats = times(imgs, sc, lead=0.15)
    cap = ctx.px(140 if ctx.portrait else 100); w, h = x1 - x0, y1 - y0 - cap
    cur = max([i for i in range(len(imgs)) if t >= ats[i]], default=0)
    p = ease((t - ats[cur])/.55) if cur else 1.0
    def draw(i, off):
        it = imgs[i]; src = load_image(ctx, it["path"], it.get("redact", ()))
        im = ctx.memo(("slide", it["path"], int(w), int(h), json.dumps(it.get("redact", []))),
                      lambda: fit_inside(src, w - ctx.px(24), h - ctx.px(24)))
        bw, bh = im.width + ctx.px(24), im.height + ctx.px(24)
        bx, by = x0 + (w - bw)/2 + off, y0 + (h - bh)/2
        a, dy = appear(ctx, t, sc["start"] + .15, .5)
        put_box(ctx, canvas, bx, by + dy, bw, bh, a, radius=20)
        if a >= 1: canvas.paste(im, (int(bx + ctx.px(12)), int(by + ctx.px(12))))
        else: put(canvas, im.convert("RGBA"), bx + ctx.px(12), by + ctx.px(12) + dy, a)
        if it.get("caption"):
            c = ctx.text(it["caption"], "semi", 32, w, cap - ctx.px(46), align="center")
            put(canvas, c, x0 + (w - c.width)/2 + off, y0 + h + ctx.px(16), a)
    if p < 1: draw(cur - 1, -p*ctx.W)
    draw(cur, (1 - p)*ctx.W)
    d = ImageDraw.Draw(canvas); n = len(imgs); r = ctx.px(7); step = ctx.px(34)
    for i in range(n):
        cx = ctx.W/2 - step*(n-1)/2 + i*step
        d.ellipse([cx - r, y1 - 2*r, cx + r, y1], fill=ctx.accent if i == cur else ctx.line)


def scene_compare(ctx, canvas, sc, t):
    header(ctx, canvas, sc, t)
    _, _, _, (x0, y0, x1, y1) = regions(ctx)
    gap = ctx.px(60)
    if ctx.portrait:
        h = (y1 - y0 - gap)/2; rects = [(x0, y0, x1 - x0, h), (x0, y0 + h + gap, x1 - x0, h)]
    else:
        w = (x1 - x0 - gap)/2; h = min(y1 - y0, ctx.px(640)); oy = y0 + (y1 - y0 - h)/2
        rects = [(x0, oy, w, h), (x0 + w + gap, oy, w, h)]
    after_at = sc.get("after_at", sc["start"] + (sc["end"] - sc["start"])*.45)
    for i, (key, at) in enumerate((("before", sc["start"] + .35), ("after", after_at))):
        col = sc[key]; x, y, w, h = rects[i]; a, dy = appear(ctx, t, at)
        if a <= 0: continue
        put_box(ctx, canvas, x, y + dy, w, h, a, outline=ctx.accent if i else ctx.line, width=5 if i else 2)
        head = ctx.text(col.get("title", key.title()), "bold", 42, w - ctx.px(80), color=ctx.accent if i else ctx.muted)
        put(canvas, head, x + ctx.px(40), y + dy + ctx.px(32), a)
        items = col.get("items", []); top = y + ctx.px(48) + head.height
        rh = min(ctx.px(120), (y + h - ctx.px(20) - top)/max(1, len(items)))
        for j, text in enumerate(items):
            ia, idy = appear(ctx, t, at + .35 + .5*j)
            d = ctx.px(22)
            ImageDraw.Draw(canvas).ellipse([x + ctx.px(40), top + rh*j + ctx.px(14), x + ctx.px(40) + d, top + rh*j + ctx.px(14) + d],
                                           fill=mix(ctx.card, ctx.accent if i else ctx.muted, ia))
            s = ctx.text(text, "regular", 34, w - ctx.px(130), rh - ctx.px(6))
            put(canvas, s, x + ctx.px(86), top + rh*j + dy + idy, ia)


def scene_stats(ctx, canvas, sc, t):
    header(ctx, canvas, sc, t)
    _, _, _, (x0, y0, x1, y1) = regions(ctx)
    items = sc["items"]; n = len(items); ats = times(items, sc); gap = ctx.px(40)
    if sc.get("source"):
        s = ctx.text(sc["source"], "regular", 24, x1 - x0, ctx.px(70), color=ctx.muted, align="center")
        put(canvas, s, (ctx.W - s.width)/2, y1 - s.height, appear(ctx, t, sc["start"] + .5)[0]); y1 -= s.height + ctx.px(20)
    if ctx.portrait:
        h = min(ctx.px(320), (y1 - y0 - gap*(n-1))/n); w = x1 - x0; oy = y0 + (y1 - y0 - h*n - gap*(n-1))/2
        rects = [(x0, oy + i*(h+gap), w, h) for i in range(n)]
    else:
        w = min(ctx.px(620), (x1 - x0 - gap*(n-1))/n); h = min(ctx.px(420), y1 - y0)
        ox = x0 + (x1 - x0 - w*n - gap*(n-1))/2; rects = [(ox + i*(w+gap), y0 + (y1 - y0 - h)/2, w, h) for i in range(n)]
    for i, it in enumerate(items):
        a, dy = appear(ctx, t, ats[i])
        if a <= 0: continue
        x, y, w, h = rects[i]; put_box(ctx, canvas, x, y + dy, w, h, a)
        value = str(it["value"]); m = re.fullmatch(r"(\D*?)(\d{1,6})(\D*)", value)
        if m:                                               # count up to a whole number
            p = ease((t - ats[i])/1.1); value = f"{m[1]}{int(round(int(m[2])*p))}{m[3]}"
        v = ctx.text(value, "bold", 110, w - ctx.px(40), h*.5, color=ctx.accent, align="center", min_size=44)
        l = ctx.text(it.get("label", ""), "regular", 32, w - ctx.px(60), h*.38, color=ctx.muted, align="center")
        oy = y + (h - v.height - l.height)/2 + dy
        put(canvas, v, x + (w - v.width)/2, oy, a); put(canvas, l, x + (w - l.width)/2, oy + v.height, a)


def scene_outro(ctx, canvas, sc, t):
    W, H, t0 = ctx.W, ctx.H, sc["start"]; w = W - ctx.px(160); y = H*(.28 if ctx.portrait else .22)
    s = ctx.text(sc.get("title", "Thank you"), "bold", 80, w, H*.25, align="center")
    a, dy = appear(ctx, t, t0 + .15); put(canvas, s, (W - s.width)/2, y + dy, a); y += s.height + ctx.px(40)
    if sc.get("cta"):
        s = ctx.text(sc["cta"], "semi", 36, w - ctx.px(100), H*.16, color=(255, 255, 255), align="center")
        a, dy = appear(ctx, t, t0 + .5); bw, bh = s.width + ctx.px(90), s.height + ctx.px(44)
        put_box(ctx, canvas, (W - bw)/2, y + dy, bw, bh, a, fill=ctx.accent, radius=40)
        put(canvas, s, (W - s.width)/2, y + dy + ctx.px(22), a); y += bh + ctx.px(50)
    contact = sc.get("contact") or ctx.brand.get("contact")
    for i, text in enumerate(x for x in (ctx.brand.get("name"), ctx.brand.get("tagline"), contact) if x):
        s = ctx.text(text, "bold" if i == 0 else "regular", 34 if i == 0 else 30, w, color=ctx.ink if i == 0 else ctx.muted, align="center")
        a, dy = appear(ctx, t, t0 + .8 + .15*i); put(canvas, s, (W - s.width)/2, y + dy, a); y += s.height + ctx.px(8)


SCENES = {"title": scene_title, "points": scene_points, "workflow": scene_workflow, "screenshot": scene_screenshot,
          "slides": scene_slides, "compare": scene_compare, "stats": scene_stats, "outro": scene_outro}


# ------------------------------------------------------------------ frame assembly
def draw_scene(ctx, i, t):
    canvas = Image.new("RGB", (ctx.W, ctx.H), ctx.bg)
    sc = ctx.story["scenes"][i]
    SCENES[sc["type"]](ctx, canvas, sc, t)
    return canvas


def frame(ctx, t):
    scenes = ctx.story["scenes"]; total = ctx.story["duration"]
    i = max([k for k, s in enumerate(scenes) if t >= s["start"]], default=0)
    canvas = draw_scene(ctx, i, t)
    p = (t - scenes[i]["start"]) / SLIDE
    if i and p < 1:                                    # push the previous scene out to the left
        prev = ctx.memo(("last", i - 1), lambda: draw_scene(ctx, i - 1, scenes[i]["start"] - 1/FPS))
        off = int(ctx.W * ease(p)); both = Image.new("RGB", (ctx.W, ctx.H), ctx.bg)
        both.paste(prev, (-off, 0)); both.paste(canvas, (ctx.W - off, 0)); canvas = both
    d = ImageDraw.Draw(canvas)
    for cap in ctx.story.get("captions", []):
        if cap["start"] <= t < cap["end"]:
            s = ctx.text(cap["text"], "semi", 34, ctx.W - ctx.px(200), ctx.px(100), color=(255, 255, 255), align="center")
            bw, bh = s.width + ctx.px(44), s.height + ctx.px(18)
            by = ctx.H - ctx.px(270 if ctx.portrait else 100) - bh
            put_box(ctx, canvas, (ctx.W - bw)/2, by, bw, bh, .92, fill=(17, 24, 39), radius=16, shadow=False)
            put(canvas, s, (ctx.W - s.width)/2, by + ctx.px(9))
            break
    name = ctx.brand.get("name")
    if name and scenes[i]["type"] not in ("title", "outro"):
        mx = ctx.px(60 if ctx.portrait else 96); fy = ctx.H - ctx.px(210 if ctx.portrait else 62)
        s = ctx.text(name, "semi", 24, ctx.W - 2*mx, color=ctx.muted); put(canvas, s, mx, fy)
    d.rectangle([0, ctx.H - ctx.px(8), ctx.W * clamp(t/total), ctx.H], fill=ctx.accent)
    return canvas


# ------------------------------------------------------------------ storyboard
def probe_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def load_story(path):
    base = os.path.dirname(os.path.abspath(path))
    story = json.load(open(path, encoding="utf-8"))
    errors = []
    scenes = story.get("scenes") or []
    if not scenes: errors.append("no scenes")
    full = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    for key in ("voiceover", "music"):
        if story.get(key) and not os.path.exists(full(story[key])): errors.append(f"{key} not found: {story[key]}")
    if errors: sys.exit("\n".join(errors))
    vo = probe_duration(full(story["voiceover"])) if story.get("voiceover") else None
    if "duration" not in story:
        if vo: story["duration"] = vo + 1.0
        else: sys.exit("set 'duration' (seconds) when there is no voiceover")
    elif vo and story["duration"] < vo - .05:
        errors.append(f"duration {story['duration']} would cut off the {vo:.1f}s voiceover")
    last = -1
    for i, sc in enumerate(scenes):
        tag = f"scene {i+1} ({sc.get('type')})"
        if sc.get("type") not in TYPES: errors.append(f"{tag}: unknown type; use one of {', '.join(TYPES)}"); continue
        if "start" not in sc or sc["start"] <= last: errors.append(f"{tag}: 'start' must increase scene by scene"); continue
        last = sc["start"]
        sc["end"] = scenes[i+1].get("start", story["duration"]) if i + 1 < len(scenes) else story["duration"]
        if i == 0 and sc["start"] != 0: errors.append("the first scene must start at 0")
        if sc["end"] - sc["start"] < 1.0: errors.append(f"{tag}: shorter than 1 second")
        need = {"workflow": "nodes", "screenshot": "image", "slides": "images", "stats": "items", "compare": "before"}.get(sc["type"])
        if need and not sc.get(need): errors.append(f"{tag}: missing '{need}'"); continue
        if sc["type"] == "compare" and not sc.get("after"): errors.append(f"{tag}: missing 'after'")
        images = [sc["image"]] if sc.get("image") else []
        images += [im["path"] for im in sc.get("images", [])]
        for p in images:
            if not os.path.exists(full(p)): errors.append(f"{tag}: image not found: {p}")
        boxes = [f.get("box") for f in sc.get("focus", [])] + list(sc.get("redact", [])) + \
                [b for im in sc.get("images", []) for b in im.get("redact", [])]
        for b in boxes:
            if not (isinstance(b, list) and len(b) == 4 and all(0 <= v <= 1 for v in b) and b[2] > 0 and b[3] > 0
                    and b[0] + b[2] <= 1.001 and b[1] + b[3] <= 1.001):
                errors.append(f"{tag}: box must be [x, y, width, height] as fractions 0-1 inside the image, got {b}")
        timed = [x["at"] for key in ("items", "nodes", "focus", "images") for x in sc.get(key, []) if isinstance(x, dict) and "at" in x]
        if "after_at" in sc: timed.append(sc["after_at"])
        for at in timed:
            if not sc["start"] <= at < sc["end"]:
                errors.append(f"{tag}: 'at' {at} is outside the scene ({sc['start']}-{sc['end']:.1f}). Times are seconds from the start of the video.")
        ids = [nd.get("id", str(k)) for k, nd in enumerate(sc.get("nodes", []))]
        if len(ids) != len(set(ids)): errors.append(f"{tag}: node ids must be unique")
        if len(ids) > 8: errors.append(f"{tag}: more than 8 nodes will not be readable; split the workflow into two scenes")
        for e in sc.get("edges", []):
            if e.get("from") not in ids or e.get("to") not in ids: errors.append(f"{tag}: edge refers to an unknown node: {e}")
        names = [nd.get("icon", "gear") for nd in sc.get("nodes", [])] + list(sc.get("icons", [])) + \
                [x["icon"] for x in sc.get("items", []) if isinstance(x, dict) and x.get("icon")]
        for n in names:
            if n not in ICONS: errors.append(f"{tag}: unknown icon '{n}'; use one of {', '.join(ICONS)}")
    if errors: sys.exit("Storyboard problems:\n- " + "\n- ".join(errors))
    return story, base


def review_times(story):
    out = []
    for sc in story["scenes"]:
        for f_at in (times(sc.get("focus", []), sc, lead=1.2) if sc["type"] == "screenshot" else []):
            out.append(min(f_at + 1.2, sc["end"] - .05))
        if sc["type"] == "slides":
            ats = times(sc["images"], sc, lead=.15)
            out += [min(a + .8, sc["end"] - .05) for a in ats[:-1]]
        out.append(sc["end"] - .05)
    return sorted(set(round(t, 2) for t in out))


def stills(story, base, fmt, out, at=None):
    ctx = Ctx(story, base, fmt)
    ts = at or review_times(story)
    tw = 640 if fmt == "landscape" else 360
    th = int(tw * ctx.H / ctx.W); cols = 3 if fmt == "landscape" else 5
    sheet = Image.new("RGB", (cols*tw + (cols+1)*10, math.ceil(len(ts)/cols)*(th+40) + 10), (40, 44, 52))
    d = ImageDraw.Draw(sheet)
    for i, t in enumerate(ts):
        r, c = divmod(i, cols); x, y = 10 + c*(tw+10), 10 + r*(th+40)
        sheet.paste(frame(ctx, t).resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 6), f"t = {t:.2f}s", font=font("regular", 20), fill=(255, 255, 255))
    path = f"{out}-{fmt}.png"; sheet.save(path)
    print(path)
    return ctx.warnings


# ------------------------------------------------------------------ audio
def make_sfx(story, path):
    sr = 48000; n = int(sr*story["duration"]); x = np.zeros(n); rng = np.random.default_rng(3)
    def add(sig, at, gain):
        i = int(at*sr); e = min(n, i + len(sig))
        if 0 <= i < n: x[i:e] += gain*sig[:e-i]
    L = int(.45*sr); r = rng.normal(0, 1, L); soft = np.convolve(r, np.ones(40)/40, "same")
    whoosh = soft * np.sin(np.linspace(0, np.pi, L))**2; whoosh /= np.abs(whoosh).max()
    tt = np.arange(int(.12*sr))/sr
    pop = np.sin(2*np.pi*(520 + 900*tt)*tt) * np.exp(-tt*38) * np.minimum(1, tt*400)
    for i, sc in enumerate(story["scenes"]):
        if i: add(whoosh, sc["start"], .10)
        key = {"points": "items", "workflow": "nodes", "stats": "items", "screenshot": "focus"}.get(sc["type"])
        if key and sc.get(key):
            for at in times(sc[key], sc, lead=1.2 if key == "focus" else .5): add(pop, at, .10)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes())


def mux(story, base, video, out, tmp):
    full = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    D = f"{story['duration']:.3f}"
    inputs = ["-i", video]; chains = []; mixes = []; idx = 1
    voice, music = story.get("voiceover"), story.get("music")
    if voice:
        inputs += ["-i", full(voice)]
        chains.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=mono,apad,atrim=0:{D}" + (",asplit=2[v][key]" if music else "[v]"))
        mixes.append("[v]"); idx += 1
    if music:
        inputs += ["-stream_loop", "-1", "-i", full(music)]
        fade = max(0, story["duration"] - 2)
        chains.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=mono,atrim=0:{D},volume={story.get('music_volume', 0.15)},"
                      f"afade=t=out:st={fade:.2f}:d=2[m]")
        if voice: chains.append("[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md]"); mixes.append("[md]")
        else: mixes.append("[m]")
        idx += 1
    if story.get("sfx", True):
        sfx = os.path.join(tmp, "sfx.wav"); make_sfx(story, sfx); inputs += ["-i", sfx]
        chains.append(f"[{idx}:a]anull[s]"); mixes.append("[s]"); idx += 1
    cmd = ["ffmpeg", "-loglevel", "error", "-y"] + inputs
    if mixes:
        tail = f"amix=inputs={len(mixes)}:normalize=0" if len(mixes) > 1 else "anull"
        if voice or music: tail += ",loudnorm=I=-14:TP=-1.5,aresample=48000"
        chains.append("".join(mixes) + tail + "[a]")
        cmd += ["-filter_complex", ";".join(chains), "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    else:
        cmd += ["-map", "0:v"]
    cmd += ["-c:v", "copy", "-t", D, "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)


# ------------------------------------------------------------------ render
def render_chunk(job):
    story, base, fmt, first, last, path = job
    cv2.setNumThreads(1)
    ctx = Ctx(story, base, fmt)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ctx.W}x{ctx.H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                          "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for fi in range(first, last):
        p.stdin.write(frame(ctx, fi/FPS).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError("ffmpeg failed while encoding")
    return ctx.warnings


def render(story, base, fmt, out):
    total = int(round(story["duration"]*FPS)); cores = max(1, os.cpu_count() or 1)
    tmp = tempfile.mkdtemp(prefix="walk_")
    try:
        cuts = [total*i//cores for i in range(cores + 1)]
        jobs = [(story, base, fmt, cuts[i], cuts[i+1], os.path.join(tmp, f"part{i}.mp4")) for i in range(cores) if cuts[i+1] > cuts[i]]
        with Pool(len(jobs)) as pool: warns = pool.map(render_chunk, jobs)
        lst = os.path.join(tmp, "list.txt")
        open(lst, "w").write("".join(f"file '{j[5]}'\n" for j in jobs))
        silent = os.path.join(tmp, "video.mp4")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
        path = f"{out}-{fmt}.mp4"
        mux(story, base, silent, path, tmp)
        print(path)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return set().union(*warns)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("check", "stills", "render"))
    ap.add_argument("storyboard")
    ap.add_argument("--format", default="both", choices=("landscape", "portrait", "both"))
    ap.add_argument("--out", default="walkthrough", help="output name without extension")
    ap.add_argument("--times", help="stills only: comma-separated seconds")
    a = ap.parse_args()
    story, base = load_story(a.storyboard)
    fmts = ("landscape", "portrait") if a.format == "both" else (a.format,)
    warnings = set()
    for fmt in fmts:
        if a.mode == "check":
            ctx = Ctx(story, base, fmt)
            for t in review_times(story): frame(ctx, t)
            warnings |= ctx.warnings
        elif a.mode == "stills":
            warnings |= stills(story, base, fmt, a.out, [float(x) for x in a.times.split(",")] if a.times else None)
        else:
            warnings |= render(story, base, fmt, a.out)
    for w in sorted(warnings): print("WARNING:", w)
    if a.mode == "check":
        print(f"{len(story['scenes'])} scenes, {story['duration']:.1f}s:", "OK" if not warnings else f"{len(warnings)} warning(s)")


if __name__ == "__main__":
    main()
