# #91 ~ #95 그래픽 6장씩 (12/7) — 카톡 화면(그가 한 말 · 남자들 단톡) + 필름 무드(숫자 · 정리) · gfx67_70b.py와 같은 방식
# python3 gfx83_90.py → node style_samples/render.js gfx83_90.html gfx83_90_out → 아래 __main__이 p76g ~ p80g로 복사(--copy)
import os, sys, json, shutil, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('mk', os.path.join(D, 'style_samples', 'make.py'))
mk = importlib.util.module_from_spec(spec); spec.loader.exec_module(mk)
kt, film = mk.kt, mk.film
H, M = 'him', 'me'
G = [
 (91, 2, film('3', '', 'DAYS OF SILENCE')),
 (91, 4, film('…', '', 'COOLING DOWN')),
 (91, 6, kt('그 사람', [(M, '너는 내가 연락 안 해도', '오후 11:20'), (M, '아무렇지 않구나', '오후 11:20')])),
 (91, 8, kt('남자들 단톡 (4)', [(H, '먼저 연락하고 싶은데', '오전 1:10'), (H, '뭐라고 해야 할지 모르겠어', '오전 1:10')])),
 (91, 10, kt('그 사람', [(M, '생각 좀 했어', '오후 9:30'), (M, '너 괜찮아지면, 그때 얘기하자', '오후 9:30')])),
 (91, 12, film('7', '', 'NOT COOLING')),
 (92, 2, film('22:00', '', 'SAME TIME')),
 (92, 4, kt('그 사람', [(H, '10시다', '오후 10:00'), (H, '전화할게', '오후 10:00')])),
 (92, 6, film('1', '', 'ONE PHOTO A DAY')),
 (92, 8, kt('남자들 단톡 (4)', [(H, '멀리 있으니까', '오전 12:40'), (H, '걔 힘든 얘기 들으면 내가 더 무력해져', '오전 12:41')])),
 (92, 10, kt('그 사람', [(M, '오늘 먼 길 와 줘서 고마워', '오후 8:15'), (M, '조심히 들어가', '오후 8:15')])),
 (92, 12, film('4', '', 'WAYS TO STAY')),
 (93, 2, film('?', '', 'WHAT DID I DO')),
 (93, 4, kt('그 사람', [(M, '너는 맨날 그래', '오후 10:12'), (H, '내가 언제 맨날 그랬는데?', '오후 10:13')])),
 (93, 6, kt('그 사람', [(M, '어제 그 일 있잖아', '오후 9:02'), (M, '그때 나 좀 서운했어', '오후 9:02')])),
 (93, 8, kt('남자들 단톡 (4)', [(H, '뭘 원하는지 말해 주면', '오전 12:52'), (H, '그냥 하면 되는데', '오전 12:52')])),
 (93, 10, kt('그 사람', [(H, '몰랐어', '오후 9:05'), (H, '말해 줘서 고마워', '오후 9:05')])),
 (93, 12, film('3', '', 'SAME AGAIN')),
 (94, 2, film('1', '', 'UNREAD')),
 (94, 4, kt('그 사람', [(M, '?', '오후 3:12'), (M, '??', '오후 3:20'), (M, '왜 답 없어', '오후 3:21')])),
 (94, 6, kt('그 사람', [(M, '오늘 연락 세 번밖에 안 했네', '오후 11:40')])),
 (94, 8, kt('남자들 단톡 (4)', [(H, '연락이 싫은 게 아니라', '오전 1:05'), (H, '연락할 때마다 검사받는 게 싫어', '오전 1:05')])),
 (94, 10, film('3+', '', 'HOMEWORK')),
 (94, 12, film('!', '', 'EXCEPTION')),
 (95, 2, film('1+1', '', 'LIVING TOGETHER')),
 (95, 4, film('₩', '', 'RENT & BILLS')),
 (95, 6, film('1', '', 'MY TIME')),
 (95, 8, kt('남자들 단톡 (4)', [(H, '같이 사는 건 좋은데', '오전 12:18'), (H, '싸우는 이유가 다 사소한 거래', '오전 12:18')])),
 (95, 10, film('?', '', 'WHAT IF')),
 (95, 12, kt('그 사람', [(M, '설레는 거 다 하고', '오후 9:40'), (M, '돈이랑 집 얘기도 하루 날 잡자', '오후 9:40'), (H, '좋아 나도 그 얘기 하고 싶었어', '오후 9:42')])),
]
if __name__ == '__main__':
    if '--copy' in sys.argv:
        order = json.load(open(os.path.join(D, 'gfx91_95.json')))
        for k, (n, s) in enumerate(order, 1):
            os.makedirs(os.path.join(D, f'p{n}g'), exist_ok=True)
            shutil.copy(os.path.join(D, f'gfx91_95_out/{k:02d}.png'), os.path.join(D, f'p{n}g/{s:02d}.png'))
        print('copied', len(order)); sys.exit()
    html = mk.BASE.replace('<head>', '<head>' + mk.FONT, 1) if '<head>' in mk.BASE else mk.FONT + mk.BASE
    open(os.path.join(D, 'gfx91_95.html'), 'w', encoding='utf-8').write(html + mk.CSS + ''.join(g for _, _, g in G) + '</body></html>')
    json.dump([[n, s] for n, s, _ in G], open(os.path.join(D, 'gfx91_95.json'), 'w'))
    print('ok', len(G))
