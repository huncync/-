# #96 ~ #100 그래픽 6장씩 (12/12) — 카톡 화면(그가 한 말 · 남자들 단톡) + 필름 무드(숫자 · 정리) · gfx67_70b.py와 같은 방식
# python3 gfx83_90.py → node style_samples/render.js gfx83_90.html gfx83_90_out → 아래 __main__이 p76g ~ p80g로 복사(--copy)
import os, sys, json, shutil, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('mk', os.path.join(D, 'style_samples', 'make.py'))
mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
kt, film = mk.kt, mk.film
H, M = 'him', 'me'
G = [
 (96, 2, film('3', '', 'WRONG TIMING')),
 (96, 4, kt('그 사람', [(M, '어디야?', '오후 11:48'), (M, '누구랑 있어?', '오후 11:52')])),
 (96, 6, kt('그 사람', [(M, '바빠?', '오후 2:10'), (M, '답장 좀 해 줘', '오후 3:40')])),
 (96, 8, kt('남자들 단톡 (4)', [(H, '걔가 더 보낼수록', '오전 12:30'), (H, '나는 뭐라고 할지 더 모르겠어', '오전 12:30')])),
 (96, 10, kt('그 사람', [(M, '생각나서 연락했어', '오후 8:30'), (M, '답은 편할 때 해', '오후 8:30')])),
 (96, 12, film('1', '', 'ONE MESSAGE')),
 (97, 2, film('3', '', 'LAST WORDS')),
 (97, 4, kt('그 사람', [(H, '너는 좋은 사람이야', '오후 11:02')])),
 (97, 6, kt('그 사람', [(H, '내가 부족해서 그래', '오후 11:04')])),
 (97, 8, kt('남자들 단톡 (4)', [(H, '길게 말하면 더 아플 것 같아서', '오전 1:20'), (H, '그냥 잘 지내라고 했어', '오전 1:20')])),
 (97, 10, kt('그 사람', [(H, '잘 지내', '오후 11:06'), (M, '알겠어. 그동안 고마웠어.', '오후 11:15')])),
 (97, 12, film('!', '', 'NOT THE SAME')),
 (98, 2, film('?', '', 'TOO GOOD')),
 (98, 4, kt('그 사람', [(H, '보고 싶다', '오후 10:12'), (H, '이번 주 토요일 시간 돼?', '오후 10:12')])),
 (98, 6, kt('그 사람', [(H, '요즘 돈이 좀 빠듯해서', '오후 9:40'), (H, '자주는 못 갈 것 같아. 미리 말해 두려고', '오후 9:41')])),
 (98, 8, kt('남자들 단톡 (4)', [(H, '처음엔 누구나 잘해', '오전 12:44'), (H, '귀찮아질 때 나오는 게 진짜지', '오전 12:44')])),
 (98, 10, film('1st', '', 'AFTER THE FIRST NO')),
 (98, 12, kt('그 사람', [(M, '보고 싶다고만 하지 말고', '오후 10:20'), (M, '언제 볼지 같이 정하자', '오후 10:20'), (H, '토요일 어때? 7시', '오후 10:22')])),
 (99, 2, film('3', '', 'YOUR PEOPLE')),
 (99, 4, kt('그 사람', [(M, '오늘 친구가 그러는데', '오후 9:20'), (H, '응', '오후 9:41')])),
 (99, 6, kt('그 사람', [(H, '그날 좀 피곤할 것 같아', '오후 7:05'), (H, '너 혼자 다녀와', '오후 7:05')])),
 (99, 8, kt('남자들 단톡 (4)', [(H, '걔 친구들 만나는 게', '오전 12:15'), (H, '요즘은 좀 숙제 같아', '오전 12:15')])),
 (99, 10, film('3', '', 'SIGNS')),
 (99, 12, kt('그 사람', [(M, '요즘 마음이 좀 멀어진 것 같아', '오후 9:10'), (M, '내가 느낀 게 맞는지 듣고 싶어', '오후 9:10')])),
 (100, 2, film('0', '', 'NO REPLY YET')),
 (100, 4, kt('그 사람', [(M, '결과 나오면 말해 줘', '오후 6:30'), (M, '안 물어볼게', '오후 6:30'), (H, '고마워', '오후 6:52')])),
 (100, 6, film('1', '', 'ONLY YOU')),
 (100, 8, kt('남자들 단톡 (4)', [(H, '도와주겠다는 게 고마운데', '오전 1:02'), (H, '그게 더 비참하더라', '오전 1:02')])),
 (100, 10, film('?', '', 'NOT NOW')),
 (100, 12, kt('그 사람', [(M, '오늘은 그 얘기 말고', '오후 5:40'), (M, '그냥 산책하자', '오후 5:40'), (H, '좋아', '오후 5:41')])),
]
if __name__ == '__main__':
    if '--copy' in sys.argv:
        order = json.load(open(os.path.join(D, 'gfx96_100.json')))
        for k, (n, s) in enumerate(order, 1):
            os.makedirs(os.path.join(D, f'p{n}g'), exist_ok=True)
            shutil.copy(os.path.join(D, f'gfx96_100_out/{k:02d}.png'), os.path.join(D, f'p{n}g/{s:02d}.png'))
        print('copied', len(order)); sys.exit()
    html = mk.BASE.replace('<head>', '<head>' + mk.FONT, 1) if '<head>' in mk.BASE else mk.FONT + mk.BASE
    open(os.path.join(D, 'gfx96_100.html'), 'w', encoding='utf-8').write(html + mk.CSS + ''.join(g for _, _, g in G) + '</body></html>')
    json.dump([[n, s] for n, s, _ in G], open(os.path.join(D, 'gfx96_100.json'), 'w'))
    print('ok', len(G))
