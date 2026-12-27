"""캡컷에서 뽑은 전체 음성 2개(4초 간격)를 편·대사별로 잘라 voice 폴더로 저장.
사용법: python capcut_voice.py <뭉게.mp3> <먹구.mp3> <출력폴더>   그다음 VOICEDIR=<출력폴더>/voiceNN python assemble.py loveNN ..."""
import sys, os, subprocess, numpy as np
from scipy.io import wavfile
import story, couple
SR = 44100
def load(p, tempo=1, raw=None): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error']+(['-i', p] if raw is None else ['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-'])+['-af', f'atempo={tempo:.3f}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], input=None if raw is None else raw.astype('f').tobytes(), capture_output=True, check=True).stdout, 'f')
def main(P, C, out):
    for who, f in (('p', P), ('c', C)):
        x = load(f); top = np.abs(x).max()
        for i, (ep, n, say) in enumerate(story.all_lines(who)):
            w = x[max(int((i*4-.15)*SR), 0):int((i*4+3.8)*SR)]; on = np.where(np.abs(w) > .03*top)[0]
            if len(on) < 200: print('!! 소리 없음:', ep, n, say); continue
            w = w[max(on[0]-600, 0):on[-1]+2500]; T = couple.TALK[2] if ep == 2 else story.EP[ep]['talk']; k = [t[0] for t in T].index(n); room = (T[k+1][1]-T[k][1] if k+1 < len(T) else 2)-.05; want = max(T[k][2]*1.12, .3)
            tempo = min(max(len(w)/SR/min(want, room), 1), 1.45); w = load(None, tempo, w) if tempo > 1.02 else w; d = f'{out}/voice{ep:02d}'; os.makedirs(d, exist_ok=True)
            wavfile.write(f'{d}/{n}.wav', SR, (w/np.abs(w).max()*.9*32767).astype('int16')); print(ep, n, f'{len(w)/SR:.2f}초', f'x{tempo:.2f}', '!! 다음 대사와 겹침' if len(w)/SR > room+.05 else '', say)
if __name__ == '__main__': main(*sys.argv[1:4])
