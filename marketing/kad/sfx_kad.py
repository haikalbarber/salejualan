# Bunyi video kad setia: rentak + bunyi cop + ganjaran
import sys, json, os, numpy as np, wave
H=os.path.dirname(os.path.abspath(__file__)); tl=json.load(open(os.path.join(H,'timeline.json')))
SR=44100; DUR=tl['duration']; N=int(SR*DUR); out=np.zeros(N); rng=np.random.default_rng(3)
def add(t,s,g=1.0):
    i=int(t*SR); j=min(N,i+len(s)); out[i:j]+=g*s[:j-i]
def tt(d): return np.arange(int(SR*d))/SR
def kick():
    t=tt(.35); f=50+120*np.exp(-t*25); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    t=tt(.06); return np.diff(rng.standard_normal(len(t)),prepend=0)*np.exp(-t*70)*.28
def stamp():  # "CHAK!": hentakan kayu + thump
    t=tt(.22); n=rng.standard_normal(len(t))*np.exp(-t*60)
    thump=np.sin(2*np.pi*(90+200*np.exp(-t*40))*t)*np.exp(-t*18)
    return (n*.9+thump*1.3)
def ding(f0):
    t=tt(1.4); s=sum(a*np.sin(2*np.pi*f0*m*t) for m,a in ((1,1),(2,.4),(3.01,.2),(4.2,.1))); return s*np.exp(-t*3.5)*.45
def coins():
    s=np.zeros(int(SR*1.0))
    for k in range(7):
        t=tt(.4); s[int(k*.07*SR):int(k*.07*SR)+len(t)]+=np.sin(2*np.pi*(2600+k*180)*t)*np.exp(-t*14)*.35
    return s
def whoosh(d=.5):
    t=tt(d); return np.convolve(rng.standard_normal(len(t)),np.ones(10)/10,'same')*(t/d)**2*.9
def boom():
    t=tt(.9); f=38+70*np.exp(-t*6); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.5)*1.2
def cheer(d=1.8):
    t=tt(d); n=np.convolve(rng.standard_normal(len(t)),np.ones(25)/25,'same'); env=np.minimum(1,t*6)*np.exp(-t*1.2)
    return n*env*2.2
k=0.0
while k<DUR-.4:
    add(k,kick()); add(k+.25,hat()); k+=.5
for c in tl['cuts'][1:]: add(c-.5,whoosh()); add(c,boom(),.8)
for t in tl['stamps']: add(t,stamp(),1.1)
for t in tl['rewards'][:2]: add(t+.1,coins()); add(t+.1,ding(1568),.8)
f=tl['rewards'][2]; add(f+.05,ding(1568)); add(f+.17,ding(2093),.8); add(f+.29,ding(2637),.7); add(f,cheer())
add(.3,ding(1319),.6)
fade=int(SR*.6); out[-fade:]*=np.linspace(1,0,fade)
out=np.tanh(out*1.6); out/=np.abs(out).max(); out*=.97
st=np.stack([out,out],1); w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
