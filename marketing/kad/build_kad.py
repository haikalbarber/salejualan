#!/usr/bin/env python3
"""Video Kad Setia Pablo -> ../html/kad-setia.html (dirakam dengan ../render.js)."""
import json, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(5)

# Bulatan di belakang kad (koordinat piksel dalam kad-belakang.jpg 1512x2016), ikut urutan cop
CIRCLES = [(320,1530,None),(644,1700,None),(436,1290,None),(764,1464,None),(564,1044,None),
           (886,1210,'20%'),(680,810,'30%'),(1014,960,None),(794,590,None),(1116,750,'FREE')]
STAMP_T = [None, 8.4, 8.9, 9.4, 9.9, 11.3, 12.6, 14.0, 14.5, 15.4]   # cop pertama sudah ada pada kad
DUR = 24.5

def caption(t0, t1, html, cls=''):
    return f'<div class="cap {cls}" style="animation-delay:{t0}s;animation-duration:{t1-t0}s">{html}</div>'

stamps = ''
for i, (x, y, rw) in enumerate(CIRCLES):
    t = STAMP_T[i]
    if t is None: continue
    rot = random.randint(-25, 25)
    stamps += (f'<div class="stamp" style="left:{x-105}px;top:{y-105}px;animation-delay:{t}s;--r:{rot}deg">'
               f'<div class="ink"><b>PABLO</b><i>✂</i></div></div>')
    if rw:
        big = rw == 'FREE'
        label = 'GUNTING<br>FREE!' if big else f'DISKAUN<br>{rw}'
        stamps += (f'<div class="ring" style="left:{x-125}px;top:{y-125}px;animation-delay:{t}s"></div>'
                   f'<div class="burst{" big" if big else ""}" style="left:{760 if big else x}px;top:{1250 if big else y}px;animation-delay:{t+.1}s">{label}</div>')

conf = ''
cols = ['#f1d98a', '#d4af37', '#ffffff', '#ff6d00', '#2346c9', '#1faa53']
for k in range(70):
    conf += (f'<i class="cf" style="left:{random.randint(0,1060)}px;background:{random.choice(cols)};'
             f'width:{random.randint(12,22)}px;height:{random.randint(18,34)}px;'
             f'animation-delay:{15.4+random.random()*0.6:.2f}s;animation-duration:{1.6+random.random()*1.2:.2f}s;'
             f'--x:{random.randint(-160,160)}px;--r:{random.randint(360,1080)}deg"></i>')

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0b0b0d;font-family:"Helvetica Neue",Arial,sans-serif;color:#f3efe6}
.stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0b0b0d}
.shot{position:absolute;inset:0;opacity:0;animation:shotIO linear both}
@keyframes shotIO{0%{opacity:0}4%{opacity:1}96%{opacity:1}100%{opacity:0}}
.cam{position:absolute;left:-180px;top:0;width:1512px;height:2016px;transform-origin:0 0;animation:linear both}
.cam>img{position:absolute;inset:0;width:1512px;height:2016px}
@keyframes camF{0%{transform:scale(.9524)}55%{transform:translate(-40px,-40px) scale(1.0)}100%{transform:translate(-330px,-150px) scale(1.25)}}
@keyframes camB{0%{transform:translate(-30px,-20px) scale(.99)}100%{transform:translate(-10px,-10px) scale(.96)}}
.dim{position:absolute;inset:0;background:rgba(0,0,0,.0);animation:dim .6s ease both}
@keyframes dim{to{background:rgba(0,0,0,.72)}}
.qr{position:absolute;width:330px;height:330px;margin:-165px;border:8px solid #f1d98a;border-radius:24px;opacity:0;
  box-shadow:0 0 40px 10px rgba(241,217,138,.8);animation:qr 3.4s ease-in-out both}
@keyframes qr{0%{opacity:0;transform:scale(1.6)}12%{opacity:1;transform:scale(1)}30%,50%,70%,90%{box-shadow:0 0 70px 20px rgba(241,217,138,1)}40%,60%,80%{box-shadow:0 0 20px 4px rgba(241,217,138,.5)}100%{opacity:1}}

.stamp{position:absolute;width:210px;height:210px;opacity:0;animation:stamp .35s cubic-bezier(.2,1.6,.4,1) both}
.stamp .ink{width:100%;height:100%;border-radius:50%;border:9px solid rgba(35,70,201,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;
  color:rgba(35,70,201,.92);transform:rotate(var(--r));box-shadow:inset 0 0 0 5px rgba(35,70,201,.35)}
.stamp b{font:900 50px/1 Georgia,serif;letter-spacing:2px}
.stamp i{font-style:normal;font-size:54px;line-height:1}
@keyframes stamp{0%{opacity:0;transform:scale(2.4)}60%{opacity:1;transform:scale(.92)}100%{opacity:.95;transform:scale(1)}}
.ring{position:absolute;width:250px;height:250px;border-radius:50%;border:10px solid #f1d98a;opacity:0;animation:ring 1.2s ease-out both}
@keyframes ring{0%{opacity:1;transform:scale(.8)}100%{opacity:0;transform:scale(2.2)}}
.burst{position:absolute;transform:translate(-50%,-50%);padding:20px 34px;border-radius:26px;text-align:center;
  font:900 64px/1.02 "Helvetica Neue",Arial,sans-serif;color:#0b0b0d;background:linear-gradient(135deg,#fff3c4,#f1d98a 40%,#d4af37);
  box-shadow:0 0 0 6px #0b0b0d,0 0 0 10px #f1d98a,0 20px 50px rgba(0,0,0,.6);opacity:0;animation:burst 1.5s cubic-bezier(.2,1.5,.4,1) both;z-index:5}
.burst.big{font-size:96px;padding:26px 44px;animation-duration:2.6s}
@keyframes burst{0%{opacity:0;transform:translate(-50%,-50%) scale(.2) rotate(-12deg)}20%{opacity:1;transform:translate(-50%,-160%) scale(1.08) rotate(-4deg)}
  30%,80%{opacity:1;transform:translate(-50%,-150%) scale(1) rotate(-4deg)}100%{opacity:0;transform:translate(-50%,-170%) scale(.9) rotate(-4deg)}}

.top{position:absolute;left:0;right:0;top:0;height:470px;background:linear-gradient(180deg,rgba(11,11,13,.96) 55%,rgba(11,11,13,0));z-index:10}
.logo{position:absolute;top:70px;left:0;right:0;text-align:center;z-index:12}
.logo img{height:96px}
.cap{position:absolute;left:60px;right:60px;top:200px;z-index:12;display:flex;gap:22px;align-items:flex-start;opacity:0;animation:capIO linear both}
.cap .who{flex:none;width:96px;height:96px;border-radius:50%;background:#d4af37;display:flex;align-items:center;justify-content:center;font-size:56px;
  box-shadow:0 0 0 4px #0b0b0d,0 0 0 7px #d4af37}
.cap .bub{position:relative;padding:22px 30px;border-radius:30px;background:#fff8e2;color:#0b0b0d;font-size:50px;font-weight:800;line-height:1.15;text-align:left}
.cap .bub::before{content:"";position:absolute;left:-18px;top:30px;border:14px solid transparent;border-right:22px solid #fff8e2;border-left:0}
.cap .bub b{color:#b8860b}
.cap .bub small{display:block;font-size:32px;font-weight:600;color:#55504a;margin-top:8px}
@keyframes capIO{0%{opacity:0;transform:translateY(30px) scale(.95)}8%{opacity:1;transform:none}92%{opacity:1;transform:none}100%{opacity:0;transform:translateY(-20px)}}
.cap.end{animation-name:capIn}
@keyframes capIn{0%{opacity:0;transform:translateY(30px)}8%,100%{opacity:1;transform:none}}

.warn{position:absolute;left:80px;right:80px;top:700px;z-index:12;text-align:center;opacity:0;animation:capIO linear both}
.warn .ic{font-size:150px}
.warn h2{font-size:84px;font-weight:900;color:#f1d98a;line-height:1.05;margin-top:10px}
.warn p{font-size:46px;line-height:1.35;margin-top:24px}
.warn p b{color:#ff8a65}

.cf{position:absolute;top:-60px;z-index:20;opacity:0;animation:fall linear both;border-radius:3px}
@keyframes fall{0%{opacity:1;transform:translate(0,0) rotate(0)}100%{opacity:1;transform:translate(var(--x),2050px) rotate(var(--r))}}

.endsc{position:absolute;inset:0;z-index:15;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px;
  background:radial-gradient(circle at 50% 50%,#2a2a2e 0%,#151518 45%,#0b0b0d 100%);opacity:0;animation:capIn linear both}
.endsc .rays{position:absolute;left:50%;top:50%;width:2600px;height:2600px;margin:-1300px;z-index:-1;
  background:repeating-conic-gradient(from 0deg,rgba(212,175,55,.09) 0deg 10deg,transparent 10deg 45deg);
  -webkit-mask:radial-gradient(circle,#000 8%,transparent 55%);mask:radial-gradient(circle,#000 8%,transparent 55%);animation:spin 8s linear infinite}
@keyframes spin{to{transform:rotate(90deg)}}
.endsc .mini{width:560px;border-radius:24px;overflow:hidden;border:4px solid #d4af37;box-shadow:0 0 60px rgba(241,217,138,.5);transform:rotate(-4deg)}
.endsc .mini img{display:block;width:100%;height:330px;object-fit:cover;object-position:50% 47%}
.endsc h2{margin-top:60px;font-size:86px;font-weight:900;line-height:1.02}
.endsc h2 span{color:#f1d98a}
.endsc p{margin-top:24px;font-size:42px;color:#d9d3c4}
.endsc .cta{margin-top:44px;padding:28px 60px;border-radius:999px;font-size:58px;font-weight:900;color:#0b0b0d;
  background:linear-gradient(135deg,#f1d98a,#d4af37 55%,#9c7c1f);box-shadow:0 0 60px rgba(241,217,138,.6);animation:beat .5s ease-in-out infinite}
.endsc .wa{margin-top:28px;padding:20px 44px;border-radius:999px;background:#1faa53;color:#fff;font-size:42px;font-weight:800}
@keyframes beat{0%,100%{transform:scale(1)}50%{transform:scale(1.04)}}
.frame{position:absolute;inset:30px;border:3px solid #d4af37;border-radius:12px;z-index:30;pointer-events:none;animation:fg 2s ease-in-out infinite}
@keyframes fg{0%,100%{box-shadow:0 0 6px rgba(212,175,55,.4)}50%{box-shadow:0 0 30px rgba(241,217,138,.9)}}
"""

def who(): return '<div class="who">💈</div>'
caps = ''.join([
    caption(0.3, 4.0, who()+'<div class="bub">Dah ada <b>KAD SETIA</b><br>Pablo? 👋</div>'),
    caption(4.1, 7.4, who()+'<div class="bub"><b>Scan QR</b> → terus<br>booking 📲<small>WhatsApp 010-382 2044</small></div>'),
    caption(7.7, 11.1, who()+'<div class="bub">Setiap kali gunting<br>= <b>1 COP</b> ✂️</div>'),
    caption(11.1, 14.0, who()+'<div class="bub">Kumpul cop, dapat<br><b>DISKAUN 20%</b> &amp; <b>30%</b> 💰</div>'),
    caption(14.0, 17.4, who()+'<div class="bub">Cukup <b>10 COP</b> =<br><b>GUNTING FREE!</b> 🎉</div>'),
])

html = f"""<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><title>Kad Setia Pablo</title><style>{CSS}</style></head><body>
<div class="stage">
  <div class="shot" style="animation-delay:0s;animation-duration:7.7s">
    <div class="cam" style="animation-name:camF;animation-delay:0s;animation-duration:7.7s"><img src="../kad/kad-depan.jpg">
      <div class="qr" style="left:1020px;top:660px;animation-delay:4.3s"></div></div>
  </div>
  <div class="shot" style="animation-delay:7.4s;animation-duration:13.4s">
    <div class="cam" style="animation-name:camB;animation-delay:7.4s;animation-duration:13.4s"><img src="../kad/kad-belakang.jpg">{stamps}</div>
    <div class="dim" style="animation-delay:17.5s"></div>
  </div>
  <div class="top"></div>
  <div class="logo"><img src="../assets/logo.png"></div>
  {caps}
  <div class="warn" style="animation-delay:17.6s;animation-duration:3.0s">
    <div class="ic">⚠️</div><h2>JAGA KAD<br>ELOK-ELOK!</h2>
    <p>Kad <b>hilang / tertinggal</b><br>kami tak dapat ganti.<br>Tunjuk kad pada barber<br>untuk dapat benefit.</p>
  </div>
  {conf}
  <div class="endsc" style="animation-delay:20.6s;animation-duration:3.9s">
    <div class="rays"></div>
    <div class="mini"><img src="../kad/kad-belakang.jpg"></div>
    <h2>Minta kad di kaunter.<br><span>Mula kumpul cop<br>HARI NI!</span></h2>
    <div class="cta">pablobarbershop.com</div>
    <div class="wa">💬 WhatsApp 010-382 2044</div>
  </div>
  <div class="frame"></div>
</div>
<script>window.VIDEO={json.dumps({"duration": DUR, "stamps": [t for t in STAMP_T if t], "cuts": [0, 7.5, 17.5, 20.6]})}</script>
</body></html>"""
open(os.path.join(HERE, '..', 'html', 'kad-setia.html'), 'w').write(html)
json.dump({"duration": DUR, "stamps": [t for t in STAMP_T if t], "rewards": [11.3, 12.6, 15.4], "cuts": [0, 7.5, 17.5, 20.6]},
          open(os.path.join(HERE, 'timeline.json'), 'w'))
print('ok')
