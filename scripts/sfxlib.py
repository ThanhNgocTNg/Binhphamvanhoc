import numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR=44100; import sys; T=float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].replace('.','').isdigit() else 300.0; N=int(SR*T); rng=np.random.default_rng(7)
mix=np.zeros((2,N))
def add(sig,t,g=1.0,pan=0.0):
    i=int(t*SR); s=sig[:max(0,N-i)]
    mix[0,i:i+len(s)]+=s*g*(1-pan)/1.0; mix[1,i:i+len(s)]+=s*g*(1+pan)/1.0
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def env(n,a,r):
    e=np.ones(n); A=int(a*SR); R=int(r*SR)
    if A: e[:A]=np.linspace(0,1,A)
    if R: e[-R:]*=np.linspace(1,0,R)
    return e
def tt(d): return np.arange(int(d*SR))/SR
def pluck(f,d=2.5,b=0.996):
    p=int(SR/f); buf=rng.uniform(-1,1,p); out=np.zeros(int(d*SR))
    for i in range(len(out)):
        out[i]=buf[i%p]; buf[i%p]=b*0.5*(buf[i%p]+buf[(i+1)%p])
    return lp(out,3000)
def bell(f,d=6):
    t=tt(d); parts=[(1,1,2.5),(2.76,0.5,1.6),(5.4,0.25,0.9),(0.5,0.4,4),(8.9,0.1,0.5)]
    return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/dc) for r,a,dc in parts)*0.3
def wind(d,g=1):
    n=rng.normal(0,1,int(d*SR)); t=tt(d)
    w=bp(n,200,900)*(0.5+0.5*np.sin(2*np.pi*0.15*t+rng.uniform(0,6)))**2
    return w*g/np.abs(w).max()*env(len(w),1.5,1.5)
def rain(d):
    n=lp(rng.normal(0,1,int(d*SR)),5000); n=n-lp(n,600)
    drops=np.zeros(int(d*SR)); idx=rng.integers(0,len(drops),int(d*60)); drops[idx]=rng.uniform(0.3,1,len(idx))
    drops=bp(drops,1500,6000)*4
    x=n+drops; return x/np.abs(x).max()*env(len(x),2,1.5)
def crickets(d):
    t=tt(d); c=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*30*t)>0.3)*(np.sin(2*np.pi*1.1*t)>0)
    c2=np.sin(2*np.pi*3900*t)*(np.sin(2*np.pi*26*t)>0.4)*(np.sin(2*np.pi*0.8*t+1)>0.2)
    x=c+0.7*c2; return x*0.5*env(len(x),1,1.5)
def coin(f):
    t=tt(1.2); return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,k in [(1,6),(2.4,9),(3.9,12),(5.6,16)])*0.25
def thump():
    t=tt(0.4); return np.sin(2*np.pi*(55+40*np.exp(-t*20))*t)*np.exp(-t*9)
def pad(f,d):
    t=tt(d); x=sum(np.sin(2*np.pi*f*m*t+rng.uniform(0,6))*a for m,a in [(1,1),(1.003,0.8),(2,0.3),(1.5,0.25)])
    return lp(x,1200)*env(len(x),3,3)
