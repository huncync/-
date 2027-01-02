# 3편 「"별거 아니야"의 3시간」 7컷
# 그림: raw/key.png(카페, 선물 상자) 1장 → 1컷 전체 · 6컷 하린 확대 · 7컷 장갑 확대.
# 2~4컷 = ../kt_out 카톡 컷, 5컷 = 그림 없이 직접 그린 새벽 휴대폰 화면(카톡 컷 5번).
# python3 compose.py → node ../../carousel/photo_story/style_samples/render.js $PWD/ep3.html $PWD/out
import os, sys, shutil
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(D))
from common import prep, sec, box, dots, write  # noqa: E402

T = 7
c1 = prep(D, 'raw/key.png', 'c1', top=0)
c6 = prep(D, 'raw/key.png', 'c6', (.45, .25, 1, .938))
c7 = prep(D, 'raw/key.png', 'c7', (.285, .469, .735, .894))
os.makedirs(os.path.join(D, 'bg'), exist_ok=True)
for k in ('ep3_cut2', 'ep3_cut3', 'ep3_cut4', 'ep3_cut5_phone'):
    shutil.copy(os.path.join(D, '..', 'kt_out', k + '.png'), os.path.join(D, 'bg', k + '.png'))

CUTS = [
 sec(1, T, "<div class='title'>“별거 아니야”의<br>3시간</div>"
        + box('sp', 640, 300, '와… 고마워!', extra='--tx:200px')
        + box('sp', 110, 268, '별거 아니야ㅎ', extra='font-size:40px;padding:16px 30px;--tx:90px'), c1),
 sec(2, T, '', 'bg/ep3_cut2.png', ai=False, ident=False),
 sec(3, T, '', 'bg/ep3_cut3.png', ai=False, ident=False),
 sec(4, T, '', 'bg/ep3_cut4.png', ai=False, ident=False),
 sec(5, T, "<div class='dark'></div><div class='phone'><img src='bg/ep3_cut5_phone.png'></div><div class='blanket'></div>"
        + box('nar', 40, 60, '새벽 2시 47분')
        + box('th', 420, 150, '분명 뭐<br>예쁘다고 했는데…', w=480)
        + "<div class='fx' style='left:60px;top:1110px;color:#fff;-webkit-text-stroke:10px #1d1d1d;font-size:70px'>스크롤 스크롤…</div>", ai=False),
 sec(6, T, box('sp', 60, 50, '이거 내가<br>말했던 거잖아!', extra='--tx:330px')
        + box('sp', 40, 980, '그냥 생각나서ㅎ', extra='--tx:40px;--tr:45deg')
        + box('th', 560, 1080, '(3시간 47분)', extra='font-size:34px;padding:14px 26px'), c6),
 sec(7, T, "<div class='sum'><b>남자의 <em>“별거 아니야”</em>는<br>‘고민 많이 했어’일 때가 많습니다.</b>"
        "<p>이럴 땐 “어떻게 기억했어?” 한마디면 됩니다.</p><div class='go'>남자 말의 뜻 더 보기 → @mszexc</div></div>", c7),
]
if __name__ == '__main__':
    write(D, 'ep3.html', CUTS)
