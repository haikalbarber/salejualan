import subprocess, sys, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

SRC = sys.argv[1]
OUT = sys.argv[2]
# ---- Teks (tukar ikut kedai) ----
SHOP = "PABLO BARBERSHOP"
TAG1 = ("GAYA KEMAS.", "GAYA PADU.")
SERVICES = "FADE  •  TAPER  •  CROP  •  MULLET"
SUB2 = "Potongan ikut gaya anda"
CTA = "BOOK SEKARANG"
CONTACT = "WhatsApp: 010-382 2044"

W, H, FPS, DUR = 1080, 1920, 30, 15.0
N = int(FPS * DUR)
GOLD = (232, 190, 92)

src = Image.open(SRC).convert("RGB")
# buang UI lock screen (jam & notifikasi)
photo = src.crop((0, 650, src.width, 1850))
photo = ImageEnhance.Contrast(photo).enhance(1.08)
photo = ImageEnhance.Brightness(photo).enhance(1.12)

bg = photo.resize((W * 2, int(W * 2 * photo.height / photo.width)))
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2 if bg.height > H else 0,
              (bg.width + W) // 2, ((bg.height - H) // 2 if bg.height > H else 0) + H))
bg = bg.resize((W, H)).filter(ImageFilter.GaussianBlur(40))
bg = ImageEnhance.Brightness(bg).enhance(0.35)
bg_np = np.asarray(bg).astype(np.float32)

FG_W = W
FG_H = int(FG_W * photo.height / photo.width)
FG_Y = 300
big = photo.resize((int(FG_W * 1.2), int(FG_H * 1.2)), Image.LANCZOS)

def font(name, size):
    return ImageFont.truetype(name, size)
F_BLACK = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
F_XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f_title = font(F_XB, 128)
f_shop = font(F_BLACK, 64)
f_mid = font(F_XB, 52)
f_sub = font(F_SB, 46)
f_cta = font(F_XB, 74)
f_contact = font(F_SB, 54)

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3

def env(t, a, b, fin=0.4, fout=0.35):
    if t < a or t > b:
        return 0.0
    return min(ease((t - a) / fin), ease((b - t) / fout))

def text(draw, layer, s, f, y, alpha, color=(255, 255, 255), dy=0, shadow=True):
    if alpha <= 0:
        return
    bbox = draw.textbbox((0, 0), s, font=f)
    x = (W - (bbox[2] - bbox[0])) // 2 - bbox[0]
    yy = y + dy
    a = int(255 * alpha)
    if shadow:
        draw.text((x + 4, yy + 5), s, font=f, fill=(0, 0, 0, int(a * 0.6)))
    draw.text((x, yy), s, font=f, fill=color + (a,))

ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", OUT + ".wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                       "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

# ---- audio beat ringkas (95 BPM) ----
SR = 44100
ns = int(SR * DUR)
aud = np.zeros(ns, np.float32)
beat = 60 / 95
tt = np.arange(int(SR * 0.35)) / SR
kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 9)
rng = np.random.default_rng(1)
th = np.arange(int(SR * 0.06)) / SR
hat = rng.standard_normal(len(th)) * np.exp(-th * 70) * 0.25
hat = np.diff(hat, prepend=0)
ts = np.arange(int(SR * 0.25)) / SR
snare = (rng.standard_normal(len(ts)) * 0.5 + np.sin(2*np.pi*190*ts)) * np.exp(-ts * 18) * 0.45
chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66), (164.81, 207.65, 246.94)]
def add(sig, at, gain=1.0):
    i = int(at * SR)
    if i >= ns: return
    j = min(ns, i + len(sig))
    aud[i:j] += sig[:j - i] * gain
k = 0
t0 = 0.0
while t0 < DUR:
    add(kick, t0, 0.9)
    if k % 2 == 1: add(snare, t0, 0.8)
    add(hat, t0 + beat / 2, 0.8)
    if k % 4 == 0:
        ch = chords[(k // 4) % 4]
        tp = np.arange(int(SR * beat * 4)) / SR
        pad = sum(np.sin(2*np.pi*f*tp) + 0.3*np.sin(4*np.pi*f*tp) for f in ch)
        pad *= np.minimum(1, tp / 0.3) * np.exp(-tp * 0.5) * 0.06
        add(pad.astype(np.float32), t0)
    t0 += beat; k += 1
fade = np.ones(ns); fl = int(SR * 1.2)
fade[-fl:] = np.linspace(1, 0, fl); fade[:int(SR*0.3)] = np.linspace(0, 1, int(SR*0.3))
aud = aud * fade
aud = np.tanh(aud * 1.2) * 0.8
with wave.open(OUT + ".wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((aud * 32767).astype(np.int16).tobytes())

for i in range(N):
    t = i / FPS
    frame = Image.fromarray(bg_np.astype(np.uint8))
    # Ken Burns pada gambar
    z = 1.0 + 0.12 * (t / DUR)
    cw = int(big.width / z)
    ch_ = int(big.height / z)
    cx = (big.width - cw) // 2 + int(30 * (t / DUR))
    cy = (big.height - ch_) // 2 - int(20 * (t / DUR))
    fg = big.crop((cx, cy, cx + cw, cy + ch_)).resize((FG_W, FG_H), Image.BILINEAR)
    frame.paste(fg, (0, FG_Y))
    # gradient atas/bawah
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(80):
        a = int(255 * (1 - y / 80))
        d.line([(0, FG_Y + y), (W, FG_Y + y)], fill=(0, 0, 0, a))
        d.line([(0, FG_Y + FG_H - y), (W, FG_Y + FG_H - y)], fill=(0, 0, 0, a))
    # nama kedai & garisan emas (sentiasa)
    a0 = ease(t / 0.8) * ease((DUR - t) / 0.6)
    text(d, layer, SHOP, f_shop, 150, a0, GOLD)
    lw = int(260 * ease((t - 0.3) / 0.8))
    d.rectangle([(W - lw) // 2, 240, (W + lw) // 2, 246], fill=GOLD + (int(255 * a0),))
    # Babak 1
    e1 = env(t, 0.5, 4.6); e1b = env(t, 1.1, 4.6)
    text(d, layer, TAG1[0], f_title, 1490, e1, dy=int(40 * (1 - ease((t - 0.5) / 0.4))))
    text(d, layer, TAG1[1], f_title, 1630, e1b, GOLD, dy=int(40 * (1 - ease((t - 1.1) / 0.4))))
    # Babak 2
    e2 = env(t, 5.0, 9.4)
    text(d, layer, SERVICES, f_mid, 1530, e2, dy=int(30 * (1 - ease((t - 5.0) / 0.4))))
    text(d, layer, SUB2, f_sub, 1620, env(t, 5.5, 9.4), (220, 220, 220))
    # Babak 3: CTA
    e3 = env(t, 9.8, DUR + 1)
    if e3 > 0:
        pulse = 1 + 0.03 * math.sin((t - 9.8) * 2 * math.pi / beat)
        bw, bh = int(820 * pulse), int(150 * pulse)
        bx, by = (W - bw) // 2, 1510 - (bh - 150) // 2
        d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=75, fill=GOLD + (int(255 * e3),))
        bbox = d.textbbox((0, 0), CTA, font=f_cta)
        d.text(((W - (bbox[2] - bbox[0])) // 2 - bbox[0], by + (bh - (bbox[3] - bbox[1])) // 2 - bbox[1]),
               CTA, font=f_cta, fill=(20, 20, 20, int(255 * e3)))
        text(d, layer, CONTACT, f_contact, 1710, env(t, 10.3, DUR + 1))
    frame = Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")
    # fade in/out hitam
    fa = ease(t / 0.5) * min(1, (DUR - t) / 0.5)
    arr = (np.asarray(frame).astype(np.float32) * fa).astype(np.uint8)
    ff.stdin.write(arr.tobytes())
ff.stdin.close(); ff.wait()
print("done", ff.returncode)
