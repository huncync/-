# 목소리(out/voice.wav) + 효과음 + 배경음악 → 전부 직접 합성 · h01_mg_silent.mp4 에 붙여 h01.mp4
import numpy as np,subprocess,json,re
SR=44100;J=json.load(open('out/cues.json'));T,Q=J['T'],J['Q'];q=lambda k:Q[k][0];e=lambda k:Q[k][1];N=int(SR*T)
rng=np.random.default_rng(3);fx=np.zeros(N+SR*2);mu=np.zeros(N+SR*2)
def add(t,x,v,b=None):
    b=fx if b is None else b;i=int(t*SR)
    if i<0 or i>=len(b):return
    x=x[:len(b)-i];b[i:i+len(x)]+=x*v
def tone(f0,f1,d,dec,h=0.):
    n=int(SR*d);u=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-u*30);p=2*np.pi*np.cumsum(f)/SR
    return(np.sin(p)+h*np.sin(2*p))*np.exp(-u*dec)*np.minimum(1,u/.003)*np.minimum(1,(d-u)/.02)
def noise(d,lo,hi,sh):
    n=int(SR*d);X=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/SR);X*=np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/(.5*np.log(hi/lo)))**2);x=np.fft.irfft(X,n);x/=np.abs(x).max();return x*sh(np.arange(n)/n)
pop=lambda t,f=520,v=.3:add(t,tone(f*.55,f,.16,28,.2),v)
def thud(t,v=.5,f=95):add(t,tone(f*2.2,f,.28,17,.35),v);add(t,noise(.05,300,2500,lambda u:(1-u)**3),v*.22)
tick=lambda t,v=.1:add(t,noise(.022,1800,6000,lambda u:(1-u)**4),v*(.8+.4*rng.random()))
whoosh=lambda t,d=.4,v=.12:add(t,noise(d,300,2600,lambda u:np.sin(np.pi*u)**2),v)
def chime(t,v=.14):[add(t+i*.08,tone(f,f,.8,6,.12),v) for i,f in enumerate((784,1175))]
def crack(t):[add(t+k*.028,noise(.05,900,5000,lambda u:(1-u)**3),.24) for k in range(3)]
boing=lambda t,v=.2:add(t,(lambda u:np.sin(2*np.pi*np.cumsum(260+170*np.sin(2*np.pi*9*u)*np.exp(-u*6)+u*180)/SR)*np.exp(-u*7))(np.arange(int(.4*SR))/SR),v)
# 첫 장면
for k in range(13): tick(.25+(e('h1')-.45)*k/13)
h=q('h2');add(h-.02,noise(.35,200,3200,lambda u:(1-u)**4),.12);thud(h+.02,.6,70);thud(h+.03,.25,140)
for k in range(13): tick(h+1.35+.55*k/13,.07)
A=h+2.2;whoosh(h+1.9,.35);thud(A+.35,.55);boing(A+.38,.16);chime(q('b1')+.85,.1)
t0=q('b2')
for i in range(3): thud(t0+i*.16+.2,.4,150+i*22)
cr=t0+1.0;whoosh(cr,.4,.13);[thud(cr+d,v,130) for d,v in((.25,.4),(.4,.36),(.56,.3))]
L=q('b3')-.15
for i in range(3): pop(L+.06+i*.1,440+i*110);pop(q('b3')+.55+i*.17,520+i*130,.16)
SS=[q('s1t')-.12,q('s2t')-.12,q('s3t')-.12]
for i,s in enumerate(SS):
    n=i+1;whoosh(s-.25,.45,.09);pop(s+.05,700,.18);pop(q(f's{n}x')-.06,330,.26);crack(q(f's{n}o')-.56);pop(q(f's{n}o')-.04,600,.3);chime(q(f's{n}o')+.02,.1);tick((SS+[q('z1')-.3])[i+1]-.4,.2)
X=q('s1x')
for k,d in enumerate((.35,.65,.95,1.3)): thud(X+d+.18,.4,120-k*9)
for k in range(5): boing(q('s1m')+.03+k*.571,.07)
O=q('s1o');whoosh(O+.15,.55,.12);thud(O+.75,.3,160);pop(q('s1n')+.6,420,.2);thud(q('s1n')+1.05,.3,190)
for hh in(q('s2x')+.62,q('s2m')+.75): whoosh(hh-.35,.35,.09);thud(hh,.45,210)
for k in range(8): tick(q('s2w')+k*.13,.14)
N2=q('s2n');whoosh(N2-1.0,1.0,.06);add(N2-.35,tone(130,70,.6,7,.4),.22)
for k in range(6): thud(q('s3w')+.1+k*.19+.18,.6,88-k*3)
O=q('s3o');whoosh(O+.3,.7,.13)
for k in range(9): tick(O+.4+k*.12,.13)
D=q('s3n');add(D-.15,noise(.4,250,900,lambda u:np.sin(np.pi*u)),.08);thud(D+.1,.25,170)
Z=q('z1')-.3;[tick(Z+.45+k*.3,.18) for k in range(4)];z=q('z2');whoosh(z-.1,.7,.08);n0=z+.55;pop(n0+.6,560,.24);pop(n0+.7,440,.24)
E=q('e1')-.45;whoosh(E-.15,.6,.1)
for i in range(3): pop(E+.52+i*.25,500+i*90,.26)
# 배경음악: 마림바 + 콘트라베이스 뜯기 + 손가락 튕기기 (112박, 직접 작곡)
bt=60/112;m=lambda n:440*2**((n-69)/12)
def mar(f,d=.5):u=np.arange(int(SR*d))/SR;return(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*28)+.12*np.sin(2*np.pi*f*9.5*u)*np.exp(-u*60))*np.exp(-u*9)*np.minimum(1,u/.002)
def bass(f):u=np.arange(int(SR*.45))/SR;return(np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u)*np.exp(-u*9))*np.exp(-u*6)*np.minimum(1,u/.004)
snap=lambda:noise(.06,1400,4200,lambda u:(1-u)**5)
CH=[(48,[60,64,67,72]),(45,[57,60,64,69]),(50,[62,65,69,74]),(43,[59,62,67,71])]
PT=[0,None,2,1,None,3,2,None];MEL=[[None]*8,[None,None,None,None,76,None,74,72],[None]*8,[None,None,79,None,76,None,74,None]]
def play(a,b):
    k=0;t=a
    while t<b:
        bar=k//8;st=k%8;r,c=CH[bar%4];sw=.05*bt if st%2 else 0;tt=t+sw
        p=PT[st]
        if p is not None:add(tt,mar(m(c[p]+12)),.16*(1.15 if st==0 else .9),mu)
        ml=MEL[bar%4][st]
        if ml:add(tt,mar(m(ml+12),.6),.13,mu)
        if st in(0,5):add(tt,bass(m(r-0)),.3 if st==0 else .2,mu)
        if st in(2,6):add(tt,snap(),.09,mu)
        k+=1;t=a+k*bt/2
play(A+.35,q('s3x')-.05);play(q('s3o')-.04,E+.5)
def cut(a,b,r=.06): # 음악 뚝
    i,j=int(a*SR),int(b*SR);n=int(r*SR);mu[i:i+n]*=np.linspace(1,0,n);mu[i+n:j]=0
cut(q('s3x')-.05,q('s3o')-.05)
add(q('s3x')+.15,tone(62,58,q('s3o')-q('s3x')-.6,.12,.6),.10) # 불길한 저음
for i,f in enumerate((60,64,67,72,76)): add(E+.55+i*.07,mar(m(f+12),1.2),.17,mu)
v=np.frombuffer(subprocess.run('ffmpeg -v error -i out/voice.wav -f f32le -ac 1 -ar 44100 -',shell=True,capture_output=True).stdout,'<f4')[:N].astype(float);v=np.pad(v,(0,N-len(v)))
env=np.convolve(np.abs(v),np.ones(6615)/6615,'same');duck=1-.5*np.clip(env/.05,0,1)
fx,mu=fx[:N],mu[:N];mixd=v+fx*.42*(1-.25*np.clip(env/.05,0,1))+mu*.36*duck;mixd[-SR//2:]*=np.linspace(1,0,SR//2)
mixd=np.tanh(mixd*1.5)/1.5;(mixd/np.abs(mixd).max()*.8).astype('<f4').tofile('out/m.f32')
vr=np.sqrt((v[np.abs(v)>.01]**2).mean());act=env>.03;print('목소리 대비 음악 dB',round(20*np.log10(np.sqrt(((mu*.36*duck)[act]**2).mean())/vr),1))
F='-f f32le -ar 44100 -ac 1 -i out/m.f32'
r=subprocess.run(f'ffmpeg -nostats {F} -af loudnorm=I=-15:TP=-1.5:LRA=9:print_format=json -f null -',shell=True,capture_output=True,text=True).stderr;k=json.loads(r[r.rindex('{'):])
af=f"loudnorm=I=-15:TP=-1.5:LRA=9:measured_I={k['input_i']}:measured_TP={k['input_tp']}:measured_LRA={k['input_lra']}:measured_thresh={k['input_thresh']}:offset={k['target_offset']}:linear=true"
subprocess.run(f'ffmpeg -y -loglevel error -i h01_mg_silent.mp4 {F} -map 0:v -map 1:a -c:v copy -af {af} -ar 48000 -c:a aac -b:a 192k -ac 2 -movflags +faststart -shortest h01.mp4',shell=True,check=True)
