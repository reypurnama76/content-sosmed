import os, sys
sys.path.insert(0, "/home/claude/work/feed")
from compose import *
C = "/home/claude/work/feed/cap/ryeo/"; O = "/home/claude/work/feed/out/ryeo/"; os.makedirs(O, exist_ok=True)
N = 10
cover(O + "01.jpg", C + "m-hero.png", "Product landing page", "Ryeo",
      "A quiet smartwatch, and a landing page that lets you feel every detail.", N, anchor="center")
dw = 940; fw, fh, *_ = frame_rect("desktop", dw)
# 02 video hero
b = Image.new("RGBA", (W, H), BG)
header(b, 2, N, "First screen", "Stop the scroll in one second", "A giant watch, two short lines and a live clock. Scroll, and the camera moves in.")
scr = draw_frame(b, "desktop", (W - fw) // 2, H - 90 - fh, dw)
video_slide(O + "02.mp4", b, scr, C + "v-d-hero.mp4", start=1.5, dur=6.5, speed=1.4)
# 03 trio
b = Image.new("RGBA", (W, H), BG)
header(b, 3, N, "Responsive", "One landing page, every screen", "The same calm layout on desktop, tablet and phone, rebuilt for each size.")
draw_frame(b, "desktop", 70, 640, 760, C + "d-hero.png")
draw_frame(b, "tablet", 650, 760, 330, C + "t-hero.png")
draw_frame(b, "mobile", 860, 900, 170, C + "m-hero.png")
b.convert("RGB").save(O + "03.jpg", quality=93)
# 04 lens
b = Image.new("RGBA", (W, H), BG)
header(b, 4, N, "Look closer", "Four details you can feel", "A lens moves over the crown, glass, strap and sensor. Each one gets a single, clear sentence.")
draw_frame(b, "desktop", 70, 660, 780, C + "d-lens.png")
draw_frame(b, "mobile", 790, 760, 230, C + "m-lens.png")
b.convert("RGB").save(O + "04.jpg", quality=93)
# 05 video inside
b = Image.new("RGBA", (W, H), BG)
header(b, 5, N, "Inside", "The watch comes apart in five layers", "Keep scrolling and every layer slides out with its job written next to it.")
scr = draw_frame(b, "desktop", (W - fw) // 2, H - 90 - fh, dw)
video_slide(O + "05.mp4", b, scr, C + "v-d-inside.mp4", start=1.5, dur=7.0, speed=2.0)
# 06 video straps
b = Image.new("RGBA", (W, H), BG)
header(b, 6, N, "Straps", "Pick a strap, the screen follows", "Tap a colour and the strap changes. The watch face wallpaper changes with it.")
scr = draw_frame(b, "desktop", (W - fw) // 2, H - 90 - fh, dw)
video_slide(O + "06.mp4", b, scr, C + "v-d-straps.mp4", start=1.6, dur=5.5)
# 07 straps tablet + phone
b = Image.new("RGBA", (W, H), BG)
header(b, 7, N, "Tablet and phone", "The strap picker works everywhere", "Big swatches, thumb-friendly buttons and the price right where you decide.")
draw_frame(b, "tablet", 110, 600, 440, C + "t-straps.png")
draw_frame(b, "mobile", 600, 600, 340, C + "m-straps.png")
b.convert("RGB").save(O + "07.jpg", quality=93)
# 08 rings
b = Image.new("RGBA", (W, H), BG)
header(b, 8, N, "Health", "Three rings, no pressure", "Move, sleep and calm explained in plain words, with simple animated rings.")
draw_frame(b, "desktop", (W - 940) // 2, H - 90 - frame_rect("desktop", 940)[1], 940, C + "d-day.png")
b.convert("RGB").save(O + "08.jpg", quality=93)
# 09 specs
b = Image.new("RGBA", (W, H), BG)
header(b, 9, N, "Specs", "The short list, easy to scan", "Battery, water, case, screen. No wall of numbers, just what people actually ask.")
draw_frame(b, "desktop", 70, 660, 780, C + "d-specs.png")
draw_frame(b, "mobile", 790, 740, 230, C + "m-specs.png")
b.convert("RGB").save(O + "09.jpg", quality=93)
cta(O + "10.jpg", 10, N, "Launching a product?", "Let's build a landing page that makes people stop scrolling.",
    "Ryeo is a concept project designed and built by MATRYX.")
print("ok")
