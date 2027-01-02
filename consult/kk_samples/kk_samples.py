# 카톡 채널 소식용 플랜 예시 (12/29) — B 분석 + 보낼 말 대본 · C 재회 · 관계 회복 4주 · T 전화 · 카톡 실시간 분석
# 내용은 전부 지어낸 가상 상황(실제 손님 내용 아님 · 이야기가 나오는 장마다 "예시" 표시). 가격 · 구성: B · C는 12/21 확정판(B 피드백 2회 · C 첨삭 주 3건), T는 11/23 개편판(A와 같은 신청서 + 캡처 10장까지 → 결과부터 설명 + 남은 시간은 질문 → 요약 3줄 · ../menu.md, ../kakao.py)
# python3 kk_samples.py → samples.html → node render.js → out/b_01.jpg … (1080×1350 · 채널 홈 피드가 세로 1:1.3까지 보여 줘서 4:5로)
import os
D = os.path.dirname(os.path.abspath(__file__))
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&family=Nanum+Myeongjo:wght@700;800'
         '&family=IBM+Plex+Sans+KR:wght@500;600;700&display=block">')
CSS = '''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#444;font-family:'Noto Sans KR',sans-serif;word-break:keep-all;-webkit-font-smoothing:antialiased}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;margin-bottom:20px;background:var(--paper);color:var(--ink);padding:66px 76px 0}
.B{--paper:#f3f7f5;--ink:#18302d;--mut:#5d716d;--main:#1f5f5b;--deep:#123f3c;--soft:#dfece8;--line:#cfdeda;--pop:#fee500;--red:#b04531;--tf:'Noto Sans KR';--tw:900}
.C{--paper:#fbf5f2;--ink:#2d1a1f;--mut:#7b6266;--main:#7d2438;--deep:#4a1220;--soft:#f5e3e0;--line:#ead6d1;--pop:#e9a68f;--red:#b3392e;--tf:'Nanum Myeongjo';--tw:800}
.T{--paper:#f5f4fb;--ink:#1e1a33;--mut:#66617f;--main:#4a3c90;--deep:#221b47;--soft:#e6e2f5;--line:#d8d3ea;--pop:#8fe3c0;--red:#b3472e;--tf:'IBM Plex Sans KR';--tw:700}
/* 위 · 아래 */
.top{display:flex;align-items:center;gap:16px;height:60px}
.top b{width:60px;height:60px;border-radius:14px;background:var(--main);color:#fff;font:900 36px 'Noto Sans KR';display:grid;place-items:center;flex:none}
.top span{font-size:30px;font-weight:700;color:var(--main)}
.st{position:absolute;right:70px;top:68px;font-size:26px;font-weight:700;color:var(--red);border:3px solid var(--red);border-radius:999px;padding:7px 22px;transform:rotate(3deg)}
.ft{position:absolute;left:76px;right:76px;bottom:40px;display:flex;justify-content:space-between;font-size:25px;color:var(--mut)}
/* 글 */
h1{font-family:var(--tf);font-weight:var(--tw);font-size:86px;line-height:1.2;letter-spacing:-.045em;margin-top:44px;color:var(--deep)}
h2{font-family:var(--tf);font-weight:var(--tw);font-size:62px;line-height:1.24;letter-spacing:-.04em;margin-top:34px;color:var(--deep)}
.lab{display:inline-block;margin-top:40px;font-size:28px;font-weight:700;color:var(--main);background:var(--soft);border-radius:999px;padding:9px 24px}
.lab+h2{margin-top:18px}
.lead{font-size:36px;line-height:1.5;color:var(--mut);margin-top:18px}
.p{font-size:34px;line-height:1.55}
.sm{font-size:32px;line-height:1.5;color:var(--mut)}.sm.in{margin-top:8px;padding-left:46px}
hr{border:0;border-top:2px solid var(--line);margin:28px 0}
/* 말풍선 */
.r,.l{display:flex;margin-top:16px}.r{justify-content:flex-end}
.r>div{background:var(--bub,#fee500);color:#221d00;border-radius:30px 8px 30px 30px;padding:22px 32px;font-size:39px;font-weight:700;line-height:1.42;max-width:800px;box-shadow:0 6px 16px rgba(0,0,0,.07)}
.l>div{background:#fff;border:2px solid var(--line);border-radius:8px 30px 30px 30px;padding:18px 28px;font-size:35px;font-weight:500;line-height:1.42;max-width:780px}
.r.s2>div{font-size:36px;padding:18px 28px}
.no{display:flex;gap:18px;align-items:flex-start;margin-top:26px;font-size:36px;font-weight:700;line-height:1.45;color:var(--ink)}
.no svg{flex:none;width:28px;height:28px;margin-top:12px;stroke:var(--red)}
.who{font-size:28px;font-weight:700;color:var(--mut);margin-top:24px}.who.rt{text-align:right}.who+.r,.who+.l{margin-top:8px}
.was{font-size:33px;line-height:1.45;color:var(--mut);background:rgba(125,36,56,.07);border-radius:18px;padding:14px 24px;margin-top:8px}
.box{background:#fff;border:2px solid var(--line);border-radius:22px;padding:30px 34px;margin-top:26px}
.kv{display:flex;gap:20px;margin-top:20px}.kv:first-child{margin-top:0}
.kv em{font-style:normal;flex:none;width:86px;height:46px;border-radius:10px;background:var(--soft);color:var(--main);font-size:27px;font-weight:900;display:grid;place-items:center;margin-top:3px}
.kv em.d{background:var(--main);color:#fff}
.kv p{flex:1;font-size:35px;line-height:1.5}
.con{background:var(--main);color:#fff;border-radius:22px;padding:32px 38px;margin-top:28px;font-size:38px;line-height:1.5;font-weight:500}
.con small{display:block;font-size:26px;font-weight:900;color:var(--pop);letter-spacing:.06em;margin-bottom:8px}
.con b{color:var(--pop);font-weight:900}
.li{list-style:none;margin-top:22px}.li li{position:relative;padding-left:34px;font-size:36px;line-height:1.5;margin-top:10px}
.li li:before{content:'';position:absolute;left:4px;top:22px;width:11px;height:11px;border-radius:50%;background:var(--main)}
.q{font-weight:700}
.pill{display:block;width:max-content;margin:22px auto 0;font-size:28px;font-weight:700;color:var(--mut);background:var(--soft);border-radius:999px;padding:9px 28px}
.rp{border-top:2px solid var(--line);margin-top:16px;padding-top:0}h2+.rp{border-top:0;margin-top:-4px}
.rp p{font-size:31px;line-height:1.42;color:var(--mut);margin-top:10px;text-align:right}
.box.k{margin-top:18px;padding:22px 34px 24px}.box.k h4{font-size:37px;font-weight:900;color:var(--main);line-height:1.4}.box.k p{font-size:34px;line-height:1.5;margin-top:8px}.box.k .r+p{margin-top:16px;font-size:32px;color:var(--mut)}
/* 받는 것 */
.ck{list-style:none;margin-top:22px;background:#fff;border:2px solid var(--line);border-radius:22px;padding:8px 34px}
.ck li{position:relative;padding:20px 0 20px 58px;font-size:35px;font-weight:700;line-height:1.4;border-bottom:2px solid var(--line)}.ck li:last-child{border-bottom:0}
.ck li small{display:block;font-size:29px;font-weight:400;color:var(--mut);margin-top:3px}
.ck li:before{content:'';position:absolute;left:0;top:25px;width:38px;height:38px;border-radius:50%;background:var(--main)}
.ck li:after{content:'';position:absolute;left:12px;top:32px;width:12px;height:19px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(42deg)}
.pr{display:flex;align-items:baseline;justify-content:space-between;margin-top:26px}
.pr b{font-family:var(--tf);font-weight:var(--tw);font-size:72px;letter-spacing:-.03em;color:var(--deep)}.pr b small{font:700 36px 'Noto Sans KR'}
.pr span{white-space:nowrap;font-size:30px;color:var(--mut);text-align:right;line-height:1.45}
.cta{background:var(--deep);color:#fff;border-radius:22px;padding:28px 36px;margin-top:22px;font-size:38px;font-weight:700;line-height:1.45;text-align:center}
.cta b{color:var(--pop)}.cta small{display:block;font-size:30px;font-weight:500;margin-top:8px;color:#fff;opacity:.88}
.nt{font-size:28px;line-height:1.5;color:var(--mut);margin-top:20px}
/* 마지막 장(실제 가격 · 구성)은 글이 많아 조금 촘촘하게 */
.end h2{margin-top:26px}.end .ck{margin-top:16px;padding:4px 32px}.end .ck li{padding:14px 0 14px 56px;font-size:34px}.end .ck li:before{top:18px}.end .ck li:after{top:25px}
.end .pr{margin-top:16px}.end .cta{margin-top:16px;padding:22px 32px 24px}.end .nt{margin-top:18px}
/* B 표지 문서 */
.doc{position:absolute;left:190px;top:520px;width:700px;height:900px;background:#fff;border-radius:18px;box-shadow:0 30px 70px rgba(18,63,60,.28);transform:rotate(-3deg);padding:28px}
.doc .hd{background:var(--main);color:#fff;border-radius:14px;padding:22px 30px 24px}
.doc .hd i{font-style:normal;font-size:28px;font-weight:700;color:var(--pop)}
.doc .hd b{display:block;font-size:52px;font-weight:900;letter-spacing:-.03em;margin-top:2px}
.doc .rw{margin-top:22px}.doc .rw>span{font-size:27px;font-weight:900;color:var(--main)}
.doc .r>div{font-size:33px;padding:15px 26px;box-shadow:none}.doc .l>div{font-size:31px;padding:11px 24px}.doc .r,.doc .l{margin-top:10px}
/* B 시간표 */
.tm{margin-top:34px;position:relative;padding-left:66px}
.tm:before{content:'';position:absolute;left:23px;top:20px;bottom:30px;width:4px;background:var(--line)}
.tm>div{position:relative;margin-bottom:32px}
.tm>div:before{content:'';position:absolute;left:-66px;top:10px;width:34px;height:34px;border-radius:50%;background:#fff;border:8px solid var(--main)}
.tm>div.x:before{border-color:var(--red)}
.tm h4{font-size:37px;font-weight:900;color:var(--deep)}.tm p{font-size:35px;line-height:1.5;margin-top:4px}
/* C 달력 */
.cal{background:#fff;border:2px solid var(--line);border-radius:24px;padding:28px 30px;display:grid;gap:14px}
.wk{display:grid;grid-template-columns:104px repeat(7,1fr);gap:12px;align-items:center}
.wk b{font-size:30px;font-weight:900;color:var(--main)}
.wk i{font-style:normal;height:76px;border-radius:14px;background:var(--soft);display:grid;place-items:center;font-size:25px;font-weight:700;color:#c9a9a6}
.wk i.c{background:#fff;border:3px solid var(--main);color:var(--main)}
.wk i.g{background:var(--main);color:#fff;box-shadow:0 8px 18px rgba(125,36,56,.3)}
.wk i.h{background:repeating-linear-gradient(45deg,#f3d9d6 0 9px,#e2adb1 9px 18px)}
.lg{display:flex;gap:30px;font-size:28px;color:var(--mut);margin-top:22px;flex-wrap:wrap}
.lg span{display:flex;align-items:center;gap:10px}.lg u{width:30px;height:30px;border-radius:8px;display:inline-block;text-decoration:none}
.wr{display:flex;gap:26px;padding:21px 0;border-bottom:2px solid var(--line)}.wr:last-child{border-bottom:0}
.wr>b{flex:none;width:118px;font-family:var(--tf);font-weight:var(--tw);font-size:46px;color:var(--main);line-height:1.1}
.wr div{flex:1}.wr h4{font-size:37px;font-weight:900;line-height:1.35}.wr p{font-size:33px;line-height:1.48;color:var(--mut);margin-top:3px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:28px}
.two>div{background:#fff;border:2px solid var(--line);border-radius:22px;padding:28px 28px 30px}
.two h4{font-size:33px;font-weight:900;color:var(--main);border-bottom:3px solid var(--main);padding-bottom:12px;margin-bottom:6px}
.two h5{font-size:27px;font-weight:700;color:var(--mut);margin-top:20px}.two p{font-size:33px;line-height:1.46;margin-top:4px}
/* 나와 주고받는 카톡 */
.ch{background:var(--soft);border-radius:26px;padding:26px 28px 32px;margin-top:28px}
.ch .t{font-size:25px;color:var(--mut);margin-top:22px}.ch .t:first-child{margin-top:0}.ch .t.rt{text-align:right}
.ch .nm{font-size:28px;font-weight:700;margin-top:22px}
/* T 전화 */
.ph{position:absolute;left:270px;top:500px;width:540px;height:920px;border-radius:64px;background:linear-gradient(170deg,#382c78,#1b1540 75%);box-shadow:0 34px 80px rgba(34,27,71,.4),inset 0 0 0 10px #120e2c;color:#fff;text-align:center;padding:78px 40px}
.ph .av{width:150px;height:150px;border-radius:50%;margin:0 auto;background:var(--pop);color:var(--deep);display:grid;place-items:center;font:900 58px 'Noto Sans KR'}
.ph .n{font-size:46px;font-weight:700;margin-top:22px}.ph .k{font-size:28px;color:#bdb4e6;margin-top:4px}
.ph .c{font:600 52px 'IBM Plex Sans KR';color:var(--pop);margin-top:18px;letter-spacing:.04em}
.wv{display:flex;gap:9px;justify-content:center;align-items:center;height:110px;margin-top:22px}.wv i{width:10px;border-radius:9px;background:var(--pop);opacity:.85}
.btn{display:flex;justify-content:center;gap:44px;margin-top:26px}.btn i{width:104px;height:104px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center}.btn i.e{background:#e5484d}
.mm{background:#fffdf2;border:2px solid #ece3bd;border-radius:14px;padding:34px 38px 38px;margin-top:30px;box-shadow:0 14px 30px rgba(34,27,71,.10);position:relative}
.mm h4{font-size:30px;font-weight:900;color:var(--main);margin-bottom:6px}
.mm div{display:flex;gap:18px;padding:18px 0;border-bottom:2px dashed #e5dcb4;font-size:35px;line-height:1.48}.mm div:last-child{border-bottom:0;padding-bottom:0}
.mm div b{flex:none;width:46px;height:46px;border-radius:50%;background:var(--main);color:#fff;font-size:27px;display:grid;place-items:center;margin-top:3px}
.bar{display:flex;height:92px;border-radius:20px;overflow:hidden;margin-top:36px}
.bar i{font-style:normal;display:grid;place-items:center;font-size:27px;font-weight:900;color:#fff;border-right:4px solid var(--paper)}.bar i:last-child{border:0}
.sg{margin-top:12px}.sg div{display:flex;gap:26px;padding:22px 0;border-bottom:2px solid var(--line)}.sg div:last-child{border:0}
.sg b{flex:none;width:172px;font:700 36px 'IBM Plex Sans KR';color:var(--main)}.sg p{font-size:35px;font-weight:700;line-height:1.42}.sg p small{display:block;font-size:30px;font-weight:400;color:var(--mut)}
.tk{margin-top:22px}.tk>div{margin-top:15px;display:flex;gap:18px}
.tk em{flex:none;font-style:normal;width:104px;font-size:27px;font-weight:900;color:var(--mut);padding-top:20px;text-align:center}
.tk p{flex:1;font-size:36px;line-height:1.46;border-radius:22px;padding:17px 26px;background:#fff;border:2px solid var(--line)}
.tk .me em{color:var(--main)}.tk .me p{background:var(--soft);border-color:var(--soft)}
/* T 요약 · 고르기 */
.sm3{margin-top:16px;background:#fff;border:2px solid var(--line);border-radius:8px 28px 28px 28px;padding:22px 30px 26px}.sm3 h4{font-size:30px;font-weight:900;color:var(--main)}.sm3 p{font-size:37px;font-weight:700;line-height:1.45;margin-top:2px}.sm3 p small{display:block;font-size:30px;font-weight:400;color:var(--mut)}
.pick{display:grid;grid-template-columns:1fr auto 1fr;gap:18px;align-items:center;margin-top:26px;font-size:30px;font-weight:700;color:var(--mut)}.pick div{background:#fff;border:3px solid var(--main);border-radius:22px;padding:22px 26px 24px;text-align:center}.pick div em{display:block;font-style:normal;font-size:33px;color:var(--main)}.pick div b{font:700 50px 'IBM Plex Sans KR';letter-spacing:-.03em;color:var(--deep)}.pick div b small{font:700 30px 'Noto Sans KR'}
.an{margin-top:0}.an div{display:flex;gap:22px;padding:19px 0;border-bottom:2px solid var(--line);align-items:flex-start}.an div:last-child{border:0}
.an b{flex:none;width:350px;font-size:34px;line-height:1.45}.an p{flex:1;font-size:34px;line-height:1.45;color:var(--ink)}
'''
NAME = {'B': '분석 + 보낼 말 대본', 'C': '재회 · 관계 회복 4주', 'T': '실시간 분석 · 전화'}
B = lambda t, c='': f'<div class="r {c}"><div>{t}</div></div>'
L = lambda t: f'<div class="l"><div>{t}</div></div>'
NO = lambda t, st='': f'<div class="no" style="{st}"><svg viewBox="0 0 28 28" fill="none" stroke-width="6" stroke-linecap="round"><path d="M5 5 23 23M23 5 5 23"/></svg><span>{t}</span></div>'
KV = lambda k, t, d=False: f'<div class="kv"><em class="{"d" if d else ""}">{k}</em><p>{t}</p></div>'

def plan_b():
    return [
 # 1 표지
 f"""<h1>싸우고 나흘째,<br>뭐라고 보내야 할까요?</h1><p class="lead">B를 신청하면 이런 대본을 받아요.</p>
 <div class="doc"><div class="hd"><i>싸우고 나흘째</i><b>보낼 말 대본</b></div>
 <div class="rw"><span>첫 연락</span>{B("토요일엔 말이 세게 나갔어<br>보고 싶었는데 못 봐서 그랬나 봐")}</div>
 <div class="rw"><span>그가 답하면</span>{L("아니야, 내가 미안하지")}{B("그럼 맛있는 거 사줘<br>평일 저녁도 좋아")}</div>
 <div class="rw"><span>답이 없으면</span>{B("나는 풀고 싶어")}</div></div>""",
 # 2 상황
 f"""<h2>그가 왜 조용한지부터 읽어요</h2>
 <ul class="li"><li>사귄 지 10개월 · 남자친구 31세 · 고객님 28세</li><li>토요일 아침, 그가 갑자기 출근해서 약속이 깨짐</li></ul>
 <div class="ch" style="margin-top:18px;padding:6px 28px 20px">{B("됐어. 나만 보고 싶은가 보네","s2")}{L("미안. 나중에 얘기하자")}<span class="pill" style="background:#fff;margin-top:14px">그 뒤로 나흘째, 서로 조용함</span></div>
 <div class="con" style="margin-top:20px;padding:26px 36px"><small>결론</small>식어서라기보다 <b>미안하고 억울해서<br>말을 못 꺼내는 쪽</b>에 가깝습니다.</div>
 <div class="box" style="margin-top:18px;padding:24px 34px">{KV("근거",'전에 다퉜을 때는 이틀 만에 그가 <span class="q">"밥 먹었어?"</span>라고 먼저 연락했습니다. 이번에는 약속을 깬 게 미안하고, 일하다 <span class="q">"됐어"</span>를 들은 게 억울합니다.')}</div>""",
 # 3 첫 연락
 f"""<span class="lab">대본 1 · 첫 연락</span><h2>따지는 말 대신, 이 한마디</h2>
 {NO("나흘 동안 연락 한 번 없네. 나한테 할 말 없어?")}<p class="sm in">"사과해"로 들립니다. 억울한 사람은 여기서 입을 닫습니다.</p>
 <div style="margin-top:24px">{B("토요일엔 말이 세게 나갔어<br>보고 싶었는데 못 봐서 그랬나 봐")}</div>
 <p class="sm" style="text-align:right;margin-top:14px">약속을 깬 건 그가 맞습니다. 서운한 건 만나서 말합니다.</p>
 <div class="box">{KV("언제","평일 저녁, 그가 퇴근했을 때 한 번만 보냅니다.")}
 {KV("근거",'토요일에 보낸 <span class="q">"나만 보고 싶은가 보네"</span>는 보고 싶었다는 말입니다. 그런데 그에게는 혼나는 말로 들렸습니다.')}
 {KV("이유",'사과만 하는 말이 아닙니다. 그날 못 한 진짜 말, <span class="q">"보고 싶었다"</span>를 알려 줍니다. 혼나는 자리가 아닌 걸 알면, 그도 사과하기 쉬워집니다.',1)}</div>""",
 # 4 답장
 f"""<span class="lab">대본 2 · 답장이 왔을 때</span><h2>그가 답하면, 다음 한마디</h2>
 <div class="rp">{L("아니야, 내가 미안하지")}{B("그럼 맛있는 거 사줘. 평일 저녁도 좋아","s2")}<p>미안한 사람에게는 할 일이 있는 게 편합니다.</p></div>
 <div class="rp">{L("나도 놀러 간 거 아니잖아")}{B("맞아. 토요일까지 일하느라 고생했어<br>이번 주에 잠깐 볼래?","s2")}<p>억울한 마음부터 알아주고, 바로 날을 잡습니다.<br>"얘기하자"라고 하면 헤어지자는 말로도 들립니다.</p></div>
 <div class="rp">{L("응")}<p style="margin-top:-46px">그날은 멈추고, 이틀 뒤 저녁에</p>{B("밥 먹었어?","s2")}<p>그가 화해할 때 먼저 쓰던 말이라, 바로 알아듣습니다.</p></div>""",
 # 5 만났을 때
 f"""<span class="lab">대본 3 · 만났을 때</span><h2>꺼낼 말과 피할 말</h2>
 <p class="who rt" style="margin-top:20px">만나서, 말로</p><div style="margin-top:-6px">{B("그날은 일이니까 어쩔 수 없지.<br>근데 언제 볼지 몰라서 서운했어.<br>다음에 못 오게 되면,<br>언제쯤 볼 수 있는지만 말해줘.")}</div>
 <div class="box">{KV("언제","만나자마자 말고, 밥을 먹고 난 뒤 한 번만 꺼냅니다.")}
 {KV("이유",'서운한 것 하나, 부탁 하나만 말합니다. "알아서&nbsp;잘해"는 무엇을 하라는 건지 모릅니다. "이것만&nbsp;해줘"는 바로 알아듣습니다.',1)}</div>
 {NO("저번에도 그랬잖아","margin-top:24px")}<p class="sm in" style="margin-top:2px">지난 일까지 꺼내면 "또 시작이네" 하고 귀를 닫기 쉽습니다.</p>
 {NO("일이 그렇게 중요해?","margin-top:16px")}<p class="sm in" style="margin-top:2px">일과 나 중에 고르라는 말로 들립니다.</p>""",
 # 6 반응 없을 때
 f"""<span class="lab">대본 4 · 반응이 없을 때</span><h2>언제 멈출지도<br>같이 적어 드려요</h2>
 <div class="tm"><div><h4>보낸 뒤 일주일</h4><p>그대로 둡니다. "봤어?"라고 다시 묻지 않습니다.</p></div>
 <div><h4>일주일 뒤 저녁, 마지막 한마디</h4>{B("나는 풀고 싶어<br>너도 그러면 연락해")}</div>
 <div class="x"><h4>그 뒤로는</h4><p>더 보내지 않습니다. 두 번은 마음을 전한 것이고, 세&nbsp;번부터는 재촉이 됩니다.</p></div></div>
 <div class="con" style="margin-top:6px">첫 연락 뒤 2주가 지나도 답이 없다면,<br><b>고객님이 어떻게 할지</b>도 대본에 적어 드립니다.</div>""",
 # 7 받는 것
 f"""<h2>B를 신청하면 받는 것</h2>
 <ul class="ck"><li>A 남자 심리 분석 전부<small>그의 성향 · 말 번역 · 지금 마음 · 궁금한 것 5개까지 답</small></li><li>보낼 말 대본 4종<small>첫 연락 · 답장 왔을 때 · 만났을 때 · 반응 없을 때</small></li><li>받고 7일 안 피드백 2회<small>그의 답을 보내 주시면 다음 한마디를 드려요</small></li></ul>
 <div class="pr"><b>99,000<small>원</small></b><span>신청서와 캡처가 다 도착하면<br>72시간 안에 PDF로</span></div>
 <p class="p" style="margin-top:14px">A(49,000원)를 먼저 받고, 7일 안에 <b>5만 원만 더하면 B</b>예요.</p>
 <div class="cta">채팅에 <b>"B"</b>와 지금 상황을<br>한 줄만 남겨 주세요<small>채팅만으로는 돈이 들지 않아요. 맞는지부터 말씀드려요.</small></div>
 <p class="nt">※ 계좌이체로 받아요. 분석 시작 전에는 전액 환불, 시작한 뒤에는 어려워요.<br>※ 이야기는 지어낸 예시, 가격과 구성은 실제예요. 결과를 장담하지 않아요.</p>"""]

def cal():
    W = [('1주', ['', '', '', '', '', '', 'c']), ('2주', ['', '', '', '', '', '', 'c']), ('3주', ['', '', 'g', 'h', 'h', 'h', 'c']), ('4주', ['h', 'h', 'h', 'h', 'h', 'h', 'c'])]
    T = {'c': '점검', 'g': '보냄', 'h': '', '': ''}
    return '<div class="cal">' + ''.join(f'<div class="wk"><b>{n}</b>' + ''.join(f'<i class="{c}">{T[c]}</i>' for c in r) + '</div>' for n, r in W) + '</div>'
LEG = '<div class="lg"><span><u style="background:#ecd3cf"></u>보내지 않는 날</span><span><u style="background:var(--main)"></u>보내는 날</span><span><u style="background:repeating-linear-gradient(45deg,#f3d9d6 0 6px,#e2adb1 6px 12px)"></u>답이 왔을 때만</span><span><u style="border:3px solid var(--main)"></u>점검</span></div>'

def plan_c():
    return [
 # 1 표지
 f"""<h1>헤어진 지 3주,<br>지금 연락해도 될까요?</h1><p class="lead">C를 신청하면 4주를 이렇게 같이 가요.</p>
 <div style="margin-top:52px;transform:rotate(-2deg);filter:drop-shadow(0 26px 40px rgba(74,18,32,.18))">{cal()}</div><div style="margin-top:44px">{LEG}</div>
 <div class="con" style="margin-top:40px;text-align:center;font-size:44px;font-weight:700">28일 중에, 먼저 보내는 날은 <b>단 하루</b></div>
 <p class="sm" style="text-align:center;margin-top:22px">재회를 약속하는 상품이 아니에요. 보낼 때와 멈출 때를 같이 정해요.</p>""",
 # 2 상황
 f"""<h2>답부터 드리면,<br>아직은 아니에요</h2>
 <ul class="li"><li>1년 6개월 만남 · 그 33세 · 고객님 30세</li><li>그가 먼저 <span class="q">"나 너무 지쳤어. 그만하자"</span></li><li>그 뒤 고객님이 긴 카톡을 두 번 보냄</li><li>그의 답은 <span class="q">"미안해"</span> 한 번 · 차단은 안 함</li></ul>
 <div class="con"><small>결론</small>지쳐서 떠난 사람입니다. 지금 또 보내면 미안함보다 <b>"역시 힘들다"</b>가 더 커집니다. 2주는 멈추고, 셋째&nbsp;주에 한 번만 보냅니다.</div>
 <div class="box">{KV("근거",'긴 카톡 두 번에 "미안해" 한 번. 읽었지만, 뭐라고 답할지 몰랐다는 뜻에 가깝습니다. 마음이 끝났을 수도 있어서, 셋째 주에 한 번만 확인합니다.')}</div>""",
 # 3 4주 지도
 f"""<h2>4주는 이렇게 가요</h2><div class="box" style="padding:10px 34px;margin-top:28px">
 <div class="wr"><b>1주</b><div><h4>멈추기</h4><p>분석과 대본을 먼저 받아요. 그가 먼저 연락하면 쓸 말도 준비해 둬요.</p></div></div>
 <div class="wr"><b>2주</b><div><h4>그대로 두기</h4><p>보내고 싶어질 때마다 저에게 먼저 보내세요. 매주 3건까지 봐 드려요.</p></div></div>
 <div class="wr"><b>3주</b><div><h4>첫 한마디</h4><p>평일 저녁에 한 번만 보내요. 더 보내지 않아요.</p></div></div>
 <div class="wr"><b>4주</b><div><h4>그의 답을 보고</h4><p>답이 오면 이어 가고, 없으면 멈춰요. 마지막에 정리 리포트를 드려요.</p></div></div></div>
 <div class="con" style="margin-top:24px">매주 한 번, 카톡으로 그 주를 같이 점검하고<br><b>다음 주에 할 것과 하지 않을 것</b>을 정해요.</div>""",
 # 4 첨삭
 f"""<span class="lab">2주차 · 보내기 전 첨삭</span><h2>보내고 싶은 말은,<br>그 사람 말고 저에게</h2>
 <div class="ch"><p class="t rt">고객님 · 새벽 1:12</p>{B('이거 보내도 될까요?<br>"나 진짜 많이 반성했어.<br>한 번만 만나서 얘기하자"',"s2")}
 <p class="t">박지훈 · 아침 10:05</p>{L("이번 주는 보내지 마세요.")}{L('"반성했어"는 그가 먼저 물을 때 해야 믿어요. 지금 보내면 만나 달라는 부탁으로만 들려요.')}{L("이 말은 제가 적어 둘게요. 셋째 주에 보낼 한마디로 바꿔서 드릴게요.")}</div>""",
 # 5 첫 한 줄
 f"""<span class="lab">3주차 · 첫 한마디</span><h2>부탁도 질문도 없는 한마디</h2>
 <p class="who">2주차에 보내려던 말</p><p class="was">나 진짜 많이 반성했어. 한 번만 만나서 얘기하자</p>
 <p class="who rt" style="margin-top:18px">셋째 주에 바꾼 말</p><div style="margin-top:-8px">{B("저번에 카톡 너무 길게 보내서 미안해<br>그 말만 하고 싶었어")}</div>
 <div class="box">{KV("언제","평일 저녁에 한 번, 두 줄을 한꺼번에 보냅니다.")}
 {KV("이유",'헤어진 일이 아니라, 길게 보낸 카톡만 사과합니다. <span class="q">"괜찮아"</span> 한마디면 되니 답하기 쉽습니다.',1)}</div>
 {NO("잘 지냈어?","margin-top:22px")}<p class="sm in" style="margin-top:2px">지친 사람은 "다시 만나자는 건가" 싶어 답을 망설입니다.</p>
 {NO("나 요즘 운동도 하고 잘 지내","margin-top:16px")}<p class="sm in" style="margin-top:2px">첫마디로는 자랑이나, 말 걸 핑계로 읽힙니다.</p>""",
 # 6 갈래
 f"""<span class="lab">4주차 · 그의 답을 보고</span><h2>답마다 다르게 움직여요</h2>
 <div class="box k"><h4>되물어 오면, 이어 가요</h4>{L("괜찮아. 너는 잘 지내?")}{B("응, 잘 지내. 너는 요즘 어때?","s2")}<p>예의로 되묻기도 해요. 그다음 답까지 이어지는지 봐요.</p></div>
 <div class="box k"><h4>"괜찮아"로 끝나거나 답이 없으면, 멈춰요</h4><p>여기서 한 번 더 보내면, 그때부터 부담이 돼요.</p></div>
 <div class="box k"><h4>밤늦게 "자?"라고 오면, 다음 날 낮에</h4>{B("어제는 늦어서 답 못 했어. 잠이 안 왔어?","s2")}<p>술김일 수 있어요. 그날 밤에는 답하지 않아요.</p></div>""",
 # 7 리포트
 f"""<span class="lab">4주 뒤 · 정리 리포트</span><h2>어느 쪽이든,<br>있는 그대로 적어 드려요</h2>
 <div class="two"><div><h4>답이 온 경우</h4><h5>달라진 것</h5><p>그가 되묻기 시작했습니다.</p><h5>그대로인 것</h5><p>다시 만나자는 말은 아직 없습니다.</p><h5>다음에 할 것</h5><p>서두르지 않고, 짧은 통화 한&nbsp;번부터 합니다.</p></div>
 <div><h4>답이 없는 경우</h4><h5>달라진 것</h5><p>고객님이 긴 카톡을 멈췄습니다.</p><h5>그대로인 것</h5><p>그의 침묵입니다.</p><h5>다음에 할 것</h5><p>여기서 멈춥니다. 고객님의 하루부터 다시 채웁니다.</p></div></div>
 <div class="con" style="margin-top:24px">재회를 약속하는 상품이 아니에요. <b>보낼 때와 멈출&nbsp;때</b>를 4주 동안 같이 정하는 상품이에요.</div>""",
 # 8 받는 것
 f"""<h2>C를 신청하면 받는 것</h2>
 <ul class="ck"><li>B 전부<small>남자 심리 분석 + 보낼 말 대본 4종</small></li><li>매주 1회 점검 + 다음 대본<small>카톡으로 그 주에 있었던 일을 같이 봐요</small></li><li>보내기 전 카톡 첨삭, 매주 3건<small>보내고 싶어질 때마다 먼저 보내 주세요</small></li><li>4주 뒤 정리 리포트</li></ul>
 <div class="pr"><b>390,000<small>원</small></b><span>매주 직접 봐 드려서<br>한 달에 3명까지 받아요</span></div>
 <p class="p" style="margin-top:14px">A나 B를 받고 30일 안에 C로 바꾸시면, <b>이미 낸 금액을 빼 드려요.</b></p>
 <div class="cta">채팅에 <b>"C"</b>와 헤어진 지 얼마나 됐는지<br>한 줄만 남겨 주세요<small>채팅만으로는 돈이 들지 않아요. 안 맞으면 그렇게 말씀드려요.</small></div>
 <p class="nt">※ 계좌이체로 받아요. 분석 시작 전에는 전액 환불, 시작한 뒤에는 어려워요.<br>※ 이야기는 지어낸 예시, 가격과 구성은 실제예요. 재회를 장담하지 않아요.</p>"""]

def wave():
    H = [26, 44, 70, 38, 88, 56, 104, 62, 92, 48, 76, 34, 58, 84, 42, 24]
    return '<div class="wv">' + ''.join(f'<i style="height:{h}px"></i>' for h in H) + '</div>'
IC = {'mute': '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
      'end': '<svg width="52" height="52" viewBox="0 0 24 24" fill="#fff"><path d="M12 9c-3.6 0-7 1-9 2.900-.6.600-.6 1.500-.100 2.100l1.700 2c.5.6 1.300.7 2 .3l2-1.300c.4-.3.7-.8.7-1.300v-1.500a12 12 0 0 1 5.400 0v1.500c0 .5.3 1 .7 1.300l2 1.300c.7.4 1.500.3 2-.3l1.700-2c.5-.6.5-1.500-.100-2.100C19 10 15.600 9 12 9z"/></svg>',
      'spk': '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500zM15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg>'}

def plan_t():
    return [
 # 1 표지
 f"""<h1>매일 연락은 하는데,<br>왜 만나자고 안 할까요?</h1><p class="lead">T를 신청하면 전화로 이렇게 답해 드려요.</p>
 <div class="ph"><div class="av">지훈</div><div class="n">박지훈</div><div class="k">1:1 전화 분석 · 30분</div><div class="c">12:41</div>{wave()}<div class="btn"><i>{IC["mute"]}</i><i class="e">{IC["end"]}</i><i>{IC["spk"]}</i></div></div>""",
 # 2 전화 전
 f"""<span class="lab">전화 전</span><h2>제가 먼저 읽고<br>전화드려요</h2>
 <p class="lead">신청서 6칸과 카톡 캡처를 하루 전까지 보내 주세요.<br>전화에서 처음부터 다 설명하지 않으셔도 돼요.</p>
 <div class="mm"><h4>전화 전에 적어 둔 메모 (예시)</h4><div><b>1</b><p>소개로 만나 한 번 본 뒤, 3주째 매일 카톡</p></div><div><b>2</b><p>먼저 연락하는 쪽은 거의 그 사람</p></div><div><b>3</b><p>그런데 "언제 시간 돼?"는 한 번도 없음</p></div><div><b>4</b><p>고객님 "여기 파스타 맛있겠다"<br>그 사람 "오 맛있겠다" 하고 끝</p></div></div>
 <p class="sm" style="margin-top:26px">예시 속 두 사람 · 그 30세 · 고객님 27세</p>""",
 # 3 시간표
 f"""<span class="lab">전화 30분</span><h2>30분은 이렇게 써요</h2>
 <div class="bar"><i style="flex:3;background:#7568b2">3분</i><i style="flex:9;background:#5c4ea3">9분</i><i style="flex:13;background:var(--main)">13분</i><i style="flex:5;background:var(--deep)">5분</i></div>
 <div class="sg"><div><b>0~3분</b><p>상황 확인<small>제가 이해한 게 맞는지 먼저 여쭤봐요</small></p></div><div><b>3~12분</b><p>분석 결과부터 말씀드려요<small>그가 왜 그러는지, 캡처에서 찾은 근거와 함께</small></p></div><div><b>12~25분</b><p>궁금한 걸 바로 물어보세요<small>개수 제한 없이, 떠오르는 대로</small></p></div><div><b>25~30분</b><p>보낼 말을 정하고 끊어요<small>언제, 어떤 말로 보낼지까지</small></p></div></div>
 <div class="con" style="margin-top:18px"><b>60분</b>은 묻고 답하는 시간이 더 길어요.<br>얽힌 일이 많을 때 고르세요.</div>""",
 # 4 통화
 f"""<span class="lab">통화는 이런 식이에요</span><h2>궁금하면 바로 되물어요</h2>
 <div class="tk"><div><em>고객님</em><p>저한테 관심이 없는 걸까요?</p></div>
 <div class="me"><em>지훈</em><p><b>아예 없지는 않아요.</b> 다만 카톡할 만큼 좋은 것과 만날 만큼 좋은 건 달라요. 만나면 마음을 정해야 하니까, 미루는 쪽에 가까워요.</p></div>
 <div><em>고객님</em><p>만날 마음이 있는지 어떻게 알아요?</p></div>
 <div class="me"><em>지훈</em><p><b>날짜를 넣어서 물어보세요.</b> 마음이 있으면 좋다고 하거나, 다른 날을 말해요.</p></div>
 <div><em>고객님</em><p>제가 먼저 말하면 매달리는 것 같아서요.</p></div>
 <div class="me"><em>지훈</em><p>한 번 묻는 건 괜찮아요. 날짜까지 정해 주면 남자는 답하기 편해요. 두 번 물어도 날짜가 없는데 <b>계속 묻는 것</b>, 그게 매달리는 거예요.</p></div></div>""",
 # 5 보낼 말
 f"""<span class="lab">끊기 전에</span><h2>보낼 말 하나를 정해요</h2>
 <div style="margin-top:26px">{B("저번에 보낸 파스타집,<br>토요일에 같이 갈래?")}</div>
 <p class="sm" style="margin-top:16px;text-align:right">그 집 사진을 같이 보내요. 날짜가 있어야 답도 분명해져요.</p>
 <div class="box" style="padding:12px 34px;margin-top:24px"><div class="an"><div><b>"좋아"<br>"일요일은 어때?"</b><p>만날 마음이 있는 쪽이에요. 만나서 이어 가요.</p></div><div><b>"그날은 안 되는데ㅠ"</b><p>아직 몰라요. 한 번만 더,<br>"그럼 언제가 편해?"</p></div><div><b>일주일이 지나도<br>날짜가 없으면</b><p>마음이 적은 쪽이에요.<br>여기서 멈춰요.</p></div></div></div>
 <div class="con" style="margin-top:24px">만나러 나왔다고 다 좋아하는 건 아니에요.<br>그날 <b>그가 다음 날짜를 먼저 말하는지</b> 보세요.</div>""",
 # 6 요약
 f"""<span class="lab">끊고 나면</span><h2>카톡으로 세 줄,<br>정리해서 보내요</h2>
 <div class="ch" style="padding:30px 32px 36px"><p class="t">박지훈 · 오늘 나눈 얘기 정리예요</p>
 <div class="sm3"><h4>① 그의 지금 마음</h4><p>관심은 있지만, 만날 만큼 급하지는 않아요</p></div>
 <div class="sm3"><h4>② 하지 말아야 할 것</h4><p>"우리 언제 봐?"처럼 날짜 없이 묻기<small>"조만간 보자"로 넘어가기 쉬워요</small></p></div>
 <div class="sm3"><h4>③ 보낼 말</h4><p>"저번에 보낸 파스타집, 토요일에 같이 갈래?"</p></div></div>
 <p class="lead">통화는 서로 녹음하지 않아요.<br>그래서 잊지 않게, 핵심만 글로 남겨 드려요.</p>""",
 # 7 받는 것
 f"""<h2>T를 신청하면 받는 것</h2>
 <div class="pick"><div><em>30분</em><b>49,000<small>원</small></b></div>또는<div><em>60분</em><b>89,000<small>원</small></b></div></div>
 <ul class="ck"><li>미리 읽고 분석해 둬요<small>신청서 6칸 + 카톡 캡처 10장까지</small></li><li>결과부터 설명하고, 남은 시간은 질문<small>질문은 시간 안에서 원하는 만큼</small></li><li>끊고 나서 핵심 요약 3줄<small>그의 마음 · 하지 말아야 할 것 · 보낼 말</small></li></ul>
 <p class="p" style="margin-top:20px">통화가 어려우면 <b>카톡 실시간</b>으로도 돼요. 가격은 같아요.</p>
 <div class="cta" style="margin-top:18px">채팅에 <b>"T"</b>와 가능한 시간을<br>두세 개만 남겨 주세요<small>채팅만으로는 돈이 들지 않아요.</small></div>
 <p class="nt">※ 취소는 하루 전까지 전액, 당일 50% 환불. 연락 없이 불참하면 어려워요.<br>※ 이야기는 지어낸 예시, 가격과 구성은 실제예요. 결과를 장담하지 않아요.</p>"""]

# 곧은 따옴표를 둥근 따옴표로 (장마다 열고 닫기를 번갈아)
CURLY = '''<script>
for (const s of document.querySelectorAll('.s')) { let o = 1; const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) w.currentNode.data = w.currentNode.data.replace(/"/g, () => (o ^= 1) ? '\\u201d' : '\\u201c'); if (!o) document.title += ' ' + s.id + ' 따옴표 짝 안 맞음'; }
</script>'''
SETS = {'B': plan_b, 'C': plan_c, 'T': plan_t}
STAMP = '<div class="st">예시 · 가상 상황</div>'   # 마지막 장은 실제 가격과 구성이라 도장을 빼고, 아래 ※ 줄로만 알린다
def page():
    o = []
    for k, f in SETS.items():
        S = f(); n = len(S)
        for i, h in enumerate(S, 1):
            o.append(f'<section class="s {k}{" end" if i == n else ""}" id="{k.lower()}_{i:02d}"><div class="top"><b>{k}</b><span>{NAME[k]}</span></div>{STAMP if i < n else ""}{h}<div class="ft"><span>{"" if i==1 and k in "BT" else "만 19세 이상 · 의료나 치료 목적의 서비스가 아니에요" if i==n else "남자들끼리 하는 말 · 박지훈"}</span><span>{i} / {n}</span></div></section>')
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{"".join(o)}{CURLY}</body></html>'

if __name__ == '__main__':
    open(f'{D}/samples.html', 'w', encoding='utf-8').write(page()); print('ok', {k: len(f()) for k, f in SETS.items()})
