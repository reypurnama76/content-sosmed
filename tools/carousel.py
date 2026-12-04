"""MATRYX feed carousel renderer (1080x1350, 4:5)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = "/home/claude/work/fonts/"
W, H = 1080, 1350
BG = "#E8E6DE"; PANEL = "#F3F1E9"; TX = "#252B27"; SUB = "#5A615C"; BRONZE = "#B49A72"; DARK = "#252B27"

def font(name, size): return ImageFont.truetype(F + name, size)

def rounded(img, r):
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], r, fill=255)
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.paste(img, (0, 0), m); return out

def shadow_paste(base, img, xy, r=28, blur=28, offset=18, alpha=70):
    w, h = img.size
    sh = Image.new("RGBA", (w + blur * 4, h + blur * 4), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([blur * 2, blur * 2, blur * 2 + w, blur * 2 + h], r, fill=(20, 25, 22, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh, (xy[0] - blur * 2, xy[1] - blur * 2 + offset))
    base.alpha_composite(rounded(img.convert("RGBA"), r), xy)

def fit(img, w, h, anchor="top"):
    """cover-crop to w x h"""
    iw, ih = img.size; s = max(w / iw, h / ih)
    img = img.resize((round(iw * s), round(ih * s)), Image.LANCZOS)
    iw, ih = img.size; x = (iw - w) // 2
    y = 0 if anchor == "top" else (ih - h) // 2 if anchor == "center" else ih - h
    return img.crop((x, y, x + w, y + h))

def browser(shot, w, crop_h=None):
    """desktop screenshot inside a minimal browser frame"""
    img = Image.open(shot).convert("RGB")
    if crop_h: img = img.crop((0, 0, img.width, int(img.width * crop_h)))
    h = round(img.height * w / img.width)
    img = img.resize((w, h), Image.LANCZOS)
    bar = 44
    fr = Image.new("RGB", (w, h + bar), "#DCD8CC")
    d = ImageDraw.Draw(fr)
    for i, c in enumerate(["#D9A39A", "#E5CC95", "#A9C1A1"]):
        d.ellipse([22 + i * 26, 15, 36 + i * 26, 29], fill=c)
    fr.paste(img, (0, bar)); return fr

def phone(shot, w, crop=None, top=0.0):
    img = Image.open(shot).convert("RGB")
    t = int(img.width * top)
    if crop: img = img.crop((0, t, img.width, t + int(img.width * crop)))
    h = round(img.height * w / img.width)
    img = img.resize((w, h), Image.LANCZOS)
    pad = max(10, w // 28)
    fr = Image.new("RGB", (w + pad * 2, h + pad * 2), "#1D211F")
    fr.paste(rounded(img, w // 9), (pad, pad), rounded(img, w // 9))
    return rounded(fr, w // 7)

def text_block(d, x, y, text, f, fill, max_w, spacing=1.18):
    words = text.split(); line = ""; lines = []
    for wd in words:
        t = (line + " " + wd).strip()
        if d.textlength(t, font=f) <= max_w: line = t
        else: lines.append(line); line = wd
    lines.append(line)
    lh = int(f.size * spacing)
    for i, ln in enumerate(lines): d.text((x, y + i * lh), ln, font=f, fill=fill)
    return y + len(lines) * lh

def chrome(base, idx, total, dark=False):
    d = ImageDraw.Draw(base)
    col = BG if dark else TX
    d.text((70, 64), "MATRYX", font=font("syne-800.ttf", 30), fill=col)
    t = f"{idx:02d} / {total:02d}"
    f = font("manrope-500.ttf", 26)
    d.text((W - 70 - d.textlength(t, font=f), 68), t, font=f, fill=BRONZE)

def feature_slide(idx, total, kicker, title, body, visual, vis_xy=None):
    base = Image.new("RGBA", (W, H), BG)
    chrome(base, idx, total)
    d = ImageDraw.Draw(base)
    d.text((70, 170), kicker.upper(), font=font("manrope-600.ttf", 24), fill=BRONZE)
    y = text_block(d, 70, 212, title, font("syne-800.ttf", 60), TX, W - 140, 1.08)
    y = text_block(d, 70, y + 18, body, font("manrope-400.ttf", 32), SUB, W - 160, 1.35)
    if vis_xy is None:
        vx = (W - visual.width) // 2; vy = max(y + 50, H - 70 - visual.height)
    else: vx, vy = vis_xy
    shadow_paste(base, visual, (vx, vy), r=28)
    return base.convert("RGB")
