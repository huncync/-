# 목소리 길이에 맞춰 장면 시간 다시 짜기 → warp.json (영상 시간 ↔ 애니메이션 시간) + narration.wav
import json, subprocess
TEMPO = 1.08
d = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
D = [d(f'voice/t_l{i:02d}.wav') / TEMPO for i in range(13)]
# (애니 시작, 애니 끝, 줄 번호, 목소리 시작 오프셋, 방식) 방식: ('hold', 멈출 지점) · ('fit', 최소 배율) · ('stretch',) · ('keep',)
S = [(0, 3.6, 0, .7, ('keep',)), (3.6, 6.6, 1, .15, ('hold', 5.4)), (6.6, 9.55, 2, .1, ('stretch',)), (9.55, 11.0, 3, .15, ('hold', 10.3)),
     (11.0, 14.5, 4, 1.4, ('fit', .75)), (14.5, 19.0, 5, .1, ('hold', 18.0)), (19.0, 22.45, 6, .2, ('keep',)), (22.45, 23.7, 7, .15, ('hold', 23.05)),
     (23.7, 27.6, 8, .1, ('keep',)), (27.6, 31.6, 9, .1, ('hold', 30.8)), (31.6, 36.2, 10, .1, ('fit', .8)), (36.2, 40.2, 11, .1, ('fit', .8)), (40.2, 43.0, 12, .15, ('hold', 42.0))]
P = []; v = 0.0; VO = []
for a, b, l, o, m in S:
    L = b - a; need = o + D[l] + .25
    if m[0] == 'hold' and need > L:
        h = m[1]; E = need - L
        P += [[v, v + (h - a), a, h], [v + (h - a), v + (h - a) + E, h, h], [v + (h - a) + E, v + need, h, b]]
        VO.append((l, v + o)); v += need
    elif m[0] in ('stretch', 'fit') and need != L and (m[0] == 'stretch' and need > L or m[0] == 'fit'):
        f = need / L if m[0] == 'stretch' else max(m[1], min(1, need / L)); nl = L * f
        P.append([v, v + nl, a, b]); VO.append((l, v + o * f)); v += nl
    else:
        P.append([v, v + L, a, b]); VO.append((l, v + o)); v += L
json.dump({'TV': round(v, 3), 'P': P}, open('warp.json', 'w'))
# 목소리 트랙: 줄마다 속도 1.08 · 위치에 놓고 합치기 · 소리 크기 맞추기
inp = []; flt = []
for k, (l, t) in enumerate(VO):
    inp += ['-i', f'voice/t_l{l:02d}.wav']
    flt.append(f'[{k}:a]atempo={TEMPO},highpass=f=80,adelay={int(t*1000)}:all=1[a{k}]')
flt.append(''.join(f'[a{k}]' for k in range(len(VO))) + f'amix=inputs={len(VO)}:normalize=0,apad,atrim=0:{v:.3f},loudnorm=I=-16:TP=-1.5:LRA=11[out]')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + inp + ['-filter_complex', ';'.join(flt), '-map', '[out]', '-ar', '48000', 'narration.wav'], check=True)
print('video', round(v, 2), 's')
for l, t in VO: print(f'  줄 {l:2d} @ {t:6.2f}s  길이 {D[l]:.2f}')
