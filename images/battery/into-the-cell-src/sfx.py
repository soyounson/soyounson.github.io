import numpy as np, wave
SR=48000; T=57.5; N=int(SR*T)
L=np.zeros(N); Rr=np.zeros(N)
rng=np.random.default_rng(1)
def tt(d): return np.arange(int(d*SR))/SR
def env(n,a=0.01,r=0.1):
    e=np.ones(n); na=max(1,int(a*SR)); nr=max(1,int(r*SR))
    e[:na]=np.linspace(0,1,na); e[-nr:]*=np.linspace(1,0,nr); return e
def add(t0,sig,gain=1.0,pan=0.0):
    i=int(t0*SR); j=min(N,i+len(sig))
    if j<=i: return
    s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt((1-pan)/2)*1.414; Rr[i:j]+=s*np.sqrt((1+pan)/2)*1.414
def lp(x,a):  # one-pole lowpass, a in (0,1)
    y=np.zeros_like(x); acc=0.0
    for k in range(len(x)): acc+=a*(x[k]-acc); y[k]=acc
    return y
def lpf(x,cut):
    a=1-np.exp(-2*np.pi*cut/SR); 
    from scipy.signal import lfilter
    return lfilter([a],[1,-(1-a)],x)
def noise(d): return rng.standard_normal(int(d*SR))
def sweep(f0,f1,d,shape='exp'):
    t=tt(d); 
    f=f0*(f1/f0)**(t/d) if shape=='exp' else f0+(f1-f0)*t/d
    return np.sin(2*np.pi*np.cumsum(f)/SR)
def tone(f,d,a=0.005,r=None,harm=(1,)):
    t=tt(d); s=sum(np.sin(2*np.pi*f*h*t)/(i+1) for i,h in enumerate(harm))
    return s*env(len(t),a,r if r else d*0.8)
def pop(t0,g=0.25,f=900):
    s=sweep(f*1.6,f,0.07)*np.exp(-tt(0.07)*40); add(t0,s,g)
def whoosh(t0,d=0.75,g=0.35,up=True):
    n=noise(d); t=tt(d)
    from scipy.signal import butter,lfilter
    out=np.zeros_like(n); seg=int(0.01*SR)
    for k in range(0,len(n),seg):
        p=k/len(n); fc=(300+3500*p) if up else (3800-3500*p)
        b,a=butter(2,[max(50,fc*0.6)/(SR/2),min(0.99,fc*1.4/(SR/2))],btype='band')
        out[k:k+seg]=lfilter(b,a,n[k:k+seg])
    e=np.sin(np.pi*np.clip(t/d,0,1))**1.5
    add(t0,out*e,g)
def chime(t0,f=1318.5,g=0.18,d=1.2):
    s=tone(f,d,0.002,d,harm=(1,2.0,3.0))*np.exp(-tt(d)*3); add(t0,s,g)
from scipy.signal import lfilter,butter
# ---- ambience beds ----
def bed(t0,t1,kind,g):
    d=t1-t0; t=tt(d); n=len(t)
    if kind=='night':  # soft city hum + crickets-ish
        s=lfilter(*butter(2,200/(SR/2)),noise(d))*0.6 + 0.15*np.sin(2*np.pi*55*t)
    elif kind=='elec':  # electronic hum
        s=0.25*np.sin(2*np.pi*110*t)+0.12*np.sin(2*np.pi*220.5*t)+0.1*lfilter(*butter(2,[1500/(SR/2),3000/(SR/2)],btype='band'),noise(d))
    elif kind=='water':
        s=lfilter(*butter(2,400/(SR/2)),noise(d))*0.7*(0.7+0.3*np.sin(2*np.pi*0.25*t))
    fade=np.minimum(1,np.minimum(t/0.6,(d-t)/0.6)); add(t0,s*fade,g)
bed(0,7.2,'night',0.25); bed(7,12.7,'elec',0.10); bed(12.5,19.2,'elec',0.16); bed(19,24.7,'elec',0.10); bed(24.5,30.2,'elec',0.10)
bed(30,47.1,'water',0.35); bed(50,57.5,'night',0.25)
# ---- street 1 ----
d=2.5; t=tt(d); f=180+420*(1-np.exp(-t*1.2)); whine=np.sin(2*np.pi*np.cumsum(f)/SR)*0.5+np.sin(2*np.pi*np.cumsum(f*2)/SR)*0.2
roll=lfilter(*butter(2,300/(SR/2)),noise(d))*0.8; e=np.minimum(1,t/0.4)*np.minimum(1,(d-t)/0.6+0.2)
add(0.2,(whine*0.12+roll*0.5)*e,0.6,pan=-0.4)
pop(2.9,0.3,1200); 
s=sweep(300,2400,2.0)*env(int(2.0*SR),0.05,0.3); s2=sweep(600,4800,2.0)*env(int(2.0*SR),0.05,0.3)
add(3.0,(s*0.6+s2*0.25)*(1+0.5*np.sin(2*np.pi*12*tt(2.0)[:len(s)])),0.12)
for k in range(10): chime(3.1+k*0.19,[1568,2093,1760,2349,2637][k%5],0.07,0.6)
pop(4.8,0.2,1500)
whoosh(5.0,1.3,0.25)
whoosh(6.25,0.75,0.4)
# ---- EV ----
s=sweep(200,800,1.2)*env(int(1.2*SR),0.05,0.4); add(7.2,s,0.07)  # x-ray scan
pop(8.3); pop(9.0,0.25,1100)
whoosh(11.75,0.75,0.4)
# ---- BMS ----
for k in range(int((19-12.5)/0.35)): add(12.6+k*0.35,tone(2400 if k%3 else 3200,0.05,0.002,0.04),0.05,pan=np.sin(k))
pop(13.1,0.2,700)
for x in [13.3,14.1,14.9,15.5,16.1]: pop(x)
whoosh(18.25,0.75,0.4)
# ---- Pack ----
s=lfilter(*butter(2,[60/(SR/2),120/(SR/2)],btype='band'),noise(5.5))*3; add(19,s*env(len(s),0.5,0.5),0.15)  # HV hum
for x in [19.8,20.4,21.0,21.5,22.0]: pop(x)
whoosh(23.75,0.75,0.4)
# ---- Module ----
for x in [25.3,25.9,26.5]: pop(x)
s=sweep(900,250,0.7)*env(int(0.7*SR),0.02,0.3); add(28.7,s,0.12)  # dive
whoosh(29.25,0.75,0.45)
# ---- Cell: bubbles ----
def bubble(t0,g=0.12):
    d=0.06+rng.random()*0.05; f0=500+rng.random()*900
    s=sweep(f0,f0*2.2,d)*np.exp(-tt(d)*25); add(t0,s,g,pan=rng.uniform(-0.7,0.7))
x=30.2
while x<47: bubble(x, 0.10 if x<40 else 0.07); x+=0.12+rng.random()*0.35
s=sweep(900,300,1.4)*env(int(1.4*SR),0.02,0.6); add(30.2,s,0.1)  # splash-in
for x in [31.5,32.3,33.1,33.9,34.8]: pop(x)
chime(35.6,1046.5,0.15,0.8); chime(35.75,1568,0.12,0.8)
whoosh(39.25,0.75,0.4,up=False)
# ---- Dendrites ----
crack=np.zeros(int(6.5*SR))
for k in range(900):
    p=int(rng.random()*len(crack)); ln=int(SR*0.004)
    if p+ln<len(crack): crack[p:p+ln]+=rng.standard_normal(ln)*np.exp(-np.arange(ln)/40)
crack=lfilter(*butter(2,3000/(SR/2),btype='high'),crack)
add(40.5,crack*np.linspace(0.3,1,len(crack)),0.25)
for x in [40.4,41.2,42.6]: pop(x)
x=41.7
while x<44.3: add(x,tone(1000,0.18,0.005,0.02,harm=(1,3)),0.12,pan=0.3); x+=0.45
# poke!
d=0.6; t=tt(d); boing=np.sin(2*np.pi*np.cumsum(220+180*np.sin(2*np.pi*14*t)*np.exp(-t*4))/SR)*np.exp(-t*4)
add(44.45,boing,0.4)
th=np.sin(2*np.pi*np.cumsum(np.linspace(140,40,int(0.25*SR)))/SR)*np.exp(-tt(0.25)*14); add(44.45,th,0.7)
sq=sweep(900,1800,0.35)*env(int(0.35*SR),0.01,0.15)*0.5+sweep(1350,2700,0.35)*env(int(0.35*SR),0.01,0.15)*0.2; add(44.5,sq,0.18)  # yelp
add(44.45,noise(0.15)*np.exp(-tt(0.15)*30),0.25)
pop(45.4,0.25,600)
# escape rocket
d=1.8; t=tt(d); r=lfilter(*butter(2,[200/(SR/2),2500/(SR/2)],btype='band'),noise(d))*np.minimum(1,t/0.2)*np.minimum(1,(d-t)/0.5)
add(44.95,r,0.4,pan=0.3); s=sweep(200,900,1.6)*env(int(1.6*SR),0.1,0.4); add(45.0,s,0.08)
# ---- Warp ----
d=3.0; t=tt(d); r=lfilter(*butter(2,[150/(SR/2),3000/(SR/2)],btype='band'),noise(d))*(0.6+0.4*np.sin(2*np.pi*3*t))*np.minimum(1,t/0.1)*np.minimum(1,(d-t)/0.4)
add(47,r,0.35); s=sweep(150,600,3.0)*env(int(3*SR),0.1,0.4); add(47,s,0.08)
for j in range(4): chime(47.55+j*0.7,[784,988,1175,1568][j],0.12,0.5)
# ---- Street 2 ----
whoosh(50.0,0.9,0.25)
s=sweep(2400,300,1.8)*env(int(1.8*SR),0.05,0.3)*(1+0.5*np.sin(2*np.pi*12*tt(1.8)[:int(1.8*SR)])); add(50.9,s,0.1)
for k in range(9): chime(51.0+k*0.2,[2637,2349,2093,1760,1568][k%5],0.06,0.6)
th=np.sin(2*np.pi*np.cumsum(np.linspace(120,50,int(0.3*SR)))/SR)*np.exp(-tt(0.3)*12); add(52.7,th,0.5); add(53.05,th*0.4,0.5)
pop(52.95,0.3,1400)
chime(54.1,1046.5,0.15,2.0); chime(54.2,1318.5,0.12,2.0); chime(54.3,1568,0.12,2.0)
# master
fade=np.ones(N); nf=int(0.6*SR); fade[-nf:]=np.linspace(1,0,nf)
M=np.stack([L,Rr],1)*fade[:,None]
M=M/np.max(np.abs(M))*0.89
M=np.tanh(M*1.1)/np.tanh(1.1)
with wave.open('sfx.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M*32000).astype('<i2').tobytes())
print('ok')
