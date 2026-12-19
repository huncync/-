# #82 그래픽 6장 (11/29 · 첫 만남 진심 구별) — 카톡 화면(그가 한 말 · 남자들 단톡) + 필름 무드(숫자 · 정리) · gfx67_70b.py와 같은 방식
# python3 gfx82.py → node style_samples/render.js gfx82.html gfx82_out → 아래 __main__이 p76g ~ p80g로 복사(--copy)
import os, sys, json, shutil, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('mk', os.path.join(D, 'style_samples', 'make.py'))
mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
kt, film = mk.kt, mk.film
H, M = 'him', 'me'
G = [
 (82, 2, film('1st', '', 'FIRST DATE')),
 (82, 4, film('“ ”', '', 'NO RATING')),
 (82, 6, kt('그 사람', [(H, '막차 시간 괜찮아요?', '오후 10:41'), (H, '들어가면 연락 줘요', '오후 10:42')])),
 (82, 8, kt('남자들 단톡 (4)', [(H, '몇 명 만났는지는', '오전 1:10'), (H, '그냥 혼자 알고 있는 거지', '오전 1:10')])),
 (82, 10, film('…', '', 'HESITATION')),
 (82, 12, kt('그 사람', [(M, '오늘 즐거웠어요', '오후 10:20'), (M, '여기서 들어갈게요', '오후 10:20')])),
]
if __name__ == '__main__':
    if '--copy' in sys.argv:
        order = json.load(open(os.path.join(D, 'gfx82.json')))
        for k, (n, s) in enumerate(order, 1):
            os.makedirs(os.path.join(D, f'p{n}g'), exist_ok=True)
            shutil.copy(os.path.join(D, f'gfx82_out/{k:02d}.png'), os.path.join(D, f'p{n}g/{s:02d}.png'))
        print('copied', len(order)); sys.exit()
    html = mk.BASE.replace('<head>', '<head>' + mk.FONT, 1) if '<head>' in mk.BASE else mk.FONT + mk.BASE
    open(os.path.join(D, 'gfx82.html'), 'w', encoding='utf-8').write(html + mk.CSS + ''.join(g for _, _, g in G) + '</body></html>')
    json.dump([[n, s] for n, s, _ in G], open(os.path.join(D, 'gfx82.json'), 'w'))
    print('ok', len(G))
