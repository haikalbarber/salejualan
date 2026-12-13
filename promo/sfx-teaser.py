import numpy as np, wave
SR=44100; DUR=16.0; N=int(SR*DUR); out=np.zeros(N); rng=np.random.default_rng(1)
def add(t,sig,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); out[i:j]+=g*sig[:j-i]
def tt(d): return np.arange(int(SR*d))/SR
def kick():
    t=tt(.35); f=50+120*np.exp(-t*25); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*9)
def hat():
    t=tt(.06); n=rng.standard_normal(len(t)); n=np.diff(n,prepend=0)
    return n*np.exp(-t*70)*.35
def clap():
    t=tt(.2); n=rng.standard_normal(len(t)); env=np.exp(-t*25)
    for k in (0.01,0.02): env+=np.exp(-np.clip(t-k,0,None)*120)*(t>k)
    return n*env*.35
def key():
    t=tt(.035); n=rng.standard_normal(len(t))*np.exp(-t*180)
    return (n+.6*np.sin(2*np.pi*rng.uniform(1800,2600)*t)*np.exp(-t*150))*.5
def pop():
    t=tt(.18); f=900*np.exp(-t*18)+180; ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*22)*1.2
def whoosh(d=.6,rev=False):
    t=tt(d); n=rng.standard_normal(len(t))
    # simple band movement via moving average of varying length
    env=np.sin(np.pi*t/d)**2
    sig=np.convolve(n,np.ones(8)/8,'same')*env
    return (sig[::-1] if rev else sig)*.8
def ding(f0=1568):
    t=tt(1.2); s=sum(a*np.sin(2*np.pi*f0*m*t) for m,a in ((1,1),(2.0,.4),(3.01,.2),(4.2,.1)))
    return s*np.exp(-t*4)*.45
def blip(f):
    t=tt(.12); return np.sin(2*np.pi*f*t)*np.exp(-t*30)*.5
for L in range(4):
    b=L*4.0
    for k in range(8): add(b+k*.5,kick(),1.0)
    for k in range(16): add(b+k*.25+.125,hat(),1.0)
    for k in (1,3,5,7): add(b+k*.5,clap(),1.0)
    for i in range(19): add(b+i*1.4/19,key(),.9)
    add(b+1.5,whoosh(.7,True),.9)
    add(b+2.2,pop(),1.0); add(b+2.2,kick(),.8)
    add(b+2.22,ding(1568),1.0); add(b+2.32,ding(2093),.7)
    for t0,f in ((0,880),(1.3,1047),(2.6,1319)): add(b+t0,blip(f),1.0)
    add(b+2.6,ding(2637),.5)
out=np.tanh(out*1.6); out/=np.abs(out).max(); out*=.97
st=np.stack([out,out],1)
w=wave.open('sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
