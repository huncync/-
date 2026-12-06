# 남자심리 처방전 소개 · 12/6 히즈모션 판 — "신청하면 무엇을 받는지" 보여 주는 정보형 캐러셀(4:5 · 10장)
# 예시 내용은 전부 지어낸 가상 사례예요(실제 손님 아님 · 화면에 "가상 예시" 표시). python3 sample2.py → node render2.js
import html, os, importlib.util
e = html.escape
D = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('s1', os.path.join(D, 'sample.py')); S1 = importlib.util.module_from_spec(sp); sp.loader.exec_module(S1)
CSS = S1.CSS + '''
.s.dark { background:linear-gradient(160deg,#2a3152,#141a2e 70%); color:#ece8df; }
.s.dark:before { border-color:rgba(217,168,91,.45); }
.s.dark .sub, .s.dark .foot { color:rgba(236,232,223,.72); }
.s.dark h1, .s.dark h2 { color:#fff; }
.brand { position:absolute; left:80px; top:70px; font-size:24px; font-weight:700; letter-spacing:.06em; color:var(--gold); }
.s.dark .brand { color:#d9a85b; }
.sample { font-size:24px; }
ul.who { list-style:none; margin-top:30px; } ul.who li { background:#fff; border:2px solid var(--line); border-radius:16px; padding:22px 28px; margin-top:16px; font-size:34px; line-height:1.45; }
ul.who li b { color:var(--green); }
.toc { counter-reset:t; list-style:none; margin-top:26px; } .toc li { counter-increment:t; font-size:33px; padding:14px 0 14px 70px; position:relative; border-bottom:2px dashed var(--line); line-height:1.4; }
.toc li:before { content:counter(t); position:absolute; left:0; top:12px; width:48px; height:48px; border-radius:50%; background:var(--green); color:#fff; font-size:26px; font-weight:900; text-align:center; line-height:48px; }
.toc li small { display:block; font-size:25px; color:var(--mut); }
.note { background:#fff8e8; border:3px dashed var(--gold); border-radius:16px; padding:24px 30px; margin-top:22px; }
.note .tag { color:var(--gold); } .note p { font-size:33px; font-weight:700; line-height:1.55; }
.price > div em small { font-size:22px; color:var(--mut); font-weight:500; display:block; text-align:right; }
.dxbox { background:rgba(125,106,156,.28); border:2px solid rgba(217,168,91,.45); border-radius:18px; padding:34px 38px; margin-top:30px; }
.dxbox .tag { color:#d9a85b; } .dxbox p { font-size:35px; line-height:1.62; margin-top:10px; color:#ece8df; } .dxbox p b { color:#d9a85b; }
'''
STAMP = '<div class="stamp" style="right:{r}px;bottom:{b}px">히즈모션<br><b>處方</b>박지훈</div>'
BR = '<div class="brand">히즈모션 · 1:1 남자 심리 분석</div>'
SAMPLE = '<div class="sample">가상 예시</div>'
FOOT = lambda i, n: f'<div class="foot"><span>히즈모션 · @mszexc</span><span>{i}/{n}</span></div>'

def slides():
    S = []
    # 1 표지
    S.append(('dark', f'''{BR}<div class="eb" style="color:#d9a85b;margin-top:40px">MEN'S PSYCHOLOGY · PRESCRIPTION</div>
<h1>그 사람이 왜 그랬는지,<br>처방전으로<br>받아보세요</h1>
<div class="sub">남자가 직접 읽고, 남자 입장에서 씁니다.<br>신청하면 무엇을 받는지, 그대로 보여 드릴게요.</div>
<div class="mini" style="margin-top:30px"><div class="rxl">Rx</div><div class="t">남자심리 처방전</div>
<table><tr><td>환자명</td><td>OO 님</td></tr><tr><td>처방 구분</td><td>A · 남자 심리 분석</td></tr><tr><td>처방</td><td>박지훈 · 히즈모션</td></tr></table>
<div class="dx">그는 식은 게 아니라, 멈춰 선 겁니다.<br><b>지금 필요한 건 확인이 아니라 시간입니다.</b></div>{STAMP.format(r=-60, b=60)}</div>'''))
    # 2 이런 분께
    S.append(('', f'''{BR}<div class="eb" style="margin-top:30px">FOR YOU</div>
<h2>이런 마음이라면,<br>처방전이 필요해요</h2>
<ul class="who">
<li>"읽고 답이 없는데, <b>마음이 식은 걸까?</b>"</li>
<li>"헤어지자는 말, <b>진짜 이유가 뭘까?</b>"</li>
<li>"연락해도 될까, <b>기다려야 할까?</b>"</li>
<li>"보낼 말을 썼다 지웠다, <b>뭐라고 보내야 할까?</b>"</li>
</ul>
<div class="sub" style="margin-top:28px">친구들 의견은 다 다르고, 검색하면 더 헷갈리죠.<br>그 사람 입장에서, 근거를 붙여 정리해 드려요.</div>'''))
    # 3 신청서
    S.append(('', f'''{BR}<div class="step" style="margin-top:30px"><b>1</b>휴대폰으로 신청서를 써요</div>
<h2>둘의 이야기를<br>편하게 적어 주세요</h2>
<ul class="chk">
<li>어떻게 만났고, 지금 어떤 상황인지<small>누가 먼저 다가갔는지 · 주로 무엇 때문에 다퉜는지</small></li>
<li>해석받고 싶은 그의 말 · 행동<small>들은 그대로 적어 주시면 더 정확해요</small></li>
<li>카톡 캡처 (최대 10장)<small>최근 대화 + 분위기가 바뀐 때</small></li>
<li>꼭 답받고 싶은 질문<small>"재회 가능성", "먼저 연락해도 될지" 무엇이든</small></li>
</ul>
<div class="sub" style="margin-top:24px">신청서는 휴대폰에서 바로 쓰는 PDF로 드려요. 다 못 채워도 괜찮아요.</div>'''))
    # 4 진단
    S.append(('dark', f'''{BR}{SAMPLE}<div class="step" style="margin-top:30px;color:#d9a85b"><b style="background:#d9a85b;color:#141a2e">2</b>먼저, 한 줄 결론부터</div>
<h2>읽기 시작하자마자<br>답을 드려요</h2>
<div class="dxbox"><div class="tag">DIAGNOSIS · 진단</div>
<p>그는 화가 나서 연락을 줄인 게 아니라, <b>"내가 이 사람을 실망시키고 있다"</b>는 생각에 멈춰 서 있습니다.</p>
<p>마음이 식은 사람의 행동이 아니라, 지친 사람의 행동입니다.</p>
<p><b>지금 필요한 건 확인이 아니라, 그가 숨 돌릴 시간입니다.</b></p></div>'''))
    # 5 말 번역
    S.append(('', f'''{BR}{SAMPLE}<div class="step" style="margin-top:30px"><b>3</b>그의 말을 번역해요</div>
<div class="card"><div class="it">"요즘 생각이 좀 많아서 그래"</div>
<div class="ev"><div class="tag">근거</div><p>· 카톡 11/12 <span class="qt">"이번 주는 좀 바쁠 듯"</span><br>· 카톡 11/19 <span class="qt">"정리되면 연락할게"</span><br>· 신청서: 이직 준비로 야근이 늘었음</p></div>
<div class="lg" style="margin-top:20px"><div class="tag">논리</div><p>남자는 자기 일이 흔들리면, 연애를 "잘해 줘야 하는 일"로 느껴요.<br>못 해 주는 자기가 싫어서 연락부터 줄여요.</p></div>
<div class="con">→ 당신이 싫어진 게 아니라, 지금 자기 자신이 버거운 거예요.</div></div>'''))
    # 6 카톡 검사
    S.append(('', f'''{BR}{SAMPLE}<div class="step" style="margin-top:30px"><b>4</b>모든 해석에 근거를 붙여요</div>
<h2>"그냥 느낌"이 아니라<br>당신 카톡에서 찾아요</h2>
<div class="card"><div class="tag">카톡 검사 결과</div>
<div class="ev"><p>· 답장 시간 평균 10분 → 3시간<br>· 그가 먼저 보낸 카톡 주 5회 → 주 1회<br>· 그래도 "밥은?", "집 갔어?"는 매일</p></div>
<div class="con">→ 연락은 줄었지만, 챙기는 말은 남아 있어요.<br>끊으려는 사람이 아니라, 멈춰 선 사람이에요.</div></div>'''))
    # 7 질문 답 + 보낼 말
    S.append(('', f'''{BR}{SAMPLE}<div class="step" style="margin-top:30px"><b>5</b>당신의 질문에 답해요</div>
<div class="q">Q. 지금 먼저 연락해도 될까요?</div>
<div class="card"><div class="lg"><div class="tag">논리</div><p>지금 "우리 괜찮은 거지?"를 물으면, 그에게는 또 하나의 숙제로 들려요.</p></div>
<div class="con">→ 일주일은 기다리세요. 보낸다면 질문 말고, 짧은 응원 한 줄.</div></div>
<div class="note"><div class="tag">보낼 말 예시</div><p>"요즘 많이 바쁘지. 무리하지 말고, 밥 잘 챙겨 먹어."</p></div>'''))
    # 8 처방
    S.append(('', f'''{BR}{SAMPLE}<div class="step" style="margin-top:30px"><b>6</b>그래서 무엇을 할지, 처방까지</div>
<div class="rx"><b><i>Rx</i>일주일은 먼저 연락하지 마세요</b><p>정리할 시간을 존중받을 때, 남자는 먼저 돌아옵니다.</p></div>
<div class="rx"><b><i>Rx</i>"서운해" 대신 "응원해"</b><p>힘든 시기의 남자에게 필요한 건 확인이 아니라 편입니다.</p></div>
<div class="rx"><b><i>Rx</i>짧은 안부 한 줄, 답장은 재촉하지 않기</b><p>답이 없어도 다시 보내지 마세요. 그게 그를 편하게 합니다.</p></div>
<div class="sub" style="margin-top:24px">"하지 말아야 할 것"까지 같이 적어 드려요.</div>'''))
    # 9 받는 것
    S.append(('', f'''{BR}<div class="step" style="margin-top:30px"><b>7</b>PDF 처방전으로 받아요</div>
<h2>손님마다 따로 쓰는<br>12~18쪽 처방전</h2>
<ol class="toc">
<li>진단 · 한 줄 결론</li>
<li>그는 어떤 사람인가<small>연애 성향 · 갈등할 때의 습관</small></li>
<li>이별 · 갈등의 진짜 이유</li>
<li>말 · 행동 번역 · 카톡 검사 결과<small>모든 해석에 근거 + 논리</small></li>
<li>질문에 대한 답 · 처방<small>보낼 말 예시 · 하지 말아야 할 것</small></li>
</ol>
<div class="mini" style="width:400px;height:270px;margin:24px 0 0 auto;transform:rotate(3deg);padding:26px"><div class="rxl" style="font-size:60px">Rx</div><div class="t" style="font-size:30px">남자심리 처방전</div><div class="sub" style="font-size:19px;margin-top:6px;color:rgba(236,232,223,.7)">신청 후 3일 안에 전달</div>{STAMP.format(r=-40, b=-50)}</div>'''))
    # 10 가격 · 신청
    S.append(('', f'''{BR}<div class="eb" style="margin-top:30px">HOW TO APPLY</div>
<h2>신청은 카카오채널 채팅으로</h2>
<div class="price">
<div><div><b>A · 남자 심리 분석</b><span>처방전 + 추가 질문 2회</span></div><em>4.9만<small>12/31까지 오픈가</small></em></div>
<div class="hot"><div><b>B · 분석 + 보낼 말 대본 ★</b><span>A + 상황별 대본 4종 · 7일 대본 무제한</span></div><em>9.9만<small>12/31까지 오픈가</small></em></div>
<div><div><b>C · 4주 플랜</b><span>B + 주 1회 점검 · 월 3명</span></div><em>39만<small>12/31까지 오픈가</small></em></div>
<div><div><b>S · 보내기 전 한 줄 첨삭</b><span>처음이신 분도 · 이틀 안</span></div><em>2만</em></div>
</div>
<div class="cta">카카오채널 「히즈모션」<br>"신청서 받기"라고 보내주세요<small>프로필 링크에서 바로 · 남자 입장의 해석이며 의료 · 치료 목적이 아닙니다</small></div>'''))
    return S

def page():
    sl = slides(); n = len(sl)
    body = ''.join(f'<section class="s {c}" id="s{i}">{h}{FOOT(i, n)}</section>' for i, (c, h) in enumerate(sl, 1))
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8">{S1.FONTS}<style>{CSS}</style></head><body>{body}</body></html>'

if __name__ == '__main__':
    os.makedirs(f'{D}/sample2', exist_ok=True)
    open(f'{D}/sample2/feed.html', 'w', encoding='utf-8').write(page()); print('ok', len(slides()))
