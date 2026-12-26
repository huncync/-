# R13 심플판: 원본 영상 + 후킹 제목 + 자막만 (카드 · 챕터 바 · 효과음 · 확대 · 색 보정 없음)
import json,os,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FONT=os.environ.get('FONT','/tmp/claude-0/s/882268951603/scratchpad/fonts/samanco/BinggraeSamanco-Bold.ttf')
T=json.load(open('t.json')); NF=round(T['total']*30); W,H=1080,1920; BY,BH=640,608; YEL=(255,214,64)
TITLE=[('싸운 다음 날 “밥 먹었어?”',(255,255,255)),('남자는 이미 사과했습니다',YEL)]
F=lambda s:ImageFont.truetype(FONT,int(s))
def line(im,txt,y,size,col,mx=990):
    s=size
    while F(s).getlength(txt)>mx: s-=1
    d=ImageDraw.Draw(im); d.text((W//2,y),txt,font=F(s),fill=col+(255,),anchor='mm'); return s
def base():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); s=min(line(Image.new('RGBA',(W,H)),t,0,120,c) for t,c in TITLE)
    for (t,c),y in zip(TITLE,(412,412+int(s*1.22))): line(im,t,y,s,c)
    return im
B=base(); q=False; L=[]; fr=[round(s*30) for s in T['ST']]+[NF]
for i,x in enumerate(T['TX']):
    o=''
    for c in x:
        if c=='"': o+='”' if q else '“'; q=not q
        else: o+=c
    im=B.copy(); line(im,o,BY+BH+118,128,(255,255,255)); im.save(f'pl/{i:02d}.png'); L.append(f"file 'pl/{i:02d}.png'\nduration {(fr[i+1]-fr[i])/30:.6f}")
open('pl.txt','w').write('\n'.join(L)+f"\nfile 'pl/{len(L)-1:02d}.png'\n")
if __name__=='__main__':
    af='apad=pad_dur=1.5,loudnorm=I=-14.5:TP=-2:LRA=11,aresample=48000'
    subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1188x668','-r','30','-color_range','tv','-colorspace','bt709','-i','plate.yuv','-f','concat','-safe','0','-i','pl.txt','-f','f32le','-ar','48000','-ac','2','-i','voice.f32',
     '-filter_complex',f'[0:v]scale={W}:{BH}:flags=lanczos,tpad=stop_mode=clone:stop_duration=2,pad={W}:{H}:0:{BY}:black[v];[1:v]fps=30,format=rgba,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[s];[v][s]overlay=0:0:format=yuv420[o];[2:a]{af}[a]',
     '-map','[o]','-map','[a]','-frames:v',str(NF),'-t',f'{NF/30:.4f}','-c:v','libx264','-preset','medium','-crf','16','-maxrate','20M','-bufsize','40M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-map_metadata','-1','-movflags','+faststart','R13_plain.mp4'],check=True)
