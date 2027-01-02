# 드라이브 원본(HDR)에서 plate.yuv 만들기 · 컷은 t.json 그대로
import json,subprocess,os
T=json.load(open('t.json')); N=dict(a='0878',b='0879',c='0881'); J=[]
VF='zscale=w=1188:h=668:t=linear:npl=170:f=lanczos,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p'
def run(v,cs,out,s0):
    sel='+'.join(f'between(n,{round((a-s0)*30)},{round((b-s0)*30)-1})' for _,a,b in cs)
    return subprocess.Popen(['ffmpeg','-v','error','-y','-ss',f'{s0:.6f}','-i',f'../orig13/{N[v]}.mov','-t',f'{cs[-1][2]-s0+.5:.3f}','-an','-vf',f"fps=30:start_time=0,select='{sel}',setpts=N/30/TB,{VF}",'-fps_mode','passthrough','-f','rawvideo',out])
C=T['clips']; cc=[c for c in C if c[0]=='c']; k=len(cc)//2
parts=[('a',[c for c in C if c[0]=='a']),('b',[c for c in C if c[0]=='b']),('c',cc[:k]),('c',cc[k:])]; outs=[]
for i,(v,cs) in enumerate(parts):
    s0=0 if i<3 else int(cs[0][1])-1; o=f'hq{i}.yuv'; outs.append(o); J.append(run(v,cs,o,s0))
for p in J: assert p.wait()==0
F=1188*668*3//2
for (v,cs),o in zip(parts,outs): print(v,os.path.getsize(o)/F,sum(round((b-a)*30) for _,a,b in cs))
with open('plate.yuv','wb') as w:
    for o in outs: subprocess.run(['cat',o],stdout=w); os.remove(o)
