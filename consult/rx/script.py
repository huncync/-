# 플랜 B 「보낼 말 대본」 (12/21 · 처방전과 다른 짧은 디자인 · 3~4쪽) — python3 script.py <내용.txt> <출력.html> → node pdf.js <출력.html> <출력.pdf> <이름> '보낼 말 대본'
# 내용 파일 (손님 개인정보 → 저장소 밖 .work/rx/):
#   #patient 이름 / #date 발행일 / #no 번호 / #plan 상품 / #tight 1 (상황이 많을 때: 제목 옆에 말풍선을 붙여 4쪽 안에 넣기)
#   #kick 위쪽 영어 한 줄 / #title 큰 제목 (안 적으면 'PLAN B · SCRIPT' / '보낼 말 대본')
#   !한 줄 결론 (여러 줄 가능) · ## 섹션 제목|ENGLISH · | 날짜 | 할 것 (표 줄)
#   cal: 2026-12-31 14 | 12/31=만나는 날 | 1/6=1차 점검 (날마다 표시하는 달력)
#   @ 상황 제목 · > 보낼 말(말풍선 · "> 라벨 :: 말"이면 앞에 라벨) · 근거: / 이유: / 논리: · + 덧붙임 · - 목록 · 그 밖 줄은 문단
import html, re, sys
e = html.escape

def q(s):
    s = e(s)
    return re.sub(r'&quot;(.+?)&quot;', r'<b class="qt">“\1”</b>', s)

def cal(s):  # cal: 2026-12-31 14 | 12/31=만나는 날 | 1/6=1차 점검 → 날마다 표시하는 달력
    import datetime as d
    head, *notes = [x.strip() for x in s.split('|')]
    a, n = head.split(); a = d.date.fromisoformat(a); nt = dict(x.split('=', 1) for x in notes)
    out = []
    for i in range(int(n)):
        t = a + d.timedelta(i); k = f'{t.month}/{t.day}'
        out.append(f'<div class="cd{" on" if k in nt else ""}"><b>{k}</b><i>{"월화수목금토일"[t.weekday()]}</i><u>{e(nt.get(k, ""))}</u></div>')
    return '<div class="cal">' + ''.join(out) + '</div>'

def build(path):
    meta, out, card, lst = {}, [], None, None
    concl = []
    def close_card():
        nonlocal card
        if card is not None:
            out.append('<div class="card">' + ''.join(card) + '</div>'); card = None
    def close_list():
        nonlocal lst
        if lst is not None:
            (card if card is not None else out).append('<ul class="ls">' + ''.join(lst) + '</ul>'); lst = None
    table = None
    def close_table():
        nonlocal table
        if table is not None:
            out.append('<table class="tl">' + ''.join(table) + '</table>'); table = None
    for raw in open(path, encoding='utf-8').read().split('\n'):
        l = raw.rstrip()
        if not l.strip(): continue
        if l.startswith('#') and not l.startswith('##'):
            k, _, v = l[1:].partition(' '); meta[k] = v; continue
        if l.startswith('!'): concl.append(l[1:].strip()); continue
        if not l.startswith('- '): close_list()
        if not l.startswith('|'): close_table()
        if l.startswith('## '):
            close_card(); t, _, en = l[3:].partition('|')
            out.append(f'<h2 class="sh"><span class="en">{e(en.strip())}</span>{e(t.strip())}</h2>'); continue
        if l.startswith('|'):
            cells = [c.strip() for c in l.strip('|').split('|')]
            table = table or []
            table.append('<tr>' + ''.join(f'<td>{q(c)}</td>' for c in cells) + '</tr>'); continue
        if l.startswith('@ '):
            close_card(); card = [f'<div class="ct">{q(l[2:].strip())}</div>']; continue
        tgt = card if card is not None else out
        if l.startswith('> '):
            t = l[2:].strip(); lab = ''
            if ' :: ' in t: lab, t = t.split(' :: ', 1); lab = f'<span class="bl">{e(lab)}</span>'
            tgt.append(f'<div class="say">{lab}<div class="bub">{e(t)}</div></div>'); continue
        m = re.match(r'^(근거|이유|논리):\s*(.+)', l)
        if m:
            tgt.append(f'<div class="why"><span class="k k{"근이논".index(m.group(1)[0])}">{m.group(1)}</span><p>{q(m.group(2))}</p></div>'); continue
        if l.startswith('+ '): tgt.append(f'<div class="tip">{q(l[2:])}</div>'); continue
        if l.startswith('- '):
            lst = lst or []; lst.append(f'<li>{q(l[2:])}</li>'); continue
        if l.startswith('cal:'): close_card(); out.append(cal(l[4:])); continue
        if l.startswith('quote:'): close_card(); out.append(f'<div class="end">{q(l[6:].strip())}</div>'); continue
        tgt.append(f'<p class="pp">{q(l)}</p>')
    close_list(); close_table(); close_card()
    head = f'''<header class="hd"><div class="top"><span>히즈모션 · 1:1 남자 심리 분석</span><span>No. {e(meta.get('no', ''))}</span></div>
<div class="row"><div><div class="kick">{e(meta.get('kick', 'PLAN B · SCRIPT'))}</div><h1>{e(meta.get('title', '보낼 말 대본'))}</h1><div class="who">{e(meta.get('patient', ''))} 님 · {e(meta.get('date', ''))} · {e(meta.get('plan', ''))}</div></div>
<div class="chat"><i></i><i></i><i></i></div></div>
<div class="cc"><span class="k">한 줄 결론</span>{''.join(f'<p>{q(c)}</p>' for c in concl)}</div></header>'''
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{e(meta.get('title', '보낼 말 대본'))} · 히즈모션 · {e(meta.get('patient', ''))}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=block">
<style>{CSS}</style></head><body{' class="tight"' if meta.get('tight') else ''}>{head}{''.join(out)}
<div class="sig">작성 · 박지훈 (히즈모션) — 문장은 말투에 맞게 바꾸셔도 됩니다. 보내는 때와 길이는 지켜 주세요. 어떤 대본도 답을 장담하지 않습니다.</div></body></html>'''

CSS = '''
@page { size: A4; margin: 14mm 14mm 16mm; }
:root { --ink:#20242b; --mut:#6b7079; --teal:#1f5f5b; --teal2:#e7f1ef; --line:#e3e6e8; --kk:#fee500; --kk2:#fff6a8; --rose:#c2553f; --cream:#f7f5f0; }
* { box-sizing:border-box; margin:0; padding:0; }
html, body { font-family:'Noto Sans KR', sans-serif; color:var(--ink); font-size:9.8pt; line-height:1.62; word-break:keep-all; -webkit-print-color-adjust:exact; print-color-adjust:exact; background:#fff; }
.hd { background:var(--teal); color:#fff; border-radius:4mm; padding:5mm 7mm 5mm; margin-bottom:4mm; }
.hd .top { display:flex; justify-content:space-between; font-size:8pt; opacity:.7; letter-spacing:.05em; }
.hd .row { display:flex; justify-content:space-between; align-items:flex-end; margin-top:3mm; }
.kick { font-size:8pt; letter-spacing:.3em; font-weight:700; color:var(--kk); }
h1 { font-size:24pt; font-weight:900; letter-spacing:-.02em; line-height:1.2; margin-top:1mm; }
.who { font-size:9.5pt; opacity:.85; margin-top:1mm; }
.chat { display:flex; flex-direction:column; gap:1.6mm; align-items:flex-end; }
.chat i { display:block; height:4.2mm; border-radius:2.2mm; background:rgba(255,255,255,.18); }
.chat i:nth-child(1) { width:22mm; } .chat i:nth-child(2) { width:30mm; background:var(--kk); } .chat i:nth-child(3) { width:16mm; }
.cc { background:#fff; color:var(--ink); border-radius:3mm; padding:3mm 5mm; margin-top:4mm; }
.cc .k { display:inline-block; background:var(--kk); font-size:8pt; font-weight:900; padding:0.3mm 2.5mm; border-radius:99px; margin-bottom:1.5mm; }
.cc p { font-size:10.4pt; font-weight:500; }
.sh { break-inside:avoid; font-size:13.5pt; font-weight:900; color:var(--teal); margin:5mm 0 2.5mm; padding-bottom:1.2mm; border-bottom:2px solid var(--teal); break-after:avoid; }
.sh .en { display:block; font-size:7.5pt; letter-spacing:.25em; color:var(--rose); font-weight:700; }
.tl { width:100%; border-collapse:collapse; font-size:9.4pt; margin-bottom:2mm; break-inside:avoid; }
.tl td { border-bottom:1px solid var(--line); padding:1.3mm 2mm; vertical-align:top; }
.tl td:first-child { width:30mm; font-weight:700; color:var(--teal); white-space:nowrap; }
.tl tr:nth-child(odd) td { background:var(--cream); }
.card { border:1px solid var(--line); border-radius:3mm; padding:3.5mm 4.5mm 3mm; margin-bottom:3mm; break-inside:avoid; }
.ct { font-weight:900; font-size:10.6pt; margin-bottom:2mm; }
.ct:before { content:''; display:inline-block; width:2.2mm; height:2.2mm; background:var(--rose); border-radius:50%; margin-right:2mm; vertical-align:1px; }
.say { display:flex; justify-content:flex-end; align-items:flex-start; gap:2mm; margin:1.5mm 0; }
.bl { font-size:7.8pt; color:var(--mut); margin-top:1.5mm; text-align:right; max-width:52mm; line-height:1.4; }
.bub { background:var(--kk); border-radius:3.2mm 0.8mm 3.2mm 3.2mm; padding:2mm 3.5mm; max-width:118mm; font-weight:500; font-size:10pt; line-height:1.5; }
.why { display:flex; gap:2.5mm; margin-top:1.3mm; }
.why .k { flex:0 0 9mm; font-size:7.6pt; font-weight:900; text-align:center; border-radius:1mm; padding:0.2mm 0; height:4.6mm; margin-top:0.4mm; }
.k0 { background:var(--cream); color:var(--mut); } .k1 { background:var(--teal2); color:var(--teal); } .k2 { background:var(--teal); color:#fff; }
.why p { flex:1; font-size:9.3pt; }
.tip { margin-top:1.8mm; font-size:8.8pt; color:var(--rose); font-weight:500; }
.tip:before { content:'※ '; }
.pp { margin-bottom:1.5mm; }
.cal { display:grid; grid-template-columns:repeat(7,1fr); gap:1.5mm; margin:2mm 0 3mm; break-inside:avoid; }
.cd { border:1px solid var(--line); border-radius:2mm; padding:1.2mm 2mm; height:15mm; font-size:8.6pt; line-height:1.35; }
.cd i { font-style:normal; color:var(--mut); margin-left:1mm; } .cd u { display:block; text-decoration:none; font-size:7.6pt; font-weight:700; color:var(--teal); margin-top:0.5mm; }
.cd.on { background:var(--teal2); border-color:var(--teal); }
.ls { list-style:none; margin:1mm 0 2mm; } .ls li { padding-left:5mm; position:relative; margin:0.8mm 0; font-size:9.4pt; }
.ls li:before { content:'✕'; position:absolute; left:0; color:var(--rose); font-weight:900; font-size:8.5pt; }
.qt { font-weight:700; }
.end { margin-top:5mm; text-align:center; font-weight:900; font-size:12pt; color:var(--teal); padding:4mm; background:var(--teal2); border-radius:3mm; break-inside:avoid; }
.sig { margin-top:4mm; font-size:8pt; color:var(--mut); text-align:center; }
.tight { line-height:1.55; }
.tight .card { display:grid; grid-template-columns:minmax(0,1fr) auto; column-gap:4mm; align-items:center; padding:2.4mm 4.5mm 2.4mm; margin-bottom:2.2mm; }
.tight .card > * { grid-column:1 / -1; } .tight .card > .ct { grid-column:1; margin-bottom:0; } .tight .card > .ct + .say { grid-column:2; }
.tight .cd { height:11.5mm; } .tight .say { margin:0.6mm 0; } .tight .bub { padding:1.5mm 3.2mm; } .tight .bl { margin-top:1.1mm; }
.tight .why { margin-top:1mm; } .tight .tip { margin-top:1.2mm; }
.tight .sh { margin:4mm 0 2mm; } .tight .end { margin-top:3mm; padding:3mm; } .tight .sig { margin-top:2.5mm; }
'''

if __name__ == '__main__':
    open(sys.argv[2], 'w', encoding='utf-8').write(build(sys.argv[1]))
    print('ok')
