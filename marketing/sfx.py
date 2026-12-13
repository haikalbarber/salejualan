# python3 sfx.py out.wav <durasi> <cut1> <cut2> ...  -> trek bunyi kuat, segerak dengan babak
import sys, numpy as np, wave
out_path=sys.argv[1]; DUR=float(sys.argv[2]); cuts=[float(x) for x in sys.argv[3:]]
SR=44100; N=int(SR*DUR); out=np.zeros(N); rng=np.random.default_rng(7)
def add(t,sig,g=1.0):
    i=int(t*SR)
    if i>=N: return
    j=min(N,i+len(sig)); out[i:j]+=g*sig[:j-i]
def tt(d): return np.arange(int(SR*d))/SR
def kick():
    t=tt(.35); f=50+120*np.exp(-t*25); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def hat():
    t=tt(.06); n=np.diff(rng.standard_normal(len(t)),prepend=0); return n*np.exp(-t*70)*.3
def clap():
    t=tt(.2); n=rng.standard_normal(len(t)); env=np.exp(-t*25)
    for k in (.01,.02): env+=np.exp(-np.clip(t-k,0,None)*120)*(t>k)
    return n*env*.32
def boom():
    t=tt(.9); f=38+70*np.exp(-t*6); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.5)*1.2
def whoosh(d=.5):
    t=tt(d); n=rng.standard_normal(len(t)); env=(t/d)**2
    return np.convolve(n,np.ones(10)/10,'same')*env*.9
def ding(f0):
    t=tt(1.4); s=sum(a*np.sin(2*np.pi*f0*m*t) for m,a in ((1,1),(2,.4),(3.01,.2),(4.2,.1))); return s*np.exp(-t*3.5)*.45
def riser(d):
    t=tt(d); f=200+1800*(t/d)**2; return np.sin(2*np.pi*np.cumsum(f)/SR)*(t/d)*.18
bpm=.5; nb=int(DUR/bpm)
for k in range(nb):
    t=k*bpm
    if DUR-t<.3: break
    add(t,kick()); add(t+.25,hat())
    if k%2: add(t,clap())
for c in cuts[1:]:
    add(c-.5,whoosh(.5)); add(c,boom(),.9); add(c,ding(1047),.5)
last=cuts[-1]
add(last-1.2,riser(1.2)); add(last+.3,ding(1568),1.0); add(last+.42,ding(2093),.7)
fade=int(SR*.6); out[-fade:]*=np.linspace(1,0,fade)
out=np.tanh(out*1.6); out/=np.abs(out).max(); out*=.97
st=np.stack([out,out],1); w=wave.open(out_path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
