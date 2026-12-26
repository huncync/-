# 에세이형 캐러셀 틀 (12/21 · 지훈님 요청: 실제 있었던 일은 나중에 채움 · 지금은 빈칸 틀)
# 장 역할 = ESSAY.md · 맨 위 알약(S) 상자는 틀 표시라 실제 글에서는 빼요
# python3 essay_tpl.py → node render66.js cessay_tpl → ../cessay_tpl_slide_NN.png
from PIL import Image, ImageOps
import os
from psgen import build, EBOOK2

def tag(t): return ('S', t, 4.5, 6)

# (사진, 상자들) · 얼굴 5장(1 · 4 · 7 · 11 · 12) + 일상 7장
C = [
 ('p73n/src_01', [tag('틀 1 · 표지'), ('W', '남자가 ○○할 때,', 60, 6), ('G', '불안하시죠?', 68, 6), ('g', '저도 그랬습니다.', 80, 'r')]),
 ('p87n/src_01', [tag('틀 2 · 내 장면 (실제 있었던 일 1개)'), ('w', '제가 ○○했을 때,', 56, 6), ('w', '○○○○○○○○.', 64, 'r'), ('k', '(그때 제 속마음 한 줄)', 74, 6)]),
 ('p64n/src_04', [tag('틀 3 · 1:1 분석에서 자주 듣는 말'), ('w', '1:1 분석을 하다 보면,', 56, 6), ('q', '"여자분들이 가장 많이 하는 말"', 66, 'r')]),
 ('p61n/src_01', [tag('틀 4 · 흔한 해석'), ('w', '보통은 이렇게 생각합니다.', 58, 6), ('g', '"○○○ 때문이구나."', 67, 'r')]),
 ('p64n/src_06', [tag('틀 5 · 문장을 반쯤 열어 두기'), ('w', '그런데 남자 쪽에서 보면,', 58, 6), ('k', '(다음 장을 넘겨야 끝나는 문장)', 68, 'r')]),
 ('p65n/src_02', [tag('틀 6 · 남자 입장 번역 (내 계정의 핵심)'), ('g', '진짜 이유는 ○○○입니다.', 56, 6), ('w', '남자는 ○○할 때, ○○합니다.', 66, 'r')]),
 ('p72n/src_01', [tag('틀 7 · 뒤집기'), ('w', '사실 저도 그랬습니다.', 60, 6), ('k', '(제가 틀렸던 것 · 실제 있었던 일)', 70, 'r')]),
 ('p65n/src_04', [tag('틀 8 · 그때 깨달은 것'), ('w', '그때 알았습니다.', 58, 6), ('g', '○○○○○○○○.', 67, 'r')]),
 ('p65n/src_05', [tag('틀 9 · 그래서 지금은'), ('w', '그래서 지금은', 58, 6), ('w', '○○할 때, ○○합니다.', 66, 'r')]),
 ('p64n/src_02', [tag('틀 10 · 당신이 해 볼 한 마디'), ('w', '그러니 당신도', 58, 6), ('q', '"보낼 한 마디"', 67, 'r')]),
 ('p96n/src_01', [tag('틀 11 · 핵심 한 장 (반전)'), ('w', '핵심 한 줄.', 60, 6), ('g', '다른 장 없이도 이해되는 문장.', 69, 'r')]),
 ('p101n/src_01', [tag('틀 12 · 마지막 장 · 팔지 않고 한 문장'), ('w', '마지막에 남기는 한 문장.', 62, 6), ('k', '박지훈', 72, 'r'), EBOOK2]),
]

if __name__ == '__main__':
    os.makedirs('pessay', exist_ok=True)
    sl = []
    for i, (src, boxes) in enumerate(C, 1):
        im = ImageOps.fit(ImageOps.exif_transpose(Image.open(src + '.jpg')).convert('RGB'), (1080, 1350), Image.LANCZOS, centering=(0.5, 0.35))
        im.save(f'pessay/{i:02d}.jpg', quality=88)  # EXIF 빠짐
        sl.append(({'src': f'pessay/{i:02d}.jpg', 'style': 'inset:0;width:100%;height:100%;object-fit:cover'}, '', boxes))
    h = build(sl, no='essay', accent='yellow', point=11, formal=True).replace('남자들끼리 하는 말 #essay', '에세이형 틀')
    open('cessay_tpl.html', 'w', encoding='utf-8').write(h)
    print('ok')
