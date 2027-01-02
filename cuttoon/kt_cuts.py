# AI 컷툰 계정 · 카톡 컷 (12/18) — 그림은 AI, 카톡 화면은 AI 없이 직접 만듦(한글 깨짐 방지)
# python3 kt_cuts.py → node ../carousel/photo_story/style_samples/render.js $PWD/kt_cuts.html $PWD/kt_out
# 캐릭터 색: 준호 네이비 · 하린 코랄 · 태식 갈색 · 민재 회색 (설정은 characters.md)
import os
D = os.path.dirname(os.path.abspath(__file__))
FONT = "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=block'>"
COL = {'준호': '#2f3e63', '하린': '#e98a74', '태식': '#9a6b45', '민재': '#8a8f96'}
CSS = '''<style>
body{margin:0;background:#ddd}
section{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:10px;background:#b2c7d9;font-family:'Noto Sans KR'}
.hd{height:120px;background:#a9bfd1;display:flex;align-items:center;padding:0 40px;font:700 40px 'Noto Sans KR';color:#1d2630}
.hd i{font-style:normal;margin-right:24px;font-size:46px}
.hd em{font-style:normal;font-weight:400;color:#5b6b7b;margin-left:14px}
.box{position:absolute;left:50px;top:160px;background:#fff;border:5px solid #1d1d1d;padding:16px 34px;font:700 46px 'Noto Sans KR';color:#1d1d1d;box-shadow:8px 8px 0 #1d1d1d;z-index:2}
.list{position:absolute;left:0;right:0;top:310px;padding:0 44px;display:flex;flex-direction:column;gap:40px}
.row{display:flex;align-items:flex-start;gap:20px}
.row.me{justify-content:flex-end}
.av{width:104px;height:104px;border-radius:38px;flex:none;display:grid;place-items:center;font:700 44px 'Noto Sans KR';color:#fff}
.col{display:flex;flex-direction:column;gap:10px;max-width:760px}
.nm{font:500 34px 'Noto Sans KR';color:#3b4652}
.ln{display:flex;align-items:flex-end;gap:12px}
.row.me .ln{flex-direction:row-reverse}
.b{padding:24px 36px;border-radius:34px;font:500 50px/1.35 'Noto Sans KR';color:#191919;background:#fff;border-top-left-radius:6px;word-break:keep-all}
.row.me .b{background:#fee500;border-top-left-radius:30px;border-top-right-radius:6px}
.t{font:400 28px 'Noto Sans KR';color:#556270;white-space:nowrap;padding-bottom:6px}
.pics{display:flex;gap:12px}
.pic{width:230px;height:230px;border-radius:22px;background:#f4f1ec;position:relative;display:grid;place-items:center}
.pic b{position:absolute;left:12px;top:10px;font:900 34px 'Noto Sans KR';color:#2f3e63}
.in{position:absolute;left:0;right:0;bottom:0;height:130px;background:#fff;display:flex;align-items:center;padding:0 40px;gap:20px}
.in span{flex:1;height:70px;border-radius:35px;background:#f2f3f5;font:400 32px/70px 'Noto Sans KR';color:#9aa3ad;padding-left:30px}
.in b{width:70px;height:70px;border-radius:50%;background:#fee500}
.fx{position:absolute;font:900 84px 'Noto Sans KR';color:#1d1d1d;-webkit-text-stroke:2px #fff;paint-order:stroke}
</style>'''
# 선물 후보 3개 — 그림 없이 단순 도형(실제 상품·상표 없음)
GIFT = {
 1: "<svg width='120' height='130' viewBox='0 0 120 130'><rect x='42' y='8' width='36' height='22' rx='5' fill='#c9b79c'/><rect x='22' y='30' width='76' height='92' rx='18' fill='#e7d9f2' stroke='#b9a3cf' stroke-width='4'/></svg>",
 2: "<svg width='140' height='140' viewBox='0 0 140 140'><path d='M28 34 q42 34 84 0 l6 18 q-48 40 -96 0z' fill='#d9534f'/><path d='M84 56 l20 -6 l8 70 l-22 4z' fill='#c4423e'/><path d='M90 124 v10 M98 123 v10 M106 122 v10' stroke='#c4423e' stroke-width='4'/></svg>",
 3: "<svg width='130' height='130' viewBox='0 0 130 130'><path d='M30 120 V60 a14 14 0 0 1 28 0 V40 a10 10 0 0 1 20 0 v20 a10 10 0 0 1 20 0 v60z' fill='#7a8fb0'/><rect x='30' y='104' width='68' height='16' fill='#56688a'/></svg>",
}
def av(who):
    return f"<div class='av' style='background:{COL[who]}'>{who[0]}</div>"
def msg(who, me, body, tm, name=True):
    nm = f"<div class='nm'>{who}</div>" if (name and not me) else ''
    a = '' if me else av(who)
    return f"<div class='row{' me' if me else ''}'>{a}<div class='col'>{nm}<div class='ln'>{body}<div class='t'>{tm}</div></div></div></div>"
def b(t): return f"<div class='b'>{t}</div>"
def cut(head, sub, box, rows, extra='', typing='', ls=''):
    s = f"<em>{sub}</em>" if sub else ''
    bx = f"<div class='box'>{box}</div>" if box else ''
    return f"<section><div class='hd'><i>‹</i>{head}{s}</div>{bx}<div class='list' style='{ls}'>{''.join(rows)}</div>{extra}<div class='in'><span>{typing}</span><b></b></div></section>"
pics = "<div class='pics'>" + ''.join(f"<div class='pic'><b>{k}</b>{GIFT[k]}</div>" for k in (1, 2, 3)) + "</div>"

CUTS = [
 # 1편 컷1 — 하린 휴대폰 화면(하린 시점: 하린=노랑) · 그림 컷의 휴대폰 안에 넣거나 단독 컷으로
 ('ep1_cut1_phone', cut('준호', '', '', [
   msg('하린', True, b('오늘 7시 괜찮아?<br>그 파스타집 예약할까?<br>창가 자리 있으면 좋겠다!'), '오후 5:12'),
   msg('준호', False, b('ㅇㅇ'), '오후 5:31'),
 ], extra="<div class='fx' style='left:320px;top:900px'>…두 글자?</div>")),
 # 3편 컷2 — 3일 전 밤 11시 · 준호 휴대폰(준호=노랑)
 ('ep3_cut2', cut('남자들 단톡', '3', '3일 전, 밤 11시', [
   msg('준호', True, b('100일 선물 뭐 사냐'), '오후 11:02'),
   msg('태식', False, b('향수'), '오후 11:04'),
   msg('민재', False, b('향수 취향 타면 망함ㅋㅋ'), '오후 11:04'),
 ])),
 # 3편 컷3
 ('ep3_cut3', cut('남자들 단톡', '3', '', [
   msg('준호', True, b('목도리?'), '오후 11:21'),
   msg('민재', False, b('이미 있으면? 망함ㅋㅋ'), '오후 11:22'),
   msg('준호', True, b('아 왜 자꾸 겁줘'), '오후 11:22'),
   msg('태식', False, b('그건 아니지.<br>걔가 말했던 걸 찾아.'), '오후 11:30'),
 ])),
 # 3편 컷4 — 새벽 1시 투표
 ('ep3_cut4', cut('남자들 단톡', '3', '새벽 1시', [
   msg('준호', True, pics, '오전 1:04'),
   msg('준호', True, b('1 2 3 골라'), '오전 1:04'),
   msg('태식', False, b('2'), '오전 1:06'),
   msg('민재', False, b('3'), '오전 1:06'),
   msg('준호', True, b('…'), '오전 1:07'),
 ], ls='top:280px;gap:24px')),
 # 3편 컷5 — 준호가 찾아낸 두 달 전 대화(준호 휴대폰 · 하린 화면) · 그림 컷의 휴대폰 안에 넣는 용
 ('ep3_cut5_phone', cut('하린', '', '두 달 전 대화', [
   msg('하린', False, "<div class='pics'><div class='pic'>" + GIFT[3] + "</div></div>", '오후 3:40', name=False),
   msg('하린', False, b('이 장갑 예쁘다'), '오후 3:40', name=False),
   msg('준호', True, b('그렇네'), '오후 3:52'),
 ], extra="<div class='fx' style='right:60px;bottom:200px;color:#2f3e63'>찾았다.</div>")),
]
if __name__ == '__main__':
    open(os.path.join(D, 'kt_cuts.html'), 'w', encoding='utf-8').write('<html><head><meta charset=utf-8>' + FONT + CSS + '</head><body>' + ''.join(h for _, h in CUTS) + '</body></html>')
    print('ok', len(CUTS))
