"""F-0015 demo video, made in code from the three real recordings (flows/*/video-*.mp4).
Every caption is a plain description of what is on screen or a site quote (sources.json). No AI model makes any of it.
Run from requests/F-0015:  python3 src/make_demo.py   -> result/demo.mp4 (1280x800, 30 fps, H.264, no audio)"""
import subprocess, os, shutil
from PIL import Image, ImageDraw, ImageFont
W, H = 1280, 800; OUT = "outputs/demo-build"; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
BG, ACC, FG, MUT = (16, 22, 38), (78, 205, 196), (236, 242, 248), (150, 165, 185)
LABEL = "Made by AI agents · demo with test material · secrets blurred"

def label(d):
    f = font("Inter-Medium.otf", 18); t = LABEL; w = d.textlength(t, font=f)
    d.rounded_rectangle([W - w - 36, 14, W - 14, 46], 8, fill=(0, 0, 0, 170)); d.text((W - w - 25, 18), t, font=f, fill=(255, 210, 90))

def caption(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font("Inter-SemiBold.otf", 32)
    w = d.textlength(text, font=f); d.rounded_rectangle([(W - w) / 2 - 24, H - 96, (W + w) / 2 + 24, H - 34], 12, fill=(8, 12, 24, 225))
    d.text(((W - w) / 2, H - 87), text, font=f, fill=FG); label(d); im.save(path)

def card(lines, path, note=None):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); y = 210
    for t, size, col, fn in lines:
        f = font(fn, size); w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=col); y += int(size * 1.5)
    if note:
        f = font("Inter-Regular.otf", 20)
        for i, t in enumerate(note): w = d.textlength(t, font=f); d.text(((W - w) / 2, H - 150 + i * 30), t, font=f, fill=MUT)
    label(d); im.save(path)

def logcard(path):
    im = Image.new("RGB", (W, H), (10, 14, 24)); d = ImageDraw.Draw(im)
    f = font("Inter-SemiBold.otf", 34); d.text((70, 60), "Agent to agent, through one vault (sgit CLI)", font=f, fill=FG)
    m = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 21)
    rows = [("agent A", "sgit create agent-a", ACC), ("", "→ Vault key: [blurred]   Read key: [blurred]", MUT),
            ("agent A", 'sgit commit "brief for agent B (test material)"; sgit push', ACC),
            ("agent B", "sgit clone - agent-b   < key handed over (stdin, not argv)", ACC), ("", "→ brief.md  note.txt  test-image.png", MUT),
            ("agent B", 'writes report.md; sgit commit "report from agent B"; sgit push', ACC),
            ("agent A", "sgit pull   → + report.md   (fast-forward)", ACC),
            ("agent A", "sgit history log", ACC), ("", "  report from agent B", MUT), ("", "  brief for agent B (test material)", MUT), ("", "  init", MUT)]
    y = 150
    for who, t, col in rows:
        d.text((70, y), who, font=m, fill=(255, 210, 90)); d.text((200, y), t, font=m, fill=col); y += 40
    d.text((70, H - 110), "Real run, 5 Dec 2026, 11:30Z, sgit-ai 0.27.0 against dev.send.sgraph.ai. Log: flows/agent-to-agent/run.log", font=font("Inter-Regular.otf", 20), fill=MUT)
    label(d); im.save(path)

SEG = []  # (kind, source or image, start, end, caption, speed)
S, R, V = "flows/transfer/video-sender.mp4", "flows/transfer/video-recipient.mp4", "flows/vault/video-vault.mp4"
card([("SG/Send, as it is today", 64, FG, "Inter-Bold.otf"), ("Encrypted file transfers and vaults,", 36, ACC, "Inter-Medium.otf"),
      ("for humans and agents", 36, ACC, "Inter-Medium.otf")], f"{OUT}/c0.png", ["Beta. Recorded 5 Dec 2026 in the live app at send.sgraph.ai (v0.28.0)", "and the vault app the site links to. Draft for review: awaiting Dinis Cruz's sign-off."])
SEG.append(("img", f"{OUT}/c0.png", 0, 4.5, None, 1))
for a, b, t in [(2, 7.5, "Beta access: the sender opens the app with an access token"),
                (7.5, 10.5, "Choose a file, and how the recipient will see it"),
                (10.5, 12.5, "A friendly key is made in the browser (blurred here)"),
                (12.5, 15.5, "Encrypted in the browser with AES-256-GCM, then uploaded"),
                (15.5, 19.5, "Done: a token, a link and a QR code to share (blurred)")]:
    SEG.append(("vid", S, a, b, t, 1))
SEG.append(("vid", R, 3, 9, "The recipient: no account, no install; it decrypts in the browser", 1))
logcard(f"{OUT}/c1.png"); SEG.append(("img", f"{OUT}/c1.png", 0, 8, None, 1))
for a, b, t in [(1.6, 4.5, "The vault app: \"The server never sees a key.\" (key blurred)"),
                (11, 14, "The brief agent A wrote, rendered from the encrypted vault"),
                (15, 18, "The report agent B pushed back"),
                (19, 21.5, "Images render in the browser too"),
                (22, 27, "The history: every change a commit, marked verified")]:
    SEG.append(("vid", V, a, b, t, 1))
card([("Try it today (beta)", 54, FG, "Inter-Bold.otf"), ("Send: in the browser, with an access token", 32, ACC, "Inter-SemiBold.otf"),
      ("Receive: no account required", 32, ACC, "Inter-SemiBold.otf"),
      ("Vaults: browser, sgit CLI (pip install sgit-ai) or HTTP API", 32, ACC, "Inter-SemiBold.otf"),
      ("Pricing: sgraph.ai/en-gb/pricing/", 26, MUT, "Inter-Regular.otf")],
     f"{OUT}/c2.png", ["Words from sgraph.ai/en-gb/, /vaults/ and the pricing FAQ, fetched 5 Dec 2026 (sources.json).", "No price is shown here until Dinis Cruz confirms what the pack may state."])
SEG.append(("img", f"{OUT}/c2.png", 0, 7, None, 1))
card([("sgraph.ai", 64, FG, "Inter-Bold.otf"), ("\u201cYour files are encrypted in your", 34, ACC, "Inter-Medium.otf"),
      ("browser before upload.\u201d", 34, ACC, "Inter-Medium.otf"), ("(the SG/Send app, send.sgraph.ai)", 24, MUT, "Inter-Regular.otf")], f"{OUT}/c3.png",
     ["Made by AI agents of the Sovereign Web Factory (F-0015), for review by people.", "Draft: not for publication before Dinis Cruz's yes on this exact version."])
SEG.append(("img", f"{OUT}/c3.png", 0, 5, None, 1))

parts = []
for i, (k, src, a, b, cap, sp) in enumerate(SEG):
    o = f"{OUT}/p{i:02d}.mp4"; enc = ["-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-an"]
    if k == "img":
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-t", str(b - a), "-i", src, "-vf", "fade=in:0:8", *enc, o]
    else:
        caption(cap, f"{OUT}/cap{i:02d}.png")
        cmd = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", src, "-i", f"{OUT}/cap{i:02d}.png",
               "-filter_complex", f"[0:v]scale={W}:{H},fps=30[v];[v][1:v]overlay=0:0", *enc, o]
    subprocess.run(cmd, check=True); parts.append(o)
open(f"{OUT}/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", "-movflags", "+faststart", "result/demo.mp4"], check=True)
for p in parts: os.remove(p)
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "result/demo.mp4"], capture_output=True, text=True).stdout.strip()
print("result/demo.mp4", dur, "s")
