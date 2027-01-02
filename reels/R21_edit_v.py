# R21 세로(1080x1920) 편집 · 썸네일 틀: 위 제목 · 가운데 가로 영상 · 아래 짧은 자막 · 싸만코체 · 공백 최소
import json, os, subprocess, wave, numpy as np
from PIL import Image
SRC = os.environ.get('SRC', 'src.mp4'); OUT = os.environ.get('OUT', 'R21_v3.mp4')
FD = '/tmp/claude-0/s/882268951603/scratchpad/fonts/samanco'
src = open('edit.py').read(); g = {}; exec(src[src.index('C = ['):src.index('KAKAO = ')], g); C = g['C']
d = json.load(open('tr_medium.json')); W = [list(w) for s in d for w in s['w']]
wf = wave.open('audio.wav'); A = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768; DUR = len(A) / 16000
def db(t): s = A[max(0, int(t*16000)):int((t+0.04)*16000)]; return 20*np.log10(np.sqrt((s**2).mean())+1e-9) if len(s) else -90
# 1) 장면마다 (단어 시작, 끝, 자막 글자) 목록
words = []   # (s, e, tok, style, newline_before_scene)
for i, (rngs, ss) in enumerate(C):
    ws = [w for w in W if any(r0-0.05 <= w[0] <= r1+0.05 for r0, r1 in rngs)]
    if i == 25: ws = [[ws[0][0], ws[1][1], '그녀가']] + ws[2:]
    if i == 42: ws = [[335.65, 336.0, ''], [336.05, 336.43, ''], [336.43, 337.05, '']]
    toks = ' '.join(t for t, _, _ in ss).replace('\\N', ' ').replace('해 줍니다.', '해줍니다.').split()
    assert len(ws) == len(toks), (i, ws, toks)
    st = ss[0][2]
    for k, (w, t) in enumerate(zip(ws, toks)): words.append([w[0], w[1], t, st, k == 0])
# 2) 자르기: 장면 구간 안에서 소리 나는 곳만 남기기 (0.12초 넘는 쉼은 모두 자름)
FR = 0.02
TH=float(os.environ.get('TH',-26)); GAP=float(os.environ.get('GAP',0.12)); PAD=float(os.environ.get('PAD',0.05))
def voiced(a, b, th=None, gap=None, pad=None, minlen=0.08):
    th = TH if th is None else th; gap = GAP if gap is None else gap; pad = PAD if pad is None else pad
    ts = np.arange(a, b, FR); on = [db(t) > th for t in ts]; regs = []; cur = None
    for t, o in zip(ts, on):
        if o: cur = [t, t+FR] if cur is None else [cur[0], t+FR]
        elif cur is not None and t - cur[1] > gap: regs.append(cur); cur = None
    if cur: regs.append(cur)
    regs = [r for r in regs if r[1]-r[0] >= minlen]
    return [[max(a, r[0]-pad), min(b, r[1]+pad)] for r in regs]
scene = []   # 장면별 원본 구간 (앞뒤 조금 여유)
for i, (rngs, ss) in enumerate(C):
    for r0, r1 in rngs:
        if i == 42: r0 = 335.6
        if i == 38: r0 = 297.3
        scene.append((r0 - 0.3, min(DUR, r1 + 0.4)))
clips = []
END = float(os.environ.get('END', 0.12))
for a, b in scene:
    vs = voiced(a, b)
    if vs: vs[-1][1] = min(b, vs[-1][1] + END)
    for r in vs:
        if clips and r[0] < clips[-1][1]: clips[-1][1] = max(clips[-1][1], r[1])
        else: clips.append(r)
# 영상 프레임(1/30초) 경계에 맞춰 자르기 → 소리와 입모양이 어긋나지 않게
clips = [[round(a*30)/30, round(b*30)/30] for a, b in clips]
clips = [c for c in clips if c[1] > c[0]]
# 3) 편집 시간표 (잘린 쉼 안의 시각은 다음 조각 시작으로)
offs = []; t = 0
for a, b in clips: offs.append((a, b, t)); t += b - a
def M(x):
    for a, b, o in offs:
        if x < a: return o
        if x <= b: return o + x - a
    return t
SP = float(os.environ.get('SP', 1.0))
wt = {j: M(w[0]) / SP for j, w in enumerate(words)}
HOLD = 1.5; total = t / SP + HOLD
# 4) 자막: 뜻 단위로 짧게 (| 로 나눔)
CH = ["헤어지고 1년,|남자는 다|잊었을까요?", "아닙니다.", "1년째에|바뀌는 게|따로 있습니다.", "한 해가 끝나는|밤에는,", "남자도|한 해를 돌아봅니다.",
 "1년 뒤에|오는 연락,", "구별하는 법은|마지막에 있습니다.", "6개월.", "남자가 제일|멀쩡해 보일 때입니다.", "일도,|운동도,|약속도", "꽉 채웁니다.",
 '"이제 괜찮아"를|입에 달고 살아요.', "정말 괜찮은|사람은,", "그 말을|그렇게 자주|하지 않습니다.", "그렇게 계절이|한 바퀴 돕니다.",
 "처음 만난 계절,|같이 걷던 길,", "그녀가 좋아하던|노래.", "날짜는 잊어도,", "날씨가|기억을 꺼냅니다.", "그래서|같이 걷던 길을,", "일부러 돌아갑니다.",
 "1년.", "여기서|마음이 바뀝니다.", '"보고 싶다"가|아니라,', '"그때 나는|왜 그랬지"가|됩니다.', "그녀가|그리운 것보다,", "그때의 내가|더 후회되는|겁니다.",
 "그래서 1년 뒤에|오는 연락은,|둘로 나뉩니다.", "구별은 하나입니다.", "무엇이|미안한지|말하느냐.", '"잘 지내?"|안부만 묻는|남자는,', "지금 외로운 겁니다.",
 '"그때 내가|이래서 미안했어."', "이렇게 말하는|남자는,", "1년 동안|생각한 겁니다.", '그러니|"잘 지내?"가 오면,', "길게 답하지|마십시오.", "이 한 줄이면|됩니다.",
 '"응, 잘 지내.|무슨 일 있어?"', "그 다음 문장이,|그 사람의|진짜 대답입니다.", "안부만|돌아오면,", "더 답하지|않아도 됩니다.", "그때 얘기를|꺼내면,",
 "그때|천천히 정하십시오.", "어느 쪽이든,|정하는 건|당신입니다.", "남자들은 이 얘기|여자한테|안 해 줍니다.|그래서|제가 합니다.", "그 사람이|말 안 하는|속마음,",
 "남자 입장에서|번역해 드리겠습니다.", "팔로우해 두십시오."]
assert len(CH) == len(C)
sc_tok = {}
for j, w in enumerate(words):
    if w[4]: sc = len(sc_tok)
    sc_tok.setdefault(sc, []).append(j)
chunks = []   # (첫 단어 번호, 글자, 장면 강조)
for sc, line in enumerate(CH):
    js = sc_tok[sc]; pos = 0; cum = []
    for j in js: pos += len(words[j][2].replace(' ', '')); cum.append(pos)
    got = 0
    for part in line.split('|'):
        k = next(i for i, c in enumerate(cum) if c > got)   # 이 조각이 시작하는 단어
        chunks.append((js[k], part, words[js[0]][3])); got += len(part.replace(' ', ''))
    assert got == cum[-1], (sc, line, [words[j][2] for j in js])
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
def sub_start(j):
    if words[j][4]: return next((M(a) for a, b in clips if b > words[j][0]-0.4 and a >= words[j][0]-0.4), M(words[j][0])) / SP
    return max(0, wt[j] - 0.06)
ST = [sub_start(c[0]) for c in chunks]; ST[0] = 0.0
ev = []; QO = [False]
for n, (j, txt, st) in enumerate(chunks):
    a = ST[n]; b = ST[n+1] if n+1 < len(chunks) else total
    if n+1 < len(chunks) and chunks[n+1][0] == j: b = a   # 같은 단어에서 두 조각이면 뒤만 보이게
    if b - a < 0.05: continue
    show = ''
    for ch in txt:
        if ch == '"': show += '”' if QO[0] else '“'; QO[0] = not QO[0]
        else: show += ch
    col = '\\c&H0042C5F5&' if st == 'gold' else ''
    ev.append(f'Dialogue: 0,{ts(a)},{ts(b)},Sub,,0,0,0,,{{\\an8\\pos(540,1330)}}{show}')
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,Binggrae Samanco,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,2,40,40,0,1
Style: Sub,Binggrae Samanco,156,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,{ts(0)},{ts(total)},Title,,0,0,0,,{{\\an2\\pos(540,650)}}헤어지고 1년,\\N남자 머릿속
""" + '\n'.join(ev) + '\n'
open('r21v3.ass', 'w', encoding='utf-8').write(ass)
# 카톡 그래픽: 「그러니 "잘 지내?"가 오면」 ~ 「진짜 대답입니다」 · 아래 검은 칸
k0 = next(j for j, w in enumerate(words) if w[2] == '그러니'); k1 = max(j for j, w in enumerate(words) if w[2] == '대답입니다.')
ka, kb = wt[k0], wt[k1] + 0.6
im = Image.open('/home/user/-/reels/gfx/R21_solution.png').crop((57, 1084, 1023, 1565)); im = im.resize((int(im.width*.62), int(im.height*.62)), Image.LANCZOS); im.save('kakao_v3.png')
kx, ky = (1080 - im.width)//2, 1520
# 조각 자르기 → 붙이기
if os.environ.get('DRY'): raise SystemExit
# 소리: 원본 전체를 48kHz로 풀어 놓고, 영상 프레임과 같은 경계에서 샘플 단위로 잘라 붙이기
if not os.path.exists('a48.wav') or os.environ.get('SRC'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-vn', '-ac', '2', '-ar', '48000', '-c:a', 'pcm_s16le', 'a48.wav'], check=True)
w48 = wave.open('a48.wav'); A48 = np.frombuffer(w48.readframes(w48.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float32)
pieces = []
for i, (a, b) in enumerate(clips):
    nf = round((b - a) * 30)
    s0 = round(a * 48000); n = nf * 1600
    seg = A48[s0:s0 + n].copy()
    if len(seg) < n: seg = np.vstack([seg, np.zeros((n - len(seg), 2), np.float32)])
    f = min(len(seg)//2, 960); ramp = np.linspace(0, 1, f)[:, None]
    seg[:f] *= ramp; seg[-f:] *= ramp[::-1]
    pieces.append(seg)
aud = np.clip(np.vstack(pieces), -32768, 32767).astype(np.int16)
wo = wave.open('cut3.wav', 'wb'); wo.setnchannels(2); wo.setsampwidth(2); wo.setframerate(48000); wo.writeframes(aud.tobytes()); wo.close()
SEL = '+'.join(f'between(n,{round(a*30)},{round(b*30)-1})' for a, b in clips)
# 아이폰 원본(HDR · HLG)은 일반 화면 색(bt709)으로 바꿈 · 폰이 변환한 색과 가장 비슷한 hable
HDR = 'arib-std-b67' in subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=color_transfer', '-of', 'csv=p=0', SRC], capture_output=True, text=True).stdout
SCALE = ('zscale=w=1080:h=608:t=linear:npl=203:f=lanczos,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p'
         if HDR else 'scale=1080:608:flags=lanczos')
fc = [f'color=c=black:s=1080x1920:r=30:d={total:.2f}[bg]',
      f"[0:v]fps=30:start_time=0,select='{SEL}',setpts=N/30/TB,{SCALE},setsar=1,setpts=PTS/{SP},tpad=stop_mode=clone:stop_duration={HOLD}[v]",
      '[bg][v]overlay=x=0:y=656:shortest=0[b1]',
      f"[b1][1:v]overlay=x={kx}:y={ky}:enable='between(t,{ka:.2f},{kb:.2f})'[b2]",
      f'[b2]subtitles=r21v3.ass:fontsdir={FD}[ov]',
      f'[2:a]atempo={SP},apad=pad_dur={HOLD},loudnorm=I=-14:TP=-1.5:LRA=11[oa]']
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-loop', '1', '-i', 'kakao_v3.png', '-i', 'cut3.wav', '-filter_complex', ';'.join(fc), '-map', '[ov]', '-map', '[oa]', '-t', f'{total:.2f}',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', os.environ.get('CRF', '19'), '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-map_metadata', '-1', '-movflags', '+faststart', OUT], check=True)
print('total', round(total, 1), 'clips', len(clips), 'chunks', len(chunks), 'kakao', round(ka, 1), round(kb, 1))

