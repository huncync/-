# 2편 「"아무거나"를 고르는 남자」 6컷
# 그림: raw/c1.png(거리 투샷), raw/c6.png(칼국숫집 앞). 2·5컷은 c1 확대, 3·4컷은 그림 없이 직접 그린 그래픽.
# python3 compose.py → node ../../carousel/photo_story/style_samples/render.js $PWD/ep2.html $PWD/out
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(D))
from common import prep, sec, box, dots, write  # noqa: E402

T = 6
c1 = prep(D, 'raw/c1.png', 'c1', (0, .07, 1, 1), top=.6)
c2 = prep(D, 'raw/c1.png', 'c2', (.15, .12, .85, .995), top=0)
c5 = prep(D, 'raw/c1.png', 'c5', (.40, .13, .86, .705), top=0)
c6 = prep(D, 'raw/c6.png', 'c6', top=.15)
face = prep(D, 'raw/c1.png', 'face', (.55, .215, .70, .335))  # 준호 얼굴(회의실 아바타용)

def mini(x, y, tag, line, w=300):
    return (f"<div class='mini' style='left:{x}px;top:{y}px'><div class='face' style=\"background-image:url('{face}')\"></div>"
            f"<div class='tag'>{tag}</div></div>")

CUTS = [
 sec(1, T, "<div class='title' style='top:44px;color:#fff;-webkit-text-stroke:12px #1d1d1d'>“아무거나”의<br>속사정</div>"
        + box('sp', 70, 330, '뭐 먹을래?', extra='--tx:170px')
        + box('sp', 660, 100, '아무거나.', extra='--tx:60px;--tr:135deg'), c1),
 sec(2, T, box('sp', 40, 60, '그럼 마라탕?', extra='--tx:200px')
        + box('sp', 790, 190, '어…<br>좋지.', extra='--tx:40px;--tr:135deg')
        + box('nar', 640, 1040, '(웃는 얼굴 그대로 1초 정지)', extra='font-size:32px;padding:10px 22px;left:auto;right:30px'), c2),
 sec(3, T, "<div class='room'></div>"
        + box('nar', 40, 50, '준호 머릿속 회의실')
        + mini(70, 240, '준호 A', '') + mini(415, 240, '준호 B', '') + mini(760, 240, '준호 C', '')
        + box('sp up', 40, 600, '마라탕<br>어제 점심에<br>먹음.', w=300, extra='font-size:40px;padding:22px 16px;--tx:135px')
        + box('sp up', 390, 600, '근데 싫다 하면<br>까다로워<br>보임.', w=300, extra='font-size:40px;padding:22px 16px;--tx:135px')
        + box('sp up', 740, 600, '우리가<br>“아무거나”라고<br>했잖아!!', w=300, extra='font-size:40px;padding:22px 16px;--tx:135px')
        + "<div class='fx' style='left:0;right:0;text-align:center;top:960px;font-size:76px'>비상 회의 중…</div>"
        ),
 sec(4, T, "<div class='room'></div>" + box('nar', 40, 50, '회의 결과')
        + "<div class='wb'><h3>오늘 저녁 후보</h3>"
          "<div class='row'><span class='x'>마라탕</span><small>← 어제 점심에 먹음</small></div>"
          "<div class='row'><span class='x'>고기</span><small>← 그녀 오늘 흰 니트</small></div>"
          "<div class='row'><span class='x'>초밥</span><small>← 그녀 지난주에 먹음</small></div>"
          "<div class='left'><small>남은 것</small>지난달 그녀가 가고 싶다던<br>칼국숫집</div></div>", ai=False),
 sec(5, T, box('sp up', 300, 700, '근데… 너 지난달에<br>칼국수 가고 싶다 했잖아.<br>거기 갈래?', w=620, extra='--tx:200px')
        + box('sp', 40, 60, '그걸 기억해?', extra='--tx:40px;--tr:45deg'), c5),
 sec(6, T, "<div style='position:absolute;left:220px;width:480px;top:62px;text-align:center;font:900 76px Noto Sans KR;color:#4a2d18;letter-spacing:8px'>칼국수</div><div class='sum' style='padding:28px 36px'><b>남자의 <em>“아무거나”</em>는<br>‘네가 좋은 걸로’일 때가 많습니다.</b>"
        "<p>대신 이렇게 물어보십시오.<br>“둘 중에 골라 줘. 마라탕, 칼국수.”</p><div class='go'>남자 말의 뜻 더 보기 → @mszexc</div></div>", c6),
]
if __name__ == '__main__':
    write(D, 'ep2.html', CUTS)
