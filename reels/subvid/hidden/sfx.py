# 효과음: 전부 직접 합성(저작권 걱정 없음) → h01_mg_silent.mp4 에 붙여 h01.mp4
import numpy as np,subprocess,wave
SR=48000;T=44.5;out=np.zeros(int(SR*(T+1)));rng=np.random.default_rng(3)
def add(t,x,v): i=int(t*SR); x=x[:len(out)-i]; out[i:i+len(x)]+=x*v
def tone(f0,f1,d,dec,h=.0):
    n=int(SR*d);u=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-u*30);p=2*np.pi*np.cumsum(f)/SR
    return (np.sin(p)+h*np.sin(2*p))*np.exp(-u*dec)*np.minimum(1,u/.003)*np.minimum(1,(d-u)/.02)
def noise(d,lo,hi,shape):
    n=int(SR*d);X=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/SR);X*=np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/(.5*np.log(hi/lo)))**2);x=np.fft.irfft(X,n);x/=np.abs(x).max();return x*shape(np.arange(n)/n)
pop=lambda t,f=520,v=.32:add(t,tone(f*.55,f,.16,28,.2),v)
thud=lambda t,v=.55,f=95:(add(t,tone(f*2.2,f,.28,17,.35),v),add(t,noise(.05,300,2500,lambda u:(1-u)**3),v*.22))
tick=lambda t,v=.12:add(t,noise(.022,1800,6000,lambda u:(1-u)**4),v*(.8+.4*rng.random()))
whoosh=lambda t,d=.4,v=.13:add(t,noise(d,300,2600,lambda u:np.sin(np.pi*u)**2),v)
chime=lambda t,v=.17:[add(t+i*.09,tone(f,f,.9,5.5,.12),v) for i,f in enumerate((784,1175))]
crack=lambda t:[add(t+k*.028,noise(.05,900,5000,lambda u:(1-u)**3),.26) for k in range(3)]
for k in range(13): tick(.35+1.35*k/13+.05)
for k in range(13): tick(2.25+.55*k/13,.08)
whoosh(2.85,.4);thud(3.75,.6);whoosh(3.8,.45,.1);thud(4.75,.5);chime(4.85,.12)
for i in range(3): thud(5.95+i*.2+.24,.42,150+i*22)
whoosh(6.75,.45,.14);[thud(6.75+d,v,130) for d,v in ((.28,.45),(.43,.4),(.62,.35))]
for i in range(3): pop(8.12+i*.15,440+i*110)
for i in range(3): pop(9.55+i*.28,440+i*110,.12)
whoosh(10.7,.4,.1)
for i,s in enumerate((11.0,18.4,25.8)):
    if i: whoosh(s-.25,.5,.09)
    pop(s+.47,330,.3);add(s+1.7,noise(.33,1200,5200,lambda u:np.sin(np.pi*u)),.05);crack(s+2.52);pop(s+3.07,600,.34);chime(s+3.12);tick(s+7.0,.2)
s=11.0
for k in range(4): thud(s+1.2+k*.26,.45,120-k*9)
whoosh(s+3.25,.6,.14);thud(s+3.85,.36,160);pop(s+4.2,420,.25);thud(s+4.65,.36,190)
s=18.4
for h in (1.42,2.02): thud(s+h,.45,210);whoosh(s+h-.4,.4,.08)
for k in range(5): tick(s+1.32+k*.13,.16)
whoosh(s+3.6,1.3,.07);add(s+4.35,tone(130,70,.6,7,.4),.22);pop(s+5.2,480,.32)
s=25.8
add(s+1.0,tone(70,105,1.4,1.6,.5),.2);thud(s+2.35,.4,80)
for k in range(9): tick(s+3.4+k*.12,.14)
add(s+3.75,noise(.5,250,900,lambda u:np.sin(np.pi*u)),.08);thud(s+4.12,.25,170)
s=33.2
for k in range(4): tick(s+.45+k*.38,.2)
whoosh(s+1.65,1.0,.09);chime(s+2.7,.13);pop(s+3.5,560,.26);pop(s+3.6,440,.26);[add(s+3.5+i*.1,tone(f,f,1.6,3,.1),.1) for i,f in enumerate((523,659,784))]
s=38.2;whoosh(s-.15,.6,.11);thud(s+.55,.25,220)
for i in range(3): pop(s+.82+i*.3,500+i*90,.3)
out=np.tanh(out*1.1);out=out[:int(SR*T)];out[-4800:]*=np.linspace(1,0,4800);out*=.7/np.abs(out).max()
with wave.open('out/h01.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype('<i2').tobytes())
subprocess.run('ffmpeg -y -loglevel error -i h01_mg_silent.mp4 -i out/h01.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -ac 2 -movflags +faststart -shortest h01.mp4',shell=True,check=True)
