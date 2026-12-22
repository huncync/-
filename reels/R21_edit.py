# R21 가로 편집: 말 사이 공백 자르기 → 자막(ASS) · 상단 고정 텍스트 · 카톡 그래픽 · 소리 크기
import wave, numpy as np, subprocess, sys
from PIL import Image
FONT = sys.argv[1] if len(sys.argv) > 1 else 'Pretendard'
FONTDIR = sys.argv[2] if len(sys.argv) > 2 else '/tmp/claude-0/s/882268951603/scratchpad/fonts/public/static'
SRC = sys.argv[3] if len(sys.argv) > 3 else 'src.mp4'
OUT = sys.argv[4] if len(sys.argv) > 4 else 'R21_draft.mp4'
wf = wave.open('audio.wav'); A = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768
DUR = len(A) / 16000
def db(t): s = A[int(t*16000):int((t+0.05)*16000)]; return 20*np.log10(np.sqrt((s**2).mean())+1e-9) if len(s) else -90
def refine(s, e, th=-24):
    ts = [t for t in np.arange(s-0.4, s+0.3, 0.05) if db(t) > th]; s2 = ts[0] if ts else s
    te = [t for t in np.arange(e-0.3, e+0.6, 0.05) if db(t) > th]; e2 = te[-1]+0.05 if te else e
    return max(0, s2-0.10), min(DUR, e2+0.18)
# (원본 구간들, [(자막, 구간 안에서 시작 원본 시각, 강조)])  강조: None · 'gold' · 'bold'
C = [
 ([(4.30, 8.96)], [('헤어지고 1년,\\N남자는 다 잊었을까요?', 4.30, 'big')]),
 ([(12.39, 13.43)], [('아닙니다.', 12.39, None)]),
 ([(17.61, 20.89)], [('1년째에 바뀌는 게 따로 있습니다.', 17.61, None)]),
 ([(25.21, 27.23)], [('한 해가 끝나는 밤에는,', 25.21, None)]),
 ([(31.96, 35.60)], [('남자도 한 해를 돌아봅니다.', 31.96, None)]),
 ([(38.88, 40.70)], [('1년 뒤에 오는 연락,', 38.88, None)]),
 ([(43.30, 45.08)], [('구별하는 법은 마지막에 있습니다.', 43.30, None)]),
 ([(58.56, 59.58)], [('6개월.', 58.56, 'bold')]),
 ([(64.76, 67.60)], [('남자가 제일 멀쩡해 보일 때입니다.', 64.76, None)]),
 ([(70.42, 74.24)], [('일도, 운동도, 약속도', 70.42, None)]),
 ([(76.48, 78.02)], [('꽉 채웁니다.', 76.48, None)]),
 ([(84.12, 87.90)], [('"이제 괜찮아"를 입에 달고 살아요.', 84.12, 'bold')]),
 ([(103.17, 105.21)], [('정말 괜찮은 사람은,', 103.17, None)]),
 ([(106.46, 108.94)], [('그 말을 그렇게 자주 하지 않습니다.', 106.46, None)]),
 ([(115.62, 119.08)], [('그렇게 계절이 한 바퀴 돕니다.', 115.62, 'bold')]),
 ([(124.09, 127.41)], [('처음 만난 계절, 같이 걷던 길,', 124.09, None)]),
 ([(132.64, 134.16)], [('그녀가 좋아하던 노래.', 132.64, None)]),
 ([(137.24, 138.14)], [('날짜는 잊어도,', 137.24, None)]),
 ([(140.06, 142.52)], [('날씨가 기억을 꺼냅니다.', 140.06, 'bold')]),
 ([(147.07, 149.93)], [('그래서 같이 걷던 길을,', 147.07, None)]),
 ([(151.98, 153.90)], [('일부러 돌아갑니다.', 151.98, None)]),
 ([(158.95, 159.77)], [('1년.', 158.95, 'bold')]),
 ([(162.41, 164.93)], [('여기서 마음이 바뀝니다.', 162.41, None)]),
 ([(172.70, 174.76)], [('"보고 싶다"가 아니라,', 172.70, None)]),
 ([(178.48, 182.96)], [('"그때 나는 왜 그랬지"가 됩니다.', 178.48, None)]),
 ([(193.50, 195.36)], [('그녀가 그리운 것보다,', 193.50, None)]),
 ([(197.38, 199.90)], [('그때의 내가 더 후회되는 겁니다.', 197.38, 'gold')]),
 ([(210.23, 214.35)], [('그래서 1년 뒤에 오는 연락은, 둘로 나뉩니다.', 210.23, None)]),
 ([(217.48, 219.06)], [('구별은 하나입니다.', 217.48, 'bold')]),
 ([(230.27, 232.69)], [('무엇이 미안한지 말하느냐.', 230.27, None)]),
 ([(234.90, 238.24)], [('"잘 지내?" 안부만 묻는 남자는,', 234.90, None)]),
 ([(240.52, 241.78)], [('지금 외로운 겁니다.', 240.52, None)]),
 ([(246.08, 247.94)], [('"그때 내가 이래서 미안했어."', 246.08, None)]),
 ([(251.73, 253.85)], [('이렇게 말하는 남자는,', 251.73, None)]),
 ([(256.28, 258.26)], [('1년 동안 생각한 겁니다.', 256.28, 'gold')]),
 ([(270.89, 272.35), (274.71, 275.65)], [('그러니 "잘 지내?"가 오면,', 270.89, None)]),
 ([(277.02, 279.88)], [('길게 답하지 마십시오.', 277.02, None)]),
 ([(286.80, 287.96)], [('이 한 줄이면 됩니다.', 286.80, None)]),
 ([(297.40, 300.58)], [('"응, 잘 지내. 무슨 일 있어?"', 297.40, 'bold')]),
 ([(310.36, 314.70)], [('그 다음 문장이, 그 사람의 진짜 대답입니다.', 310.36, None)]),
 ([(319.88, 321.28)], [('안부만 돌아오면,', 319.88, None)]),
 ([(327.64, 330.10)], [('더 답하지 않아도 됩니다.', 327.64, None)]),
 ([(335.65, 337.05)], [('그때 얘기를 꺼내면,', 335.65, None)]),
 ([(341.03, 344.15)], [('그때 천천히 정하십시오.', 341.03, None)]),
 ([(351.14, 354.26)], [('어느 쪽이든, 정하는 건 당신입니다.', 351.14, 'bold')]),
 ([(366.18, 369.92)], [('남자들은 이 얘기 여자한테 안 해 줍니다.', 366.18, None), ('그래서 제가 합니다.', 368.22, None)]),
 ([(372.17, 374.98)], [('그 사람이 말 안 하는 속마음,', 372.17, None)]),
 ([(376.54, 379.30)], [('남자 입장에서 번역해 드리겠습니다.', 376.54, None)]),
 ([(383.08, 383.94)], [('팔로우해 두십시오.', 383.08, 'bold')]),
]
KAKAO = (35, 39)   # 「그러니 "잘 지내?"가 오면」 ~ 「그 다음 문장이…」 (C의 번호, 0부터)
segs, subs, t, kak = [], [], 0.0, [None, None]
for ci, (rngs, ss) in enumerate(C):
    rr = [refine(a, b) for a, b in rngs]
    if ci == len(C)-1: rr[-1] = (rr[-1][0], DUR)
    cstart = t
    maps = []
    for a, b in rr: maps.append((a, b, t)); segs.append((a, b)); t += b - a
    def at(src):  # 원본 시각 → 편집 시각
        for a, b, o in maps:
            if src <= b: return o + max(0, src - a)
        return t
    for k, (txt, s0, st) in enumerate(ss):
        st_t = cstart if k == 0 else at(s0) - 0.05
        en_t = at(ss[k+1][1]) - 0.05 if k+1 < len(ss) else t
        subs.append([st_t, en_t, txt, st])
    if ci == KAKAO[0]: kak[0] = cstart
    if ci == KAKAO[1]: kak[1] = t
HOLD = 2.0
total = t + HOLD
# 자막을 다음 말 직전까지 이어 두기 (깜빡임 줄이기)
for i in range(len(subs)-1): subs[i][1] = subs[i+1][0]
subs[-1][1] = total
def ts(x): h = int(x//3600); m = int(x%3600//60); s = x%60; return f'{h}:{m:02d}:{s:05.2f}'
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{FONT},66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,80,80,70,1
Style: Gold,{FONT},70,&H0042C5F5,&H0042C5F5,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,80,80,70,1
Style: Big,{FONT},84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,3,2,80,80,90,1
Style: Top,{FONT},50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,4,1,7,60,60,48,1
Style: Lab,{FONT},30,&H00E6E6E6,&H00E6E6E6,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,3,0,7,62,60,112,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 1,{ts(0)},{ts(total)},Top,,0,0,0,,헤어지고 1년, 남자 머릿속
Dialogue: 1,{ts(0)},{ts(total)},Lab,,0,0,0,,남자들끼리 하는 말
"""
for a, b, txt, st in subs:
    style = {'gold': 'Gold', 'big': 'Big'}.get(st, 'Sub')
    pre = '{\\c&H00FFFFFF&\\fs72}' if st == 'bold' else ''
    ass += f'Dialogue: 0,{ts(a)},{ts(b)},{style},,0,0,0,,{pre}{txt}\n'
open('r21.ass', 'w', encoding='utf-8').write(ass)
# 카톡 그래픽 가로용
im = Image.open('/home/user/-/reels/gfx/R21_solution.png').crop((57, 1084, 1023, 1631))
im = im.resize((int(im.width*0.72), int(im.height*0.72)), Image.LANCZOS); im.save('kakao_land.png')
# 자르기 + 붙이기 (조각마다 따로 잘라 메모리 아끼기)
import os
os.makedirs('parts', exist_ok=True)
lst = []
for i, (a, b) in enumerate(segs):
    d = b - a; p = f'parts/{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', SRC, '-t', f'{d:.3f}', '-vf', 'scale=1920:1080:flags=lanczos,setsar=1,fps=30',
                    '-af', f'afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p',
                    '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', p.replace('.mp4', '.mov')], check=True)
    lst.append(f"file '{p.replace('.mp4', '.mov')}'")
open('parts/list.txt', 'w').write('\n'.join(l.replace('parts/', '') for l in lst))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'parts/list.txt', '-c', 'copy', 'cut.mov'], check=True)
fc = [f'[0:v]tpad=stop_mode=clone:stop_duration={HOLD}[sv]',
      f"[sv][1:v]overlay=x=W-w-70:y=300:enable='between(t,{kak[0]:.2f},{kak[1]:.2f})'[kv]",
      f'[kv]subtitles=r21.ass:fontsdir={FONTDIR}[ov]',
      f'[0:a]apad=pad_dur={HOLD},loudnorm=I=-14:TP=-1.5:LRA=11[oa]']
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', 'cut.mov', '-loop', '1', '-i', 'kakao_land.png', '-filter_complex', ';'.join(fc), '-map', '[ov]', '-map', '[oa]', '-t', f'{total:.2f}',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-map_metadata', '-1', '-movflags', '+faststart', OUT]
subprocess.run(cmd, check=True)
print('total', round(total, 1), 'clips', len(segs), 'kakao', round(kak[0], 1), round(kak[1], 1))
