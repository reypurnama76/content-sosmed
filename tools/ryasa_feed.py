import os, sys
sys.path.insert(0, "/home/claude/work/feed")
from compose import *
C = "/home/claude/work/feed/cap/ryasa/"; O = "/home/claude/work/feed/out/ryasa2/"; os.makedirs(O, exist_ok=True)
N = 10

cover(O + "01.jpg", "/home/claude/matryx-portfolio/public/demos/ryasa/assets/img/hero.jpg", "Boutique villa website", "Ryasa",
      "Four private villas in Ubud, Bali. A calm website that makes guests want to book.", N)

# 02 video: phone hero scroll
b = Image.new("RGBA", (W, H), BG)
y = header(b, 2, N, "First screen", "Sell the feeling before the facts", "A full-bleed jungle view and one line about mornings in Ubud. Scroll, and the booking form slides up.")
pw = 400; fw, fh, *_ = frame_rect("mobile", pw)
scr = draw_frame(b, "mobile", (W - fw) // 2, H - 60 - fh, pw)
video_slide(O + "02.mp4", b, scr, C + "v-m-hero.mp4", start=0.3, dur=6.0)

# 03 image: every screen (desktop + tablet + phone)
b = Image.new("RGBA", (W, H), BG)
header(b, 3, N, "Responsive", "One website, every screen", "Designed for desktop, tablet and phone, so it looks right wherever guests find it.")
draw_frame(b, "desktop", 70, 640, 760, C + "d-hero.png")
draw_frame(b, "tablet", 650, 760, 330, C + "t-inside.png")
draw_frame(b, "mobile", 860, 900, 170, C + "m-hero.png")
b.convert("RGB").save(O + "03.jpg", quality=93)

# 04 video: desktop villas glide
b = Image.new("RGBA", (W, H), BG)
header(b, 4, N, "Villas", "Four villas, one smooth row", "Scroll down and the villa cards glide sideways. Tap one to open its own page.")
dw = 940; fw, fh, *_ = frame_rect("desktop", dw)
scr = draw_frame(b, "desktop", (W - fw) // 2, H - 90 - fh, dw)
video_slide(O + "04.mp4", b, scr, C + "v-d-villas.mp4", start=0.4, dur=7.0, speed=1.55)

# 05 image: phone booking + inside
b = Image.new("RGBA", (W, H), BG)
header(b, 5, N, "On the phone", "Check dates and look inside", "The date picker sits right under the hero, and room tabs let guests move through each villa with a tap.")
draw_frame(b, "mobile", 150, 560, 360, C + "m-book.png")
draw_frame(b, "mobile", 570, 560, 360, C + "m-inside.png")
b.convert("RGB").save(O + "05.jpg", quality=93)

# 06 video: desktop day by the clock
b = Image.new("RGBA", (W, H), BG)
header(b, 6, N, "Storytelling", "A day at Ryasa, told by the clock", "From 6:00 mist to 19:00 lights low. Each hour gets its own photo as you scroll.")
scr = draw_frame(b, "desktop", (W - fw) // 2, H - 90 - fh, dw)
video_slide(O + "06.mp4", b, scr, C + "v-d-day.mp4", start=1.5, dur=7.5, speed=2.3)

# 07 image: tablet
b = Image.new("RGBA", (W, H), BG)
header(b, 7, N, "Tablet", "Just as calm on a tablet", "Big photos, clear text and touch-friendly cards on iPad-sized screens.")
draw_frame(b, "tablet", 120, 600, 420, C + "t-hero.png")
draw_frame(b, "tablet", 560, 600, 420, C + "t-inside.png")
b.convert("RGB").save(O + "07.jpg", quality=93)

# 08 video: phone dark mode + language
b = Image.new("RGBA", (W, H), BG)
header(b, 8, N, "Details", "Dark mode and two languages", "One tap for dark mode, one tap for Indonesian. The choice is remembered on every page.")
scr = draw_frame(b, "mobile", (W - 400) // 2, H - 60 - frame_rect("mobile", 400)[1], 400)
video_slide(O + "08.mp4", b, scr, C + "v-m-modes.mp4", start=0.6, dur=6.5)

# 09 image: villa page desktop + phone
b = Image.new("RGBA", (W, H), BG)
header(b, 9, N, "Villa pages", "Every villa gets its own page", "Photos, rooms and guest details for each villa, with a quick way back to the others.")
draw_frame(b, "desktop", 70, 640, 800, C + "d-villa.png")
draw_frame(b, "mobile", 780, 760, 230, C + "m-villa.png")
b.convert("RGB").save(O + "09.jpg", quality=93)

cta(O + "10.jpg", 10, N, "Run a villa or a boutique stay?", "Let's build a website that guests remember.",
    "Ryasa is a concept project designed and built by MATRYX.")
print("ok")
