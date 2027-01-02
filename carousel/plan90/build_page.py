import json, html, datetime as dt, re, sys
from collections import Counter
e=html.escape
d=json.load(open('plan90.json'))
rows=d['rows']
LAB={'S1':('신호','#e0b46a'),'S2':('번역','#8fb3d6'),'S3':('비교','#d9a3a3'),'S4':('진심','#b9d38f'),'S5':('이별','#b8a3d9'),'C':('반어','#7fd1c7'),'S6':('그녀','#bdbdbd'),'S7':('3권','#f0d264'),'H':('합본','#f2a65a'),'Q':('사연','#ffffff'),'M':('머릿속','#d4e157'),'D':('위험','#e07a7a'),'E':('결혼','#f5b0cb'),'W':('다른 여자','#c39bf0')}
ORDER=['S1','S2','S3','C','S4','S5','M','D','E','W','S6','H']
DOW='월화수목금토일'
PH=[('1단계 · 공식 굳히기','10/16 ~ 11/4','검증된 시리즈를 매일 2편. 첫 2주에 하루 2편이 편당 조회를 깎는지 확인',dt.date(2026,10,16),dt.date(2026,11,4)),
    ('2단계 · 사진 · 그래픽 스토리형','11/5 ~ 11/17','저녁(18~19시)은 감정형: 머릿속 · 다른 여자 · 이별 · 번역. 사진 스토리형 + 그래픽 배경',dt.date(2026,11,5),dt.date(2026,11,17)),
    ('3단계 · 시리즈 확장','11/18 ~ 12/12','잘된 시리즈에 편수 몰기. 반응 좋은 소재는 릴스로',dt.date(2026,11,18),dt.date(2026,12,12)),
    ('4단계 · 연말·새해 시즌','12/13 ~ 1/13','크리스마스·연말·새해 소재가 가장 잘 퍼지는 시기',dt.date(2026,12,13),dt.date(2027,1,13))]
CAPS=json.load(open('captions90.json'))
R=json.load(open('reels90.json')); RB={x['date']:x for x in R}
def capdet(no):
    k=f'#{no:02d}'
    if k not in CAPS: return ''
    _,c,p=CAPS[k]
    return (f'<details class="pc"><summary>캡션 · 고정 댓글</summary><div class="row"><button class="btn gold" data-ct="p90cap{no}">캡션 복사</button><button class="btn" data-ct="p90pin{no}">고정 댓글 복사</button></div>'
            f'<pre id="p90cap{no}">{e(c)}</pre><div class="pl">고정 댓글</div><pre id="p90pin{no}">{e(p)}</pre></details>')

import importlib.util, os
KAKAO = {9: [('r9_kakao2.png', '① 번역 장면 · 그의 마지막 말 3개 (6~33초)'), ('r9_kakao.png', '② 해결 장면 · 보낼 한 줄 (38~50초)')],
         10: [('r10_kakao.png', '① 해결 장면 · 그녀 한 문장 (33~40초)'), ('r10_kakao2.png', '② 해결 장면 · 그 한 문장 (40~47초)')],
         11: [('r11_memo.png', '해결 장면 · 메모장 (43~52초)')],
         13: [('r13_kakao.png', '해결 장면 · 그 / 나 한 줄 (38~50초)')],
         14: [('r14_kakao.png', '① 해결 장면 · 그 한 문장 (33~40초)'), ('r14_kakao2.png', '② 해결 장면 · 그녀 한 문장 (40~47초)')],
         30: [('r30_kakao.png', '① 해결 장면 · 그 한 문장 (33~40초)'), ('r30_kakao2.png', '② 해결 장면 · 그녀 한 문장 (40~47초)')],
         33: [('r33_kakao.png', '해결 장면 · 나 한 줄 (42~52초)')],
         23: [('r23_kakao.png', '해결 장면 · 나 한 줄 (34~45초)')],
         19: [('r19_kakao.png', '해결 장면 · 나 한 줄 (34~45초)')],
         28: [('r28_kakao.png', '① 해결 장면 · 그 한 문장 (33~40초)'), ('r28_kakao2.png', '② 해결 장면 · 그녀 한 문장 (40~47초)')],
         29: [('r29_kakao.png', '① 해결 장면 · 그 한 문장 (33~40초)'), ('r29_kakao2.png', '② 해결 장면 · 그녀 한 문장 (40~47초)')],
         26: [('r26_kakao.png', '해결 장면 · 나 한 줄 (43~52초)')],
         21: [('r21_kakao.png', '해결 장면 · 그 「잘 지내?」 / 나 한 줄 (44~52초)')],
         18: [('r18_kakao.png', '① 해결 장면 · 그 한 문장 (33~40초)'), ('r18_kakao2.png', '② 해결 장면 · 그녀 한 문장 (40~47초)')],
         32: [('r32_memo.png', '① 해결 장면 · 메모장 날짜 목록 (40~45초)'), ('r32_kakao.png', '② 해결 장면 · 그 / 그녀 한마디 (45~50초)')]}
def reeldet(n):
    f=f'/home/user/-/reels/R{n}.py'
    if not os.path.exists(f): return ''
    spec=importlib.util.spec_from_file_location(f'R{n}',f); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); X=m.R
    k=f'r{n}'
    st='\n\n'.join(f"[{a} · {b}]\n{c}" for a,b,c,_ in X['script'])
    rows=''.join(f'<div class="sc"><div class="st">{e(a)} <b>{e(b2)}</b></div><div class="sl">{e(c)}</div>'+(f'<div class="sn">{e(d)}</div>' if d else '')+'</div>' for a,b2,c,d in X['script'])
    return (f'<details class="pc"><summary>대본 · 캡션 · 고정 댓글 ({e(X["len"])})</summary>'
     f'<div class="toptxt"><small>{e(X["label"])}</small>{"<br>".join(e(x) for x in X["top"])}</div>'
     f'<div class="row"><button class="btn gold" data-ct="{k}script">대본 복사</button><button class="btn" data-ct="{k}cap">캡션 복사</button><button class="btn" data-ct="{k}pin">고정 댓글 복사</button></div>'
     f'<div class="scs">{rows}</div><pre id="{k}script" hidden>{e(st)}</pre>'
     + ((lambda imgs: (f'<div class="pl">카톡 그래픽 {len(imgs)}장 · 영상 위에 얹기 (투명 배경 1080x1920 · 다운로드 버튼)</div><div style="display:flex;gap:10px;flex-wrap:wrap">'
        + ''.join(f'<figure style="margin:0;width:46%;max-width:240px"><a href="img/{f}" download target="_blank"><img src="img/{f}" alt="{e(cap)}" style="display:block;width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:12px;background:#2b2b33"></a><figcaption style="font-size:12px;opacity:.75;margin-top:4px">{e(cap)}</figcaption><button class="btn gold" style="margin-top:6px;width:100%" data-dlimg="img/{f}" data-name="mszexc_{f}">다운로드</button></figure>' for f, cap in imgs)
        + '</div>') if imgs else '')([(f, c) for f, c in KAKAO.get(n, []) if os.path.exists('/home/user/-/.work/dl/img/' + f)])) +
     f'<div class="pl">촬영 메모</div><ul class="shoot">{"".join("<li>"+e(s)+"</li>" for s in X["shoot"])}</ul>'
     f'<div class="pl">캡션</div><pre id="{k}cap">{e(X["caption"])}</pre><div class="pl">고정 댓글</div><pre id="{k}pin">{e(X["pin"])}</pre></details>')
byday={}; n=7
for r in rows:
    r=list(r); r.append(n); n+=1; byday.setdefault(r[0],[]).append(r)
md=['# 90일 캐러셀 목차 (10/16 ~ 1/13, 하루 2편 · 11~12시 / 18~19시)\n']
parts=[]
for name,rng,desc,a,b in PH:
    parts.append(f'<h2>{name}<small>{rng}</small></h2><p class="lead">{desc}</p><ol class="p90">')
    md.append(f'## {name} ({rng})\n{desc}\n')
    day=a
    while day<=b:
        lines=''
        items=sorted(byday.get(day.isoformat(),[]),key=lambda r:r[1])
        rl=RB.get(day.isoformat())
        seq=[('c',items[0])]+([('r',rl)] if rl else [])+[('c',x) for x in items[1:]]
        for kind,obj in seq:
            if kind=='r':
                lk=(' · 그녀의 진짜 이유' if obj.get('kind')=='W' else (' · '+obj['note'] if obj.get('note') else ''))
                lines+=(f'<div class="pl9 rl"><span class="tm">21시</span><span class="sr" style="background:{"#c86bff" if obj.get("kind")=="W" else "#ff5c8a"};color:#fff">릴스</span>'
                        f'<span class="tt">{e(obj["title"])}<em>R{obj["no"]}{lk}{" · "+e(obj["done"]) if obj["done"] else ""}</em></span></div>')
                md.append(f'- {day.month}/{day.day}({DOW[day.weekday()]}) 21시 [릴스] R{obj["no"]} {obj["title"]}{lk}')
                continue
            _,slot,s,t,note,no=obj
            lab,col=LAB[s]
            lines+=(f'<div class="pl9 cr"><span class="tm">{"11~12시" if slot==0 else "18~19시"}</span><span class="sr" style="background:{col}">{lab}</span>'
                    f'<span class="tt">{e(t)}<em>#{no:02d}{" · "+e(note) if note else ""}</em>{capdet(no)}</span></div>')
            md.append(f'- {day.month}/{day.day}({DOW[day.weekday()]}) {"11~12시" if slot==0 else "18~19시"} [{lab}] #{no:02d} {t}'+(f' — {note}' if note else ''))
        wk=' class="wk"' if day.weekday()>=5 else ''
        parts.append(f'<li{wk}><span class="d">{day.month}/{day.day}<i>{DOW[day.weekday()]}</i></span><div>{lines}</div></li>')
        day+=dt.timedelta(1)
    parts.append('</ol>'); md.append('')
spare=[(k,t) for k,v in d['left'].items() if k!='Q' for t in v]  # Q(댓글 사연)는 10/27부터 안 올림
parts.append('<h2>예비 소재<small>반응 좋은 시리즈가 나오면 바로 교체 투입</small></h2><ol class="topics">'+''.join(f'<li><span class="n"><span class="sr" style="background:{LAB[k][1]}">{LAB[k][0]}</span></span><span class="t">{e(t)}</span><span></span></li>' for k,t in spare)+'</ol>')
md.append('## 예비 소재\n'+'\n'.join(f'- [{LAB[k][0]}] {t}' for k,t in spare)+'\n')
c=Counter(r[2] for r in rows)
legend=''.join(f'<span class="lg"><span class="sr" style="background:{LAB[k][1]}">{LAB[k][0]}</span>{e(d["series"][k])} · {c[k]}편</span>' for k in ORDER)
from insights import block as ins_block
head=ins_block()+f'''    <div class="rules" style="margin-top:12px">
      <div><b>11~12시</b> 저장형: 신호 · 진심 · 반어(금) · 위험한 남자 · 오래 만난 연애 · 합본 &nbsp; <b>18~19시</b> 감정형: 번역 · 이별 · 머릿속 · 다른 여자 · 그녀의 말 &nbsp; <b>비교형은 11/13부터 0편</b></div>
      <div><b>훅 제목 (11/10)</b> · 표지만 보고 끝까지 넘기게: ① 반어로 손해 보기("남자에게 질리는 여자로 남는 법") ② 나만 모르는 것("당신한테만", "여자만 모르는") ③ 숫자 + 경고("넘기면 안 되는 3가지") ④ 오해 깨기("미안해 해도 사과가 아닌 경우") ⑤ 단정 · 타이밍("절대 안 바뀝니다", "딱 이때입니다"). 큰 제목은 "남자가 · 남자에게 · 헤어진 남자"로 시작 · 따옴표로 시작 X · 두 줄 안 · 본문이 반드시 답해야 해요(낚시 금지). 11/8~11/23 목차 32편에 반영.</div>
      <div><b>반어(C형)</b> · 11/3부터 금요일만. #35(사진+영상) 9.5천 · #29 7.3천으로 2주 연속 1만 아래라 화요일 칸은 진심 · 이별로 바꿨어요.</div>
      <div><b>릴스</b> · 팔로우 담당(30일 조회 763만 · 반응의 90%). <b>주 2편(목 · 일 21시)</b>. 끝 멘트 팔로우 이유 고정(R3 0.25%). 목요일과 격주 일요일은 남자 해독(팔로우형), 나머지 일요일은 그녀의 진짜 이유. 캐러셀 예고는 하지 않아요.</div>
      <div><b>고정 리듬</b> · 금 낮 = 반어, 격주 일요일 밤 = 그녀의 말 번역(10/28부터 격주), 격주 토요일 낮 = 합본. 댓글 사연 답변은 올리지 않기로 해서(10/27) 수요일 밤도 일반 캐러셀이에요.</div>
      <div><b>점검</b> · 매주 일요일, 시리즈별 편당 조회를 보고 2주 연속 1만 아래인 시리즈는 덜어냅니다. 하루 2편은 10/22 기준 검증됨(2편 합계 > 예전 1편).</div>
    </div>
    <div class="legend">{legend}<span class="lg"><span class="sr" style="background:#ff5c8a;color:#fff">릴스</span>목 · 격주 일 21시 · 팔로우형</span><span class="lg"><span class="sr" style="background:#c86bff;color:#fff">릴스</span>격주 일 21시 · 그녀의 진짜 이유</span></div>
    <div class="flt" role="group" aria-label="보기"><button class="btn gold" data-f="all">전체 <b>{180+len(R)}</b></button><button class="btn" data-f="cr">캐러셀 <b>180</b></button><button class="btn" data-f="rl">릴스 <b>{len(R)}</b></button></div>
'''
md.insert(1,'목표(11/3 수정): 캐러셀 월 150만 · 팔로워 12/31까지 5만(11/26 4만 → 5만) · 프로필→링크 4% · 카카오채널 친구 11/10까지 1,000명.\n\n시리즈별 편수: '+', '.join(f'{d["series"][k]} {c[k]}' for k in ORDER)+'\n')
open('plan90.md','w',encoding='utf-8').write('\n'.join(md))
P=sys.argv[1]
t=open(P,encoding='utf-8').read()
a=t.index('<section class="panel" id="p-plan"'); a2=t.index('>',a)+1; b=t.index('</section>',a)
sec=t[a2:b]
old=sec[sec.index('<details class="old">'):]
t=t[:a2]+'\n'+head+'\n'.join(parts)+'\n    '+old+'\n  '+t[b:]
t=t.replace('ol.topics .n {','ol.topics .n .sr { width: 30px; }\n  ol.topics .n {',1) if 'ol.topics .n .sr' not in t else t
# ---- reels tab
a=t.index('<section class="panel" id="p-reels"'); b=t.index('</section>',a)
sec=t[a:b]
h0=(sec.index('<h2>매주 일요일 · 그녀의 진짜 이유') if '<h2>매주 일요일 · 그녀의 진짜 이유' in sec else sec.index('<h2>격주 일요일 · 그녀의 진짜 이유') if '<h2>격주 일요일 · 그녀의 진짜 이유' in sec else sec.index('<h2>일요일 · 그녀의 진짜 이유') if '<h2>일요일 · 그녀의 진짜 이유' in sec else sec.index('<h2>90일 릴스 목록') if '<h2>90일 릴스 목록' in sec else sec.index('<h2>1주차')); h1=sec.index('<h2>예비 소재')
items=[]
for x in R:
    dd=dt.date.fromisoformat(x['date'])
    lk=(e(x['note']) if x.get('note') else '')+((' · ' if x.get('note') else '')+f'같은 소재 캐러셀 #{x["link_no"]:02d} ({int(x["link_date"][5:7])}/{int(x["link_date"][8:])})' if x['link_no'] else '')
    extra=reeldet(x['no'])
    st=f'<span class="k3" style="background:#b9d38f">{e(x["done"])}</span> ' if x['done'] else ''
    if x.get('kind')=='W':
        items.append(f'<li><span class="d">{dd.month}/{dd.day}<i>{DOW[dd.weekday()]}</i></span><span class="ty" style="background:#c86bff;color:#fff">그</span><span class="m"><b>{e(x["title"])}</b><em class="hk"><span class="k3">첫 3초</span> {e(x["hook"])}</em><em class="em2"><span class="k3">뒤집기</span> {e(x["flip"])}</em><em>{st}R{x["no"]} · 21시 · 그녀의 진짜 이유</em></span>{extra}</li>')
        continue
    items.append(f'<li><span class="d">{dd.month}/{dd.day}<i>{DOW[dd.weekday()]}</i></span><span class="ty" style="background:#ff5c8a;color:#fff">R</span><span class="m"><b>{e(x["title"])}</b><em>{st}R{x["no"]} · 21시{" · "+lk if lk else ""}</em></span>{extra}</li>')
spec=importlib.util.spec_from_file_location('her','/home/user/-/reels/her_reasons.py'); HM=importlib.util.module_from_spec(spec); spec.loader.exec_module(HM)
nW=sum(1 for x in R if x.get('kind')=='W')
herbox=('<h2>매주 일요일 · 그녀의 진짜 이유<small>잔소리 릴스 공식 · '+str(nW)+'편</small></h2>'
  '<div class="tip">잔소리 릴스에 "전생에 여자 아니냐"는 댓글이 쏟아진 이유: <b>여자가 미안해하던 행동을, 남자가 "그게 사랑이야"라고 대신 말해줬기 때문</b>이에요. 위로가 아니라 인정. 얼굴 보고 남자 목소리로 들어야 힘이 나는 소재라 캐러셀보다 릴스로 먼저 올립니다.</div>'
  '<ol class="topics">'+''.join(f'<li><span class="n">{i}</span><span class="t">{e(s)}</span><span></span></li>' for i,s in enumerate(HM.FORMULA,1))+'</ol>'
  '<div class="note"><div><b>예비:</b> '+' / '.join(e(s[1]) for s in HM.SPARE)+'</div><div><b>끝 멘트 고정:</b> "안 해도 되는데, 이 남자랑 오래 가고 싶어서 굳이 하는 거예요. 그러니까 귀찮아하지 마세요."</div></div>')
spec=importlib.util.spec_from_file_location('rst','/home/user/-/reels/stats.py'); RS=importlib.util.module_from_spec(spec); spec.loader.exec_module(RS)
def _n(v):
    return '—' if v is None else (f'{v/10000:.1f}만'.replace('.0만','만') if v >= 10000 else f'{v:,}')
def _p(a, b):
    return '' if (a is None or not b) else f' ({a/b*100:.2f}%)'
rows=''.join(f'<li><span class="d">{e(d)}<i>{e(no)}</i></span><span class="m"><b>{e(ti)}</b>'
  f'<em>조회 <b>{_n(v)}</b>' + (f' · 조회한 사람 {_n(vw)}' if vw else '') + (f' · 평균 {sec}초' if sec else '') + f' · <b style="color:#b9d38f">팔로우 {_n(fo)}{_p(fo,v)}</b></em>'
  + (f'<em>공유 {_n(sh)}{_p(sh,v)} · 저장 {_n(sv)}{_p(sv,v)} · 좋아요 {_n(lk)} · 댓글 {_n(cm)} · 리포스트 {_n(rp)}</em>' if sh is not None else '')
  + f'<em class="dim">{e(memo)} · {e(asof)} 기준</em></span></li>'
  for no, d, ti, v, vw, sec, fo, lk, cm, rp, sh, sv, asof, memo in RS.STATS)
spec=importlib.util.spec_from_file_location('end','/home/user/-/reels/endings.py'); EN=importlib.util.module_from_spec(spec); spec.loader.exec_module(EN)
endbox='<h2>끝 멘트 4가지<small>11/16 · 11/17 R27 기준 · 11/19 R9부터 시험 · 2주 뒤 팔로우 0.2% 이상 남기기</small></h2><ol class="topics">'+''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b> · <span class="dim">{e(b)}</span><br>{e(c).replace(chr(10),"<br>")}</span><span></span></li>' for i,(a,b,c) in enumerate(EN.ENDINGS,1))+'</ol><h2>릴스 새 틀<small>11/18 · R9부터 · 3편 뒤 R27(기존 틀)과 비교 · '+' · '.join(EN.CHECK)+'</small></h2><ol class="topics">'+''.join(f'<li><span class="n">{e(a)}</span><span class="t"><b>{e(b)}</b><br><span class="dim">{e(c)}</span></span><span></span></li>' for a,b,c in EN.STRUCTURE)+'</ol>'
statbox='<div id="rstat">'+endbox+'<h2>릴스 성적표<small>최근 올린 순 · 팔로우 전환이 제일 중요</small></h2><ol class="plan subplan">'+rows+'</ol></div>'
lst=herbox+'<h2>90일 릴스 목록<small>목 · 일 21시 + 화 시험 · '+str(len(R))+'편</small></h2><p class="lead"><b style="color:#ff5c8a">목요일</b> = 팔로우형(남자 해독). 팔로우를 만든 소재(연락 끊김 · 관계를 끝내는 남자 · 위험한 남자)와 캐러셀에서 터진 편의 릴스판. <b style="color:#c86bff">매주 일요일</b> = 그녀의 진짜 이유(11/16 R6 시험 통과). 화요일 = 시험 칸(예비는 시험이 통과하면). 캐러셀 예고는 하지 않아요(R1 22만 → 예고한 #17은 9천). 끝 멘트는 11/16부터 소재에 맞춰 4가지로 돌려 써요(아래).</p><ol class="plan">'+''.join(items)+'</ol>\n    '
sec=sec[:h0]+lst+sec[h1:]
if '<div id="rstat">' in sec:
    r0=sec.index('<div id="rstat">'); r1=sec.index('</ol></div>',r0)+len('</ol></div>'); sec=sec[:r0]+sec[r1:]
o=sec.index('>')+1
sec=sec[:o]+'\n    '+statbox+sec[o:]
t=t[:a]+sec+t[b:]
open(P,'w',encoding='utf-8').write(t)
print(c, len(spare))
