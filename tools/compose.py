"""Compose carousel slides (image + video) for a project in the MATRYX feed style."""
import os, subprocess
from PIL import Image, ImageDraw
from carousel import *

def header(base, idx, total, kicker, title, body, dark=False):
    chrome(base, idx, total, dark)
    d = ImageDraw.Draw(base)
    d.text((70, 170), kicker.upper(), font=font("manrope-600.ttf", 24), fill=BRONZE)
    y = text_block(d, 70, 212, title, font("syne-800.ttf", 58), BG if dark else TX, W - 140, 1.08)
    y = text_block(d, 70, y + 16, body, font("manrope-400.ttf", 31), "#CFCBBE" if dark else SUB, W - 160, 1.35)
    return y

def frame_rect(kind, w):
    """returns (frame_w, frame_h, screen_x, screen_y, screen_w, screen_h, radius_frame, radius_screen)"""
    if kind == "desktop":
        sh = round(w * 900 / 1440); bar = 40
        return w, sh + bar, 0, bar, w, sh, 22, 0
    if kind == "tablet":
        pad = round(w * 0.035); sw = w - 2 * pad; sh = round(sw * 1194 / 834)
        return w, sh + 2 * pad, pad, pad, sw, sh, round(w * 0.07), round(w * 0.04)
    pad = round(w * 0.04); sw = w - 2 * pad; sh = round(sw * 844 / 390)
    return w, sh + 2 * pad, pad, pad, sw, sh, round(w * 0.16), round(w * 0.12)

def draw_frame(base, kind, x, y, w, shot=None, crop_top=0.0):
    fw, fh, sx, sy, sw, sh, rf, rs = frame_rect(kind, w)
    body = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    if kind == "desktop":
        bd.rounded_rectangle([0, 0, fw - 1, fh - 1], rf, fill="#DCD8CC")
        for i, c in enumerate(["#D9A39A", "#E5CC95", "#A9C1A1"]):
            bd.ellipse([20 + i * 24, 13, 33 + i * 24, 26], fill=c)
    else:
        bd.rounded_rectangle([0, 0, fw - 1, fh - 1], rf, fill="#1D211F")
    if shot:
        img = Image.open(shot).convert("RGB")
        ratio = sh / sw
        top = int(img.height * crop_top)
        img = img.crop((0, top, img.width, min(img.height, top + int(img.width * ratio))))
        img = img.resize((sw, sh), Image.LANCZOS)
        m = Image.new("L", (sw, sh), 0)
        if kind == "desktop":
            ImageDraw.Draw(m).rounded_rectangle([0, -rf, sw - 1, sh - 1], rf, fill=255)
        else:
            ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], rs, fill=255)
        body.paste(img, (sx, sy), m)
    sh_ = Image.new("RGBA", (fw + 120, fh + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh_).rounded_rectangle([60, 60, 60 + fw, 60 + fh], rf, fill=(20, 25, 22, 70))
    sh_ = sh_.filter(ImageFilter.GaussianBlur(26))
    base.alpha_composite(sh_, (x - 60, y - 60 + 16))
    base.alpha_composite(body, (x, y))
    return (x + sx, y + sy, sw, sh, rs if kind != "desktop" else rf)

def video_slide(out_mp4, base, screen, clip, start=0.0, dur=7.0, speed=1.0):
    """overlay a screen recording into the screen rect of a prepared background."""
    sx, sy, sw, sh, r = screen
    tmp = out_mp4 + ".bg.png"; base.convert("RGB").save(tmp)
    mask = out_mp4 + ".mask.png"
    m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], r, fill=255); m.save(mask)
    vf = (f"[1:v]trim=start={start},setpts=(PTS-STARTPTS)/{speed},scale={sw}:{sh}:force_original_aspect_ratio=increase,"
          f"crop={sw}:{sh}:0:0,format=yuva420p[v];[2:v]format=gray[m];[v][m]alphamerge[vm];"
          f"[0:v][vm]overlay={sx}:{sy}:shortest=1,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", tmp, "-i", clip,
                    "-loop", "1", "-i", mask, "-filter_complex", vf, "-map", "[o]", "-t", str(dur), "-r", "30",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-movflags", "+faststart", "-an", out_mp4], check=True)
    # Instagram accepts silent videos, but add a silent track for safety
    tmp2 = out_mp4 + ".a.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out_mp4, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-shortest", "-c:v", "copy", "-c:a", "aac", tmp2], check=True)
    os.replace(tmp2, out_mp4); os.remove(tmp); os.remove(mask)

def cover(out, photo, kicker, name, pitch, total, anchor="center"):
    base = Image.new("RGBA", (W, H), BG)
    base.paste(fit(Image.open(photo).convert("RGB"), W, H, anchor), (0, 0))
    g = Image.new("L", (1, H))
    for y in range(H): g.putpixel((0, y), int(max(0, (y - H * 0.35) / (H * 0.65)) ** 1.4 * 235))
    dk = Image.new("RGBA", (W, H), (20, 26, 22, 255)); dk.putalpha(g.resize((W, H))); base.alpha_composite(dk)
    t = Image.new("L", (1, H))
    for y in range(H): t.putpixel((0, y), int(max(0, 1 - y / 260) * 120))
    t2 = Image.new("RGBA", (W, H), (20, 26, 22, 255)); t2.putalpha(t.resize((W, H))); base.alpha_composite(t2)
    chrome(base, 1, total, dark=True)
    d = ImageDraw.Draw(base)
    nf = font("syne-800.ttf", 150 if len(name) <= 7 else 112)
    d.text((70, H - 470), kicker.upper(), font=font("manrope-600.ttf", 26), fill=BRONZE)
    d.text((64, H - 430), name, font=nf, fill=BG)
    text_block(d, 70, H - 245, pitch, font("manrope-400.ttf", 34), "#DCD8CC", W - 160, 1.35)
    d.text((70, H - 100), "Concept project", font=font("manrope-500.ttf", 24), fill="#A9A497")
    f = font("manrope-600.ttf", 26); s = "Swipe for more"; d.text((W - 70 - d.textlength(s, font=f), H - 102), s, font=f, fill=BG)
    base.convert("RGB").save(out, quality=93)

def cta(out, idx, total, q, line, note):
    base = Image.new("RGBA", (W, H), DARK); chrome(base, idx, total, dark=True); d = ImageDraw.Draw(base)
    y = text_block(d, 70, 420, q, font("syne-800.ttf", 76), BG, W - 140, 1.08)
    y = text_block(d, 70, y + 30, line, font("manrope-400.ttf", 40), "#CFCBBE", W - 160, 1.3)
    d.line([(70, y + 60), (190, y + 60)], fill=BRONZE, width=4)
    d.text((70, y + 100), "Free quote within 24 hours", font=font("manrope-600.ttf", 36), fill=BRONZE)
    d.text((70, y + 156), "Link in bio  ·  itsmatryx.com", font=font("manrope-500.ttf", 32), fill=BG)
    d.text((70, H - 110), note, font=font("manrope-400.ttf", 24), fill="#8D9189")
    base.convert("RGB").save(out, quality=93)
