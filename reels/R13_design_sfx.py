# R13 · 효과음은 전부 직접 만든 소리(저작권 없음). 목소리보다 작게
import numpy as np, wave, subprocess, os
R=48000; os.environ.setdefault('X','')
import design as D
N=int(D.TOTAL*R)+R; m=np.zeros(N,np.float32); rng=np.random.default_rng(3)
def add(t,x,g):
    i=max(0,int(t*R)); x=x[:N-i]; m[i:i+len(x)]+=x*g/np.abs(x).max()
def bp(x,f0,f1):   # 주파수 대역만 남기기
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); return np.fft.irfft(X*np.exp(-((np.log(f+1)-np.log((f0*f1)**.5))/(np.log(f1/f0)/2))**4),len(x))
def tm(d): return np.arange(int(d*R))/R
def tick(f=2300): t=tm(.035); return np.sin(2*np.pi*f*t)*np.exp(-t*180)
def pop(f=520): t=tm(.11); return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*38)
def ding(): t=tm(.5); return (np.sin(2*np.pi*1046*t)+.5*np.sin(2*np.pi*1568*t))*np.exp(-t*9)
def thump(): t=tm(.5); return np.sin(2*np.pi*(46*t+14*(1-np.exp(-t*26))/6))*np.exp(-t*9)+.12*bp(rng.normal(size=len(t)),300,2500)*np.exp(-t*45)
def whoosh(d=.42,lo=300,hi=5000): t=tm(d); a=bp(rng.normal(size=len(t)),lo,lo*3); b=bp(rng.normal(size=len(t)),1200,hi); e=np.sin(np.pi*t/d)**2; return e*(a*(1-t/d)+b*(t/d)*1.1)
def swell(): t=tm(1.1); return bp(rng.normal(size=len(t)),250,2200)*np.sin(np.pi*t/1.1)**2
def zip_(): t=tm(.22); return np.sign(np.sin(2*np.pi*(240+900*np.floor(t*36)%7*60)*t))*np.exp(-t*9)*.5+bp(rng.normal(size=len(t)),2000,7000)*np.exp(-t*14)
def knock(): t=tm(.16); return np.sin(2*np.pi*190*t)*np.exp(-t*42)+.5*np.sin(2*np.pi*410*t)*np.exp(-t*70)+.25*bp(rng.normal(size=len(t)),500,2600)*np.exp(-t*90)
def scratch(): t=tm(.2); return bp(rng.normal(size=len(t)),1500,6000)*np.sin(np.pi*t/.2)
for i in range(3): add(D.m0*.12+.24*i,tick(1700+150*i),.04)          # 입력 중
for h in D.HITS: add(h,thump(),.24)
for l in D.LINES: add(l[3],scratch(),.06)
for k_ in D.KNOCK: add(k_,knock(),.22)
for s,k in D.TR.items():
    if k=='whip': add(s-.24,whoosh(),.10)
    if k=='leak': add(s-.45,swell(),.07)
    if k=='glitch': add(s-.03,zip_(),.055); add(s,thump(),.24)
for j,g in enumerate(D.G):
    s=g[3]; swap=any(abs(h[4]-s)<.06 and h[1:3]==g[1:3] for h in D.G)
    if any(abs(s-k_)<.01 for k_ in D.KNOCK) or any(abs(s-l[3])<.01 for l in D.LINES): continue
    if s>D.f1: 
        if s<D.f1+.15: add(s,ding(),.05)
    elif swap or s in (D.at('할 문장이'),D.at('"내가 좀 심했어"'),D.at('이제 그만')): add(s,ding(),.055)
    else: add(s,pop(430 if s<D.CH[4][1] else 620),.085)
v=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','voice.f32','-af','atempo=1.1,apad=pad_dur=1.5,loudnorm=I=-14.5:TP=-2:LRA=11,aresample=48000','-ac','2','-f','f32le','-'],capture_output=True,check=True).stdout
v=np.frombuffer(v,np.float32).reshape(-1,2); n=int(D.TOTAL*R); o=np.zeros((n,2),np.float32); o[:min(n,len(v))]=v[:n]; m*=.75; o+=m[:n,None]; np.clip(m,-1,1,out=m)
o.tofile('mix.f32'); (m[:n]).tofile('sfx.f32'); print('voice s',len(v)/R,'peak',np.abs(o).max())
