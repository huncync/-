"""먹구·뭉게 대사 음성(Supertonic, 무료·로컬). 사용법: python voices.py <출력폴더> [남자목소리] [여자목소리] [화,쉼표] -> <출력폴더>/voiceNN/"""
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
PIT = dict(c=1.04, p=1.17); PIT3 = dict(c=1.0, p=1.1)   # 3화부터는 조금 더 차분하게
# (이름, 말하는 쪽, 읽는 글, 속도)
LINES = [('01', 'p', '나, 안 삐졌거든?', 1.05), ('02', 'c', '그래.', .95), ('03', 'p', '그래?!', 1.0), ('04', 'c', '이거나 먹어.', 1.0),
         ('05', 'p', '헐! 나 이거 먹고 싶었는데!', 1.15), ('06', 'c', '오다가, 보이길래.', 1.0), ('07', 'p', '여기, 한 시간 줄 서야 되는데?', 1.15),
         ('08', 'c', '식기 전에 먹어.', 1.05), ('09', 'p', '케이크인데?', 1.0)]
def main():
    from supertonic import TTS
    import story
    out = sys.argv[1]; only = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [2]; tts = TTS(auto_download=True); vs = dict(c=sys.argv[2] if len(sys.argv) > 2 else 'M2', p=sys.argv[3] if len(sys.argv) > 3 else 'F2')
    for ep in only:
        d = f'{out}/voice{ep:02d}'; os.makedirs(d, exist_ok=True); L = [(n, w, t, sp, None) for n, w, t, sp in LINES] if ep == 2 else [(n, w, say, 1.0, dur) for n, _, dur, w, _, say in story.EP[ep]['talk']]; pit = PIT if ep == 2 else PIT3
        for n, who, txt, sp, dur in L:
            for _ in range(2):   # 입 움직임 길이(dur)에 맞게 한 번 더 속도 조절
                np.random.seed(3); w, _d = tts.synthesize(txt, voice_style=tts.get_voice_style(voice_name=vs[who]), lang='ko', speed=sp*.92/pit[who], total_steps=16); w = resample_poly(np.asarray(w).squeeze(), 100, round(100*pit[who]))
                on = np.where(np.abs(w) > .015)[0]; w = w[max(on[0]-400, 0):on[-1]+2500]; L_ = len(w)/tts.sample_rate
                if dur is None or .88 < L_/dur < 1.08: break
                sp = min(max(sp*L_/dur, .85), 1.4)
            wavfile.write(f'{d}/{n}.wav', tts.sample_rate, (w*32767/max(np.abs(w).max(), .01)*.9).astype('int16')); print(ep, n, who, round(L_, 2), '/', dur, txt, flush=True)
if __name__ == '__main__': main()
