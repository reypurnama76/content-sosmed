"""Capture screenshots and crisp scroll recordings of a local site on desktop/tablet/mobile.
Usage: python3 capture.py <config.json>
config: {"base": url, "out": dir, "shots": [...], "videos": [...]}
shot:  {"name","device":"desktop|tablet|mobile","path":"index.html","target":"#css"|null,"y":px|null,"offset":px,"wait":ms,"actions":[...]}
video: {"name","device","path","target","steps":[["wheel",dy,ms],["click",sel],["wait",ms]],"seconds":n}
"""
import asyncio, base64, json, os, subprocess, sys, time
from playwright.async_api import async_playwright

NM = "/home/claude/work/node_modules/@fontsource/"
FONT_FILES = {
    "young-serif-400": NM + "young-serif/files/young-serif-latin-400-normal.woff2",
    "manrope-400": NM + "manrope/files/manrope-latin-400-normal.woff2",
    "manrope-500": NM + "manrope/files/manrope-latin-500-normal.woff2",
    "manrope-600": NM + "manrope/files/manrope-latin-600-normal.woff2",
    "manrope-700": NM + "manrope/files/manrope-latin-700-normal.woff2",
}
GF_CSS = "".join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:block;src:url(https://fonts.local/{key}.woff2) format('woff2')}}"
    for key, fam, w in [("young-serif-400", "Young Serif", 400), ("manrope-400", "Manrope", 400), ("manrope-500", "Manrope", 500),
                        ("manrope-600", "Manrope", 600), ("manrope-700", "Manrope", 700)])

HIDE_PH = """
(function(){const re=/\\[(PRICE|SIZE|[A-Z ]{3,})\\]/;function hide(){const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(re.test(n.nodeValue)){let el=n.parentElement;const box=el.closest('[data-from],.facts span,.stat,.fact,li,label,div');(el||box).style.visibility='hidden';}}}
document.addEventListener('DOMContentLoaded',()=>{hide();setInterval(hide,300);});})();
"""

DEVICES = {
    "desktop": dict(viewport={"width": 1440, "height": 900}, device_scale_factor=2),
    "tablet": dict(viewport={"width": 834, "height": 1194}, device_scale_factor=2, is_mobile=True, has_touch=True),
    "mobile": dict(viewport={"width": 390, "height": 844}, device_scale_factor=3, is_mobile=True, has_touch=True),
}

async def route_fonts(route):
    url = route.request.url
    if "fonts.googleapis.com" in url:
        return await route.fulfill(status=200, content_type="text/css", body=GF_CSS)
    if url.startswith("https://fonts.local/"):
        key = url.rsplit("/", 1)[1].replace(".woff2", "")
        return await route.fulfill(status=200, content_type="font/woff2", body=open(FONT_FILES[key], "rb").read())
    if url.startswith("http://localhost") or "ryvelle.pages.dev" in url or url.startswith("file:") or url.startswith("data:"):
        return await route.continue_()
    return await route.abort()

async def new_page(b, device, init=None):
    ctx = await b.new_context(**DEVICES[device], reduced_motion="no-preference")
    await ctx.route("**/*", route_fonts)
    await ctx.add_init_script(HIDE_PH)
    if init:
        await ctx.add_init_script(init)
    return ctx, await ctx.new_page()

async def go(page, base, path, wait=2500):
    await page.goto(base + path, wait_until="networkidle")
    await page.evaluate("document.fonts.ready")
    await page.wait_for_timeout(wait)

async def do_actions(page, actions):
    for a in actions or []:
        if a[0] == "click":
            await page.click(a[1]); await page.wait_for_timeout(a[2] if len(a) > 2 else 900)
        elif a[0] == "wheel":
            n = max(1, a[2] // 40)
            for _ in range(n):
                await page.mouse.wheel(0, a[1] / n); await page.wait_for_timeout(40)
        elif a[0] == "wait":
            await page.wait_for_timeout(a[1])
        elif a[0] == "js":
            await page.evaluate(a[1]); await page.wait_for_timeout(a[2] if len(a) > 2 else 600)

async def scroll_to(page, target, y, offset):
    if target:
        yy = await page.evaluate(f"(()=>{{const e=document.querySelector('{target}');return e.getBoundingClientRect().top+window.scrollY}})()")
    else:
        yy = y or 0
    yy += offset or 0
    # glide there with wheel so scroll-driven animations run
    cur = await page.evaluate("window.scrollY")
    dist = yy - cur
    steps = max(1, int(abs(dist) / 120))
    await page.mouse.move(400, 400)
    for _ in range(steps):
        await page.mouse.wheel(0, dist / steps); await page.wait_for_timeout(35)
    await page.wait_for_timeout(1400)
    now = await page.evaluate("window.scrollY")
    if abs(now - yy) > 40:  # fallback if wheel is captured
        await page.evaluate(f"window.scrollTo(0,{yy})"); await page.wait_for_timeout(1400)

async def shot(b, base, out, s):
    ctx, p = await new_page(b, s["device"], s.get("init"))
    await go(p, base, s.get("path", ""), s.get("load_wait", 2500))
    if s.get("target") or s.get("y") or s.get("offset"):
        await scroll_to(p, s.get("target"), s.get("y"), s.get("offset"))
    await do_actions(p, s.get("actions"))
    await p.wait_for_timeout(s.get("wait", 600))
    await p.screenshot(path=os.path.join(out, s["name"] + ".png"))
    await ctx.close()

async def video(b, base, out, v):
    ctx, p = await new_page(b, v["device"], v.get("init"))
    await go(p, base, v.get("path", ""), v.get("load_wait", 2500))
    if v.get("target") or v.get("y") or v.get("offset"):
        await scroll_to(p, v.get("target"), v.get("y"), v.get("offset"))
    await p.mouse.move(400, 400)
    cdp = await ctx.new_cdp_session(p)
    frames = []
    def on_frame(ev):
        frames.append((time.time(), ev["data"]))
        asyncio.ensure_future(cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]}))
    cdp.on("Page.screencastFrame", on_frame)
    vp = DEVICES[v["device"]]["viewport"]; dpr = DEVICES[v["device"]]["device_scale_factor"]
    await cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92,
                                             "maxWidth": vp["width"] * dpr, "maxHeight": vp["height"] * dpr, "everyNthFrame": 1})
    await p.wait_for_timeout(500)
    await do_actions(p, v["steps"])
    await p.wait_for_timeout(600)
    t_end = time.time()
    await cdp.send("Page.stopScreencast")
    await ctx.close()
    # write frames with real timing, resample to 30fps
    tmp = os.path.join(out, "_" + v["name"]); os.makedirs(tmp, exist_ok=True)
    lines = []
    for i, (t, data) in enumerate(frames):
        fn = os.path.join(tmp, f"{i:05d}.jpg"); open(fn, "wb").write(base64.b64decode(data))
        dur = (frames[i + 1][0] - t) if i + 1 < len(frames) else max(0.05, t_end - t)
        lines += [f"file '{fn}'", f"duration {max(dur, 0.001):.4f}"]
    lines.append(f"file '{fn}'")
    open(tmp + ".txt", "w").write("\n".join(lines))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", tmp + ".txt",
                    "-vf", "fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-pix_fmt", "yuv420p", os.path.join(out, v["name"] + ".mp4")], check=True)
    subprocess.run(["rm", "-rf", tmp, tmp + ".txt"])
    print("video", v["name"], len(frames), "frames")

async def main(cfg):
    os.makedirs(cfg["out"], exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in cfg.get("shots", []):
            if cfg.get("only") and s["name"] not in cfg["only"]: continue
            try: await shot(b, cfg["base"], cfg["out"], s); print("shot", s["name"])
            except Exception as e: print("FAIL shot", s["name"], e)
        for v in cfg.get("videos", []):
            if cfg.get("only") and v["name"] not in cfg["only"]: continue
            try: await video(b, cfg["base"], cfg["out"], v)
            except Exception as e: print("FAIL video", v["name"], e)
        await b.close()

if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2: cfg["only"] = sys.argv[2].split(",")
    asyncio.run(main(cfg))
