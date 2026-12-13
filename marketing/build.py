#!/usr/bin/env python3
"""Jana 14 video marketing Pablo Barbershop (1080x1920, Reels/TikTok/Story).

python3 build.py            -> tulis html/dayNN.html untuk setiap hari
Rakaman: node render.js <dayNN>  ;  bunyi: python3 sfx.py <dayNN> <saat> <titik-transisi...>
"""
import json, os, html as H

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'html')
os.makedirs(OUT, exist_ok=True)

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0b0b0d}
body{font-family:"Helvetica Neue",Arial,sans-serif;color:#f3efe6}
.stage{position:relative;width:1080px;height:1920px;overflow:hidden;
  background:radial-gradient(circle at 50% 45%,#2a2a2e 0%,#151518 45%,#0b0b0d 100%)}
.rays{position:absolute;left:50%;top:50%;width:2600px;height:2600px;margin:-1300px 0 0 -1300px;
  background:repeating-conic-gradient(from 0deg,rgba(212,175,55,.08) 0deg 10deg,transparent 10deg 45deg);
  -webkit-mask:radial-gradient(circle,#000 8%,transparent 55%);mask:radial-gradient(circle,#000 8%,transparent 55%);
  animation:spin 8s linear infinite}
@keyframes spin{to{transform:rotate(90deg)}}
.frame{position:absolute;inset:30px;border:3px solid #d4af37;border-radius:12px;z-index:50;pointer-events:none;
  animation:frameGlow 2s ease-in-out infinite}
.frame::after{content:"";position:absolute;inset:10px;border:1px solid rgba(212,175,55,.4);border-radius:8px}
@keyframes frameGlow{0%,100%{box-shadow:0 0 6px rgba(212,175,55,.4),inset 0 0 6px rgba(212,175,55,.3)}
  50%{box-shadow:0 0 30px rgba(241,217,138,.9),inset 0 0 24px rgba(241,217,138,.45)}}
.brand{position:absolute;top:80px;left:0;right:0;text-align:center;z-index:40}
.brand img{height:120px}
.day{position:absolute;bottom:72px;left:0;right:0;text-align:center;z-index:40;font-size:28px;letter-spacing:6px;color:#a39d8e}

.scene{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;
  padding:240px 90px 200px;text-align:center;opacity:0;animation-name:sceneIO;animation-timing-function:linear;animation-fill-mode:both}
@keyframes sceneIO{0%{opacity:0;transform:scale(1.04)}6%{opacity:1;transform:scale(1)}94%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(.98)}}
.scene.last{animation-name:sceneIn}
@keyframes sceneIn{0%{opacity:0;transform:scale(1.04)}6%,100%{opacity:1;transform:scale(1)}}

.in{opacity:0;animation:up .55s cubic-bezier(.2,1.2,.4,1) both}
@keyframes up{from{opacity:0;transform:translateY(60px)}to{opacity:1;transform:none}}
.pop{opacity:0;animation:pop .6s cubic-bezier(.2,1.5,.4,1) both}
@keyframes pop{from{opacity:0;transform:scale(.3)}to{opacity:1;transform:scale(1)}}

.kicker{font-size:40px;font-weight:800;letter-spacing:10px;color:#d4af37}
.h1{font-size:124px;font-weight:900;line-height:.98;letter-spacing:1px}
.h2{font-size:92px;font-weight:900;line-height:1.02}
.gold{color:#f1d98a;text-shadow:0 0 30px rgba(212,175,55,.5)}
.p{font-size:46px;line-height:1.35;color:#d9d3c4}
.p b{color:#f1d98a}
.small{font-size:34px;color:#a39d8e;line-height:1.4}
.gap{height:40px}

.photo{position:absolute;inset:0;z-index:-1;overflow:hidden}
.photo img{width:100%;height:100%;object-fit:cover;animation:kb 6s ease-out both;filter:brightness(.55) saturate(1.1)}
@keyframes kb{from{transform:scale(1.18)}to{transform:scale(1)}}
.photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,11,13,.85) 0%,rgba(11,11,13,.15) 35%,rgba(11,11,13,.2) 60%,rgba(11,11,13,.95) 100%)}
.cap{margin-top:auto}

.badge{width:560px;height:560px;border-radius:50%;margin:30px auto;
  background:radial-gradient(circle at 35% 30%,#f1d98a,#d4af37 55%,#9c7c1f);color:#0b0b0d;
  display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;overflow:hidden;
  box-shadow:0 0 0 12px #0b0b0d,0 0 0 17px #d4af37,0 0 90px rgba(241,217,138,.6)}
.badge .rm{font-size:86px;font-weight:900;line-height:1}
.badge .num{font-size:270px;font-weight:900;line-height:.85;letter-spacing:-10px}
.badge .lbl{font-size:52px;font-weight:900;letter-spacing:8px;margin-top:8px}
.badge .was{font-size:44px;font-weight:800;text-decoration:line-through;opacity:.6}
.badge::after{content:"";position:absolute;top:-20%;left:-60%;width:35%;height:140%;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.8),transparent);transform:skewX(-20deg);animation:shine 2.2s ease-in-out infinite}
@keyframes shine{0%,40%{left:-60%}80%,100%{left:130%}}
.beat{animation:beat .5s ease-in-out infinite}
@keyframes beat{0%,100%{transform:scale(1)}50%{transform:scale(1.04)}}

.rows{width:100%;display:flex;flex-direction:column;gap:22px;margin-top:40px}
.row{display:flex;justify-content:space-between;align-items:center;padding:26px 40px;border:2px solid rgba(212,175,55,.5);
  border-radius:22px;background:rgba(212,175,55,.08);font-size:46px;font-weight:700;opacity:0;animation:slide .5s cubic-bezier(.2,1.2,.4,1) both}
.row span:last-child{color:#f1d98a;font-weight:900}
.row small{display:block;font-size:28px;color:#a39d8e;font-weight:500;text-align:left}
@keyframes slide{from{opacity:0;transform:translateX(-140px)}to{opacity:1;transform:none}}

.grid{display:grid;grid-template-columns:1fr 1fr;gap:26px;width:100%;margin-top:40px}
.tile{position:relative;border-radius:24px;overflow:hidden;border:3px solid #d4af37;aspect-ratio:3/4;opacity:0;animation:pop .6s cubic-bezier(.2,1.4,.4,1) both}
.tile img{width:100%;height:100%;object-fit:cover}
.tile b{position:absolute;left:0;right:0;bottom:0;padding:40px 10px 18px;font-size:38px;background:linear-gradient(transparent,rgba(0,0,0,.9))}

.steps{display:flex;flex-direction:column;gap:28px;width:100%;margin-top:40px}
.step{display:flex;align-items:center;gap:30px;padding:28px 36px;border:2px solid rgba(212,175,55,.55);border-radius:24px;background:rgba(212,175,55,.08);
  text-align:left;font-size:44px;line-height:1.25;opacity:0;animation:slide .5s cubic-bezier(.2,1.2,.4,1) both}
.step .n{flex:none;width:86px;height:86px;border-radius:50%;background:#d4af37;color:#0b0b0d;font-size:50px;font-weight:900;display:flex;align-items:center;justify-content:center}
.step b{color:#f1d98a}

.cta{margin-top:40px;padding:30px 60px;border-radius:999px;font-size:62px;font-weight:900;color:#0b0b0d;position:relative;overflow:hidden;
  background:linear-gradient(135deg,#f1d98a,#d4af37 55%,#9c7c1f);box-shadow:0 0 60px rgba(241,217,138,.6)}
.cta::after{content:"";position:absolute;top:-30%;left:-40%;width:25%;height:160%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.85),transparent);transform:skewX(-20deg);animation:shine 2.2s ease-in-out infinite}
.fire{display:inline-flex;align-items:center;gap:14px;margin-top:36px;padding:26px 60px;border-radius:999px;font-size:56px;font-weight:900;color:#fff;
  text-shadow:0 2px 4px rgba(0,0,0,.5);background:linear-gradient(0deg,#7a0d00,#d32f00 30%,#ff6d00 60%,#ffc400);background-size:100% 200%;
  border:3px solid #ffd54f;animation:fireRise 1s ease-in-out infinite alternate,beat .5s ease-in-out infinite;box-shadow:0 0 40px 8px rgba(255,120,0,.6)}
@keyframes fireRise{from{background-position:0 0}to{background-position:0 100%}}
.wa{display:inline-flex;align-items:center;gap:16px;margin-top:30px;padding:22px 46px;border-radius:999px;background:#1faa53;color:#fff;font-size:44px;font-weight:800}
.count{display:flex;gap:24px;margin-top:40px}
.count div{width:190px;padding:24px 0;border-radius:22px;background:#151518;border:3px solid #d4af37}
.count b{display:block;font-size:110px;font-weight:900;color:#f1d98a;line-height:1}
.count span{font-size:28px;letter-spacing:4px;color:#a39d8e}
.tag{display:inline-block;padding:14px 34px;border-radius:999px;border:2px solid #d4af37;background:rgba(212,175,55,.14);font-size:36px;font-weight:800;letter-spacing:3px}
"""

def e(s):  # escape but allow <b>,<br>,<span class=gold>
    return s

def scene(i, start, dur, body, last=False, photo=None):
    ph = f'<div class="photo"><img src="../assets/{photo}.jpg" style="animation-delay:{start}s"></div>' if photo else ''
    return (f'<section class="scene{" last" if last else ""}" style="animation-delay:{start}s;animation-duration:{dur}s">'
            f'{ph}{body.replace("@", str(start))}</section>')

def d(start, k):  # delay helper string for elements
    return f'animation-delay:{start + k:.2f}s'

# ---- Blok kandungan -------------------------------------------------------
def T(cls, text, k, anim='in'):
    return lambda s: f'<div class="{cls} {anim}" style="{d(s,k)}">{text}</div>'

def GAP():
    return lambda s: '<div class="gap"></div>'

def BADGE(num, top='RM', lbl='SAHAJA', was=None, k=.3):
    def f(s):
        w = f'<div class="was">{was}</div>' if was else ''
        return (f'<div class="pop" style="{d(s,k)}"><div class="badge beat">{w}<div class="rm">{top}</div>'
                f'<div class="num">{num}</div><div class="lbl">{lbl}</div></div></div>')
    return f

def ROWS(rows, k=.3, step=.18):
    def f(s):
        out = ''
        for i, (a, sub, b) in enumerate(rows):
            sm = f'<small>{sub}</small>' if sub else ''
            out += f'<div class="row" style="{d(s,k+i*step)}"><span>{a}{sm}</span><span>{b}</span></div>'
        return f'<div class="rows">{out}</div>'
    return f

def GRID(items, k=.3, step=.2):
    def f(s):
        out = ''.join(f'<div class="tile" style="{d(s,k+i*step)}"><img src="../assets/{img}.jpg"><b>{name}</b></div>'
                      for i, (img, name) in enumerate(items))
        return f'<div class="grid">{out}</div>'
    return f

def STEPS(items, k=.3, step=.35):
    def f(s):
        out = ''.join(f'<div class="step" style="{d(s,k+i*step)}"><div class="n">{i+1}</div><div>{t}</div></div>'
                      for i, t in enumerate(items))
        return f'<div class="steps">{out}</div>'
    return f

def CTA(text='pablobarbershop.com', k=.4):
    return lambda s: f'<div class="pop" style="{d(s,k)}"><div class="cta beat">{text}</div></div>'

def FIRE(k=.6):
    return lambda s: f'<div class="pop" style="{d(s,k)}"><div class="fire">🔥 Promotion</div></div>'

def WA(k=.8):
    return lambda s: f'<div class="pop" style="{d(s,k)}"><div class="wa">💬 WhatsApp 010-382 2044</div></div>'

def COUNT(days, k=.3):
    def f(s):
        return (f'<div class="pop" style="{d(s,k)}"><div class="count">'
                f'<div><b>{days}</b><span>HARI</span></div></div></div>')
    return f

def TAG(text, k=.1):
    return lambda s: f'<div class="pop" style="{d(s,k)}"><span class="tag">{text}</span></div>'

def END(extra=None):
    """Babak penutup standard: website + butang Promotion."""
    blocks = [T('kicker', 'TENGOK SEKARANG', .1), CTA(k=.3), FIRE(.6),
              T('small', 'Buka 12 tengah hari – 10 malam · setiap hari<br>KB17, Jalan Cecawi 6/19A, Kota Damansara', .9)]
    return (3.0, blocks, None)

# ---- 14 hari ------------------------------------------------------------
DAYS = {}
_D = {
 1: ('Kenali Pablo', [
     (2.6, [T('kicker', 'KOTA DAMANSARA', .1), T('h1', 'SEJAK<br><span class="gold">2017</span>', .3)], 'kedai-luar'),
     (2.6, [T('h2', 'Potongan kemas.<br><span class="gold">Servis VIP.</span><br>Harga mesra.', .2)], 'kedai-dalam'),
     (2.4, [T('kicker', 'GAYA IKUT TREND', .1), T('p', 'Fade · Taper · Mullet · Quiff<br>dan banyak lagi', .3)], 'kedai-cermin'),
     END()]),
 2: ('Promosi Rahsia', [
     (2.6, [T('kicker', 'PSST… 👀', .1), T('h1', 'ADA PROMOSI<br><span class="gold">RAHSIA!</span>', .3)], None),
     (2.6, [T('p', 'Tak ada di papan harga kedai.<br><b>Hanya di website kami.</b>', .2), FIRE(.7)], None),
     (2.8, [T('kicker', 'CARA DAPAT', .1), STEPS(['Buka <b>pablobarbershop.com</b>', 'Tekan <b>🔥 Promotion</b>', '<b>Screenshot</b> & tunjuk di kedai'], .3)], None),
     END()]),
 3: ('Senarai Harga', [
     (2.2, [T('kicker', 'HARGA MESRA', .1), T('h1', 'BERAPA<br><span class="gold">HARGA?</span>', .3)], None),
     (3.6, [T('kicker', 'GUNTING', .05), ROWS([('Dewasa', '20 tahun ke atas', 'RM25'), ('Kanak-kanak', 'bawah 20 tahun', 'RM20'),
                                              ('Warga emas', '50 tahun ke atas', 'RM20'), ('Trim', '', 'RM15')], .2)], None),
     (3.4, [T('kicker', 'COMBO & LAIN-LAIN', .05), ROWS([('Cut + Shave', '', 'RM30'), ('Cut + Wash', '', 'RM30'),
                                              ('Shave / Cukur', '', 'RM10'), ('Warna', 'base', 'RM60+')], .2)], None),
     END()]),
 4: ('Gaya Trending #1', [
     (2.2, [T('kicker', 'GAYA TRENDING', .1), T('h1', 'MANA SATU<br><span class="gold">GAYA ANDA?</span>', .3)], None),
     (3.4, [GRID([('mid-fade', 'Mid Fade'), ('short-mullet', 'Short Mullet'), ('quiff', 'Quiff'), ('wolf-cut', 'Wolf Cut')])], None),
     (2.4, [T('p', 'Tengok semua <b>13 gaya</b>,<br>cara minta pada barber &amp;<br>bila perlu kemas semula', .2)], None),
     END()]),
 5: ('Promo OKU RM10', [
     (2.4, [T('kicker', 'PROMOSI ISTIMEWA', .1), T('h1', 'HARGA KHAS<br><span class="gold">WARGA OKU</span>', .3)], None),
     (2.8, [BADGE('10', was='RM25', k=.2)], None),
     (2.8, [T('kicker', 'SYARAT', .1), T('p', 'Tunjuk / <b>screenshot</b> promosi<br>dari <b>website</b> atau <b>Fresha</b>', .3), GAP(),
            TAG('⏳ SAH HINGGA 31 DIS 2026', .7)], None),
     END()]),
 6: ('Tour Kedai', [
     (2.2, [T('kicker', 'JOM MASUK', .1), T('h2', 'Tengok dalam<br><span class="gold">kedai kami</span>', .3)], 'kedai-pintu'),
     (2.4, [T('h2', 'Ruang<br><span class="gold">menunggu</span>', .2), T('small', 'Selesa, sejuk, tak kalut', .5)], 'kedai-ruang-menunggu'),
     (2.4, [T('h2', 'Stesen<br><span class="gold">cermin</span>', .2)], 'kedai-cermin'),
     (2.4, [T('h2', 'Produk<br><span class="gold">rambut</span>', .2), T('small', 'Wax, clay, pomade &amp; lagi', .5)], 'kedai-produk'),
     END()]),
 7: ('Walk-in Hujung Minggu', [
     (2.6, [T('kicker', 'HUJUNG MINGGU', .1), T('h1', 'TAK SEMPAT<br><span class="gold">BOOK?</span>', .3)], None),
     (2.8, [T('h2', 'Walk-in<br><span class="gold">dialu-alukan!</span>', .2), T('p', 'Buka <b>setiap hari</b><br>12 tengah hari – 10 malam', .6)], 'kedai-dalam'),
     (2.6, [T('p', 'Nak pastikan slot?', .1), WA(.3)], None),
     END()]),
 8: ('Back to School', [
     (2.4, [T('kicker', 'SEKOLAH DAH NAK BUKA', .1), T('h1', 'RAMBUT<br><span class="gold">KEMAS</span><br>KE SEKOLAH', .3)], None),
     (2.8, [T('kicker', 'KANAK-KANAK', .1), BADGE('15', was='RM20', k=.3)], None),
     (2.6, [T('p', 'Bawah 20 tahun<br><b>20 Dis – 10 Jan</b>', .2), GAP(), TAG('Bawa kawan sekelas sekali!', .6)], None),
     END()]),
 9: ('Cara Booking', [
     (2.2, [T('kicker', 'TAK NAK TUNGGU?', .1), T('h1', 'BOOK DALAM<br><span class="gold">30 SAAT</span>', .3)], None),
     (3.4, [STEPS(['Buka <b>pablobarbershop.com</b>', 'Tekan <b>Book online</b>', 'Pilih servis, barber &amp; masa', 'Datang terus, <b>terus duduk</b> 💺'], .2, .4)], None),
     END()]),
 10: ('Bawa Kawan', [
     (2.4, [T('kicker', 'PROMOSI GENG', .1), T('h1', 'BAWA<br><span class="gold">KAWAN</span>', .3)], None),
     (2.8, [T('h2', 'Datang berdua,<br><span class="gold">dua-dua jimat RM5</span>', .2)], 'kedai-dalam'),
     (2.4, [T('small', 'Gunting dewasa · datang &amp; bayar bersama<br>Sah hingga 31 Dis 2026', .2)], None),
     END()]),
 11: ('Kisah Kami', [
     (2.6, [T('kicker', 'KISAH KAMI', .1), T('h2', 'Bermula 2017<br>dari idea<br><span class="gold">sekumpulan kawan</span>', .3)], 'kedai-luar'),
     (2.8, [T('p', 'Hari ini, pilihan komuniti<br>Kota Damansara kerana<br><b>servis VIP &amp; harga mesra</b>', .2)], 'kedai-dalam'),
     (2.4, [T('h2', 'Terima kasih,<br><span class="gold">pelanggan tetap</span> ❤️', .2)], None),
     END()]),
 12: ('Look Tahun Baru', [
     (2.4, [T('kicker', 'TAHUN BARU 2027', .1), T('h1', 'LOOK<br><span class="gold">BARU</span>', .3)], None),
     (2.8, [T('kicker', 'WARNA BASE', .1), BADGE('50', was='RM60', lbl='SAHAJA', k=.3)], None),
     (2.6, [T('p', 'Sah <b>24 – 31 Dis</b><br>Konsultasi warna percuma', .2), GAP(), TAG('🎄 Buka setiap hari 12–10 mlm', .6)], None),
     END()]),
 13: ('Gaya Trending #2', [
     (2.2, [T('kicker', 'GAYA TRENDING', .1), T('h1', 'FADE ATAU<br><span class="gold">TAPER?</span>', .3)], None),
     (3.4, [GRID([('low-fade', 'Low Fade'), ('burst-fade', 'Burst Fade'), ('low-taper-fringe', 'Low Taper Fringe'), ('two-block-curtain', 'Two Block Curtain')])], None),
     (2.2, [T('p', 'Tak pasti? <b>Tanya barber kami</b><br>sebelum mula', .2)], None),
     END()]),
 14: ('Last Call', [
     (2.4, [T('kicker', 'LAST CALL', .1), T('h1', 'PROMOSI<br><span class="gold">HAMPIR<br>TAMAT!</span>', .3)], None),
     (2.6, [COUNT(4, .2), T('p', 'lagi sebelum <b>31 Disember</b>', .5)], None),
     (2.6, [T('p', 'Jangan menyesal<br><b>tak tengok dulu</b> 👀', .2), FIRE(.6)], None),
     END()]),
}
DAYS = dict(sorted(_D.items()))

def build(n):
    title, scenes = DAYS[n]
    t = 0.0; parts = []; cuts = []
    for i, (dur, blocks, photo) in enumerate(scenes):
        last = i == len(scenes) - 1
        body = ''.join(b(t) for b in blocks)
        parts.append(scene(i, t, dur, body, last, photo))
        cuts.append(round(t, 2)); t += dur
    total = round(t, 2)
    doc = (f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Hari {n}: {H.escape(title)}</title>'
           f'<style>{CSS}</style></head><body><div class="stage"><div class="rays"></div><div class="frame"></div>'
           f'<div class="brand"><img src="../assets/logo.png" alt="Pablo Barbershop"></div>'
           + ''.join(parts) +
           f'<div class="day">PABLOBARBERSHOP.COM</div></div>'
           f'<script>window.VIDEO={json.dumps({"day": n, "title": title, "duration": total, "cuts": cuts})}</script></body></html>')
    with open(os.path.join(OUT, f'day{n:02d}.html'), 'w') as fh:
        fh.write(doc)
    return total, cuts

if __name__ == '__main__':
    meta = {}
    for n in DAYS:
        total, cuts = build(n)
        meta[n] = {'title': DAYS[n][0], 'duration': total, 'cuts': cuts}
    json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w'), indent=1)
    for n, m in meta.items():
        print(n, m['title'], m['duration'])
