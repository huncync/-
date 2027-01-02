"""타입캐스트 목소리로 1~10화 대사를 만듦. 뭉게=혜리, 먹구=필재.
사용법: python typecast_voice.py <임시폴더> <출력폴더> [화 ...]   그다음 VOICEDIR=<출력폴더>/voiceNN 으로 assemble.py
인증 키는 코드에 넣지 않음: TYPECAST_API_KEY 환경변수, 또는 작업 환경에 저장된 키를 씀."""
import sys, os, json, hashlib, io, time, urllib.request, urllib.error, numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.io import wavfile
import story, couple
SR = 44100
WHO = {'p': 'tc_62e8f21e979b3860fe2f6a24', 'c': 'tc_68257f68bc6e3c161ab5078d'}   # 혜리, 필재
MODEL = {'p': 'ssfm-v31', 'c': 'ssfm-v30'}   # 혜리의 애교 톤(cute)은 v31에만 있음
BASE = {'p': ('cute', 1.0), 'c': ('tonedown', .8)}
EMO = {   # (화, 번호): (감정, 세기)
    (2, '01'): ('angry', .7), (2, '03'): ('angry', 1.1), (2, '05'): ('happy', 1.5), (2, '07'): ('happy', 1), (2, '09'): ('happy', .9),
    (3, '01'): ('happy', .9), (3, '03'): ('angry', .8), (3, '05'): ('angry', 1.4), (3, '07'): ('happy', 1.4), (3, '09'): ('happy', 1),
    (4, '02'): ('happy', 1), (4, '06'): ('sad', .8), (4, '10'): ('happy', 1.3), (4, '12'): ('happy', 1.5),
    (5, '01'): ('toneup', 1), (5, '03'): ('happy', 1.1), (5, '04'): ('happy', 1.2), (5, '05'): ('happy', 1.4), (5, '07'): ('sad', .9),
    (6, '01'): ('happy', 1.2), (6, '05'): ('whisper', 1), (6, '07'): ('whisper', 1),
    (7, '01'): ('sad', .8), (7, '07'): ('happy', 1.3), (7, '09'): ('happy', .9),
    (8, '01'): ('happy', 1), (8, '03'): ('happy', 1.1), (8, '10'): ('happy', 1.5), (8, '12'): ('happy', 1),
    (9, '01'): ('sad', .7), (9, '03'): ('angry', .9), (9, '04'): ('angry', .7), (9, '06'): ('angry', 1.1), (9, '09'): ('angry', .9),
    (10, '01'): ('happy', .8), (10, '03'): ('angry', .7), (10, '05'): ('sad', .8), (10, '09'): ('happy', 1.5)}
TEXT = {(5, '01'): '난 다이어트라, 안 먹어!', (7, '07'): '헤헤, 따뜻하다!'}   # 읽는 글을 따로 쓸 때
PIN = {(1, '01'): (('happy', 1.1), 1.0, 21), (1, '02'): (('normal', 1.0), 1.0, 7), (1, '03'): (('happy', 1.3), 1.0, 7), (1, '04'): (('happy', 1.1), 1.0, 21), (1, '05'): (('happy', 1.1), 1.0, 21), (1, '06'): (('happy', 1.5), 1.0, 33), (1, '07'): (('normal', 1.0), 1.0, 7), (1, '08'): (('happy', 1.3), 1.0, 21), (1, '09'): (('happy', 1.5), 1.0, 7), (1, '10'): (('normal', 1.0), 1.0, 21),
    # 말끝과 길이를 비교해서 고른 대사: (감정, 빠르기, 번호)
    (4, '01'): (('tonedown', 0.8), 1.0, 7), (2, '02'): (('normal', 1.0), 1.2, 21), (2, '04'): (('normal', 1.0), 1.2, 21), (2, '06'): (('normal', 1.0), 1.0, 7), (3, '04'): (('normal', 1.0), 1.2, 7), (3, '06'): (('tonedown', 0.3), 1.0, 21), (4, '03'): (('tonedown', 0.8), 1.2, 21), (4, '05'): (('normal', 1.0), 1.0, 21), (4, '07'): (('normal', 1.0), 1.2, 7), (5, '01'): (('happy', 0.8), 1.0, 21), (5, '02'): (('tonedown', 0.3), 1.0, 21), (5, '06'): (('normal', 1.0), 1.0, 21), (5, '10'): (('normal', 1.0), 1.0, 7), (6, '02'): (('tonedown', 0.3), 1.0, 7), (6, '04'): (('normal', 1.0), 1.0, 21), (6, '06'): (('tonedown', 0.8), 1.2, 7), (5, '08'): (('normal', 1.0), 1.2, 33), (7, '01'): (('sad', 0.6), 1.2, 21), (10, '10'): (('tonedown', 0.8), 1.2, 21), (7, '02'): (('tonedown', 0.3), 1.2, 21), (7, '04'): (('normal', 1.0), 1.0, 7), (7, '06'): (('tonedown', 0.8), 1.2, 21), (7, '08'): (('tonedown', 0.3), 1.0, 7), (7, '10'): (('normal', 1.0), 1.0, 21), (8, '02'): (('tonedown', 0.3), 1.0, 21), (8, '04'): (('normal', 1.0), 1.0, 21), (8, '06'): (('normal', 1.0), 1.2, 7), (9, '02'): (('normal', 1.0), 1.2, 21), (9, '05'): (('normal', 1.0), 1.2, 7), (10, '04'): (('normal', 1.0), 1.0, 21)}
PIN.update({   # 뭉게(혜리): 세 번씩 만들어 발음, 길이, 말끝이 가장 나은 것
    (1, '01'): (('happy', 1.1), 1.0, 33), (1, '03'): (('happy', 1.3), 1.0, 7), (1, '04'): (('happy', 1.1), 1.0, 7), (1, '05'): (('happy', 1.1), 1.0, 21), (1, '06'): (('happy', 1.5), 1.0, 33),
    (1, '08'): (('happy', 1.3), 1.0, 7), (1, '09'): (('happy', 1.5), 1.0, 7), (2, '01'): (('angry', 0.7), 1.0, 33), (2, '03'): (('angry', 1.1), 1.0, 21), (2, '05'): (('happy', 1.5), 1.0, 21),
    (2, '07'): (('happy', 1), 1.0, 21), (2, '09'): (('happy', 0.9), 1.0, 7), (3, '01'): (('happy', 0.9), 1.0, 21), (3, '03'): (('angry', 0.8), 1.0, 7), (3, '05'): (('angry', 1.4), 1.0, 7),
    (3, '07'): (('happy', 1.4), 1.0, 7), (3, '09'): (('happy', 1), 1.0, 21), (4, '02'): (('happy', 1), 1.0, 21), (4, '04'): (('cute', 1.0), 1.0, 21), (4, '06'): (('sad', 0.8), 1.0, 21),
    (4, '08'): (('cute', 1.0), 1.0, 33), (4, '10'): (('happy', 1.3), 1.0, 21), (4, '12'): (('happy', 1.5), 1.0, 7), (5, '01'): (('normal', 1.0), 1.0, 21), (5, '03'): (('happy', 1.1), 1.0, 21),
    (5, '04'): (('happy', 1.2), 1.0, 21), (5, '05'): (('happy', 1.4), 1.0, 21), (5, '07'): (('sad', 0.9), 1.0, 7), (5, '09'): (('cute', 1.0), 1.0, 21), (6, '01'): (('happy', 1.2), 1.0, 21),
    (6, '03'): (('cute', 1.0), 1.0, 21), (6, '05'): (('whisper', 1), 1.0, 7), (6, '07'): (('whisper', 1), 1.0, 21), (7, '01'): (('sad', 0.6), 1.0, 7), (7, '03'): (('cute', 1.0), 1.0, 21),
    (7, '05'): (('cute', 1.0), 1.0, 21), (7, '07'): (('happy', 1.3), 1.0, 7), (7, '09'): (('happy', 0.9), 1.0, 7), (8, '01'): (('happy', 1), 1.0, 7), (8, '03'): (('happy', 1.1), 1.0, 21),
    (8, '05'): (('cute', 1.0), 1.0, 7), (8, '08'): (('cute', 1.0), 1.0, 21), (8, '10'): (('happy', 1.5), 1.14, 33), (8, '12'): (('happy', 1), 1.0, 7), (9, '01'): (('sad', 0.7), 1.19, 21),
    (9, '03'): (('angry', 0.9), 1.0, 33), (9, '04'): (('angry', 0.7), 1.0, 21), (9, '06'): (('angry', 1.1), 1.0, 7), (9, '09'): (('angry', 0.9), 1.0, 33), (10, '01'): (('happy', 0.8), 1.0, 21),
    (10, '03'): (('angry', 0.7), 1.0, 7), (10, '05'): (('sad', 0.8), 1.0, 7), (10, '09'): (('happy', 1.5), 1.0, 21)})
def say(raw, who, text, emo, tempo=1.0, seed=7):
    b = dict(voice_id=WHO[who], text=text, model=MODEL[who], language='kor', seed=seed, prompt=dict(emotion_type='preset', emotion_preset=emo[0], emotion_intensity=emo[1]), output=dict(audio_format='wav', audio_tempo=round(tempo, 2)))
    f = f'{raw}/{hashlib.md5(json.dumps(b, sort_keys=True).encode()).hexdigest()[:12]}.wav'
    if not os.path.exists(f):
        h = {'Content-Type': 'application/json', 'User-Agent': 'tts-script'}; k = os.environ.get('TYPECAST_API_KEY')
        if k: h['X-API-KEY'] = k
        for n in range(5):
            try: d = urllib.request.urlopen(urllib.request.Request('https://api.typecast.ai/v1/text-to-speech', json.dumps(b).encode(), h), timeout=90).read(); break
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503) and n < 4: time.sleep(2*(n+1)); continue
                raise SystemExit(f'{e.code} {e.read()[:300]}')
        open(f, 'wb').write(d)
    r, x = wavfile.read(f); assert r == SR; x = x.astype('f')/32768; on = np.where(np.abs(x) > .025*np.abs(x).max())[0]
    x = x[max(on[0]-500, 0):on[-1]+2500].copy(); n = min(1500, len(x)//4); x[-n:] *= np.linspace(1, 0, n); return x
def main(raw, out, *eps):
    os.makedirs(raw, exist_ok=True); L = []
    for e in map(int, eps or range(1, 11)):
        T = story.TALK1 if e == 1 else couple.TALK[2] if e == 2 else story.EP[e]['talk']; end = 13.5 if e == 1 else 15.5 if e == 2 else story.EP[e]['len']
        for k, t in enumerate(T): L.append((e, t[0], t[3], TEXT.get((e, t[0])) or (story.SAY2[k] if e == 2 else t[5]), t[2], (T[k+1][1] if k+1 < len(T) else end)-t[1]-.05))
    def one(l):
        e, n, w, s, d, room = l; pin = PIN.get((e, n)); emo = pin[0] if pin else EMO.get((e, n), BASE[w]); tp = pin[1] if pin else 1; x = say(raw, w, s, emo, *(pin[1:] if pin else ())); a = len(x)/SR; want = min(max(d*1.3, .5), room)
        if not pin and a > want*1.03: tp = min(a/want, 1.4); x = say(raw, w, s, emo, tp)
        b = len(x)/SR; os.makedirs(f'{out}/voice{e:02d}', exist_ok=True); wavfile.write(f'{out}/voice{e:02d}/{n}.wav', SR, (x/np.abs(x).max()*.9*32767).astype('int16'))
        return f"{e} {n} {w} {a:.2f}->{b:.2f}s x{tp:.2f} (입 {d}) {'!! 겹침' if b > room+.05 else ''} {s}"
    with ThreadPoolExecutor(4) as P:
        for r in P.map(one, L): print(r, flush=True)
if __name__ == '__main__': main(*sys.argv[1:])
