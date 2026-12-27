"""먹구·뭉게 대사 음성(Supertonic, 무료·로컬). 사용법: python voices.py <출력폴더> [남자목소리] [여자목소리]"""
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
PIT = dict(c=1.04, p=1.17)
# (이름, 말하는 쪽, 읽는 글, 속도)
LINES = [('01', 'p', '나, 안 삐졌거든?', 1.05), ('02', 'c', '그래.', .95), ('03', 'p', '그래?!', 1.0), ('04', 'c', '이거나 먹어.', 1.0),
         ('05', 'p', '헐! 나 이거 먹고 싶었는데!', 1.15), ('06', 'c', '오다가, 보이길래.', 1.0), ('07', 'p', '여기, 한 시간 줄 서야 되는데?', 1.15),
         ('08', 'c', '식기 전에 먹어.', 1.05), ('09', 'p', '케이크인데?', 1.0)]
if __name__ == '__main__':
    from supertonic import TTS
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); t = TTS(auto_download=True); vs = dict(c=sys.argv[2] if len(sys.argv) > 2 else 'M2', p=sys.argv[3] if len(sys.argv) > 3 else 'F2')
    print(t.sample_rate, getattr(t, 'voice_style_names', None))
    for n, who, txt, sp in LINES:
        np.random.seed(3); w, d = t.synthesize(txt, voice_style=t.get_voice_style(voice_name=vs[who]), lang='ko', speed=sp*.92/PIT[who], total_steps=16); w = resample_poly(np.asarray(w).squeeze(), 100, round(100*PIT[who]))  # 높이 올려 작은 동물 목소리로
        on = np.where(np.abs(w) > .015)[0]; w = w[max(on[0]-400, 0):on[-1]+2500]; wavfile.write(f'{out}/{n}.wav', t.sample_rate, (w*32767/max(np.abs(w).max(), .01)*.9).astype('int16'))
        r = w[np.abs(w) > .02]; m = w-w.mean(); F = np.fft.rfft(m, 2*len(m)); ac = np.fft.irfft(np.abs(F)**2); lo, hi = t.sample_rate//450, t.sample_rate//70; f0 = t.sample_rate/(lo+ac[lo:hi].argmax()); print(n, who, round(len(w)/t.sample_rate, 2), '초, 높이', round(f0), txt)
