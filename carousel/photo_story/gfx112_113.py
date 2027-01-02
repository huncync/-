# #112 · #113 그래픽 6장씩 (12/23) — 카톡 화면(그가 한 말 · 남자들 단톡) + 필름 무드(숫자 · 정리) · gfx67_70b.py와 같은 방식
# python3 gfx83_90.py → node style_samples/render.js gfx83_90.html gfx83_90_out → 아래 __main__이 p76g ~ p80g로 복사(--copy)
import os, sys, json, shutil, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('mk', os.path.join(D, 'style_samples', 'make.py'))
mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
kt, film = mk.kt, mk.film
H, M = 'him', 'me'
G = [
 (112, 2, film('1', '', 'READ')),
 (112, 4, kt('그 사람', [(M, '이번 주말에 얘기 좀 하자', '오후 8:10'), (M, '우리 요즘 좀 그런 것 같아서', '오후 8:11')])),
 (112, 6, kt('그 사람', [(M, '뭐 해?', '오후 7:20'), (M, '바빠?', '오후 7:48'), (M, '왜 읽고 답이 없어?', '오후 8:15')])),
 (112, 8, kt('남자들 단톡 (4)', [(H, '읽고 답을 까먹었는데', '오전 12:10'), (H, '지금 보내면 더 이상하지?', '오전 12:10')])),
 (112, 10, kt('그 사람', [(M, '답은 천천히 해도 돼', '오후 9:30'), (M, '나는 오늘 하루 잘 보냈어', '오후 9:30'), (H, '미안 어제 정신이 없었어', '오후 10:05')])),
 (112, 12, film('?', '', 'NO REPLY')),
 (113, 2, film('4', '', 'WHEN WE FIGHT')),
 (113, 4, kt('그 사람', [(H, '나 지금 화난 건 맞는데', '오후 10:40'), (H, '너랑 헤어질 생각은 없어', '오후 10:40')])),
 (113, 6, kt('그 사람', [(H, '지금은 말이 곱게 안 나와', '오후 9:15'), (H, '한 시간만. 이따 내가 전화할게', '오후 9:15')])),
 (113, 8, kt('남자들 단톡 (4)', [(H, '싸웠는데, 걔 욕은 못 하겠더라', '오전 12:35'), (H, '내가 고른 사람이잖아', '오전 12:35')])),
 (113, 10, kt('그 사람', [(M, '아까 전화한다고 말해 줘서', '오후 11:20'), (M, '덜 불안했어', '오후 11:20'), (H, '다음에도 말하고 쉴게', '오후 11:24')])),
 (113, 12, film('!', '', 'THE LINE')),
]
if __name__ == '__main__':
    if '--copy' in sys.argv:
        order = json.load(open(os.path.join(D, 'gfx112_113.json')))
        for k, (n, s) in enumerate(order, 1):
            os.makedirs(os.path.join(D, f'p{n}g'), exist_ok=True)
            shutil.copy(os.path.join(D, f'gfx112_113_out/{k:02d}.png'), os.path.join(D, f'p{n}g/{s:02d}.png'))
        print('copied', len(order)); sys.exit()
    html = mk.BASE.replace('<head>', '<head>' + mk.FONT, 1) if '<head>' in mk.BASE else mk.FONT + mk.BASE
    open(os.path.join(D, 'gfx112_113.html'), 'w', encoding='utf-8').write(html + mk.CSS + ''.join(g for _, _, g in G) + '</body></html>')
    json.dump([[n, s] for n, s, _ in G], open(os.path.join(D, 'gfx112_113.json'), 'w'))
    print('ok', len(G))
