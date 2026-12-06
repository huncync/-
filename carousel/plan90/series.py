# 작업실 힉스필드 탭 (12/6 이름 변경 · 예전 '시리즈' 탭) — 맨 위 = 크리에이터 10명 기획 공모(reels/higgs/pitch10.py) · 아래 접힌 칸 = 11/12 릴스 시리즈 기획
# (11/12 · 2판) — 시리즈는 예전 릴스를 묶지 않고 EP.1부터 새로 · 시즌 1 = 3개 시리즈 × 8화 · python3 series.py <index.html>
import html, sys
e = html.escape

TIP = ('<b>시리즈는 예전 릴스를 묶지 않고, EP.1부터 새로 찍어요.</b> 그냥 같은 주제를 여러 편 올리는 게 아니라, '
       '<b>한 시즌이 하나의 이야기</b>가 되게 짰어요. 회차가 "시간 순서"로 이어져서 1화를 본 사람이 2화를 안 볼 수 없게요. '
       '시리즈 3개 · 시즌마다 8화 · 화 · 목 · 일 21시에 하나씩 번갈아 올리면 시리즈마다 주 1화, 8주(1월 초)에 시즌 1이 끝나요.')

FACTS = [
 ('무엇', '릴스를 회차로 묶는 기능. 시리즈마다 전용 페이지가 생기고, 프로필에 "시리즈" 탭이 따로 생겨요.'),
 ('보는 사람', '한 편을 다 보면 "다음 화 보기"가 떠요. 피드에서 본 사람이 시리즈 전체로 들어갈 수 있어요.'),
 ('아직 확실하지 않은 것', '6월 메타 발표는 "일부 크리에이터 테스트"였어요. 편수 제한 · 수익화는 공식 발표가 없어요. 앱에서 보이는 대로 맞춰요.'),
]

# (이름, 색, 한 줄 소개, 왜 이 시리즈, 촬영 톤, [(회차, 제목, 이 화의 핵심, 다음 화로 넘기는 한 줄)])
SERIES = [
 ('남자가 식는 순서', '#e0b46a', '식는 데도 순서가 있어요. 첫 주부터 이별 통보까지.',
  '계정 최고 소재(324만 · 205만 · 103만)를 "목록"이 아니라 "순서"로 다시 만들어요. 보는 사람이 "우리는 지금 몇 화지?"를 찾게 돼요.',
  '밤 산책 셀카 (터진 릴스와 같은 톤)',
  [('EP.1', '식기 시작한 첫 주, 가장 먼저 바뀌는 것', '답장 길이가 줄어요. 내용이 아니라 길이.', '그런데 2주째엔, 약속을 잡는 사람이 바뀝니다.'),
   ('EP.2', '2주째, 약속을 잡는 사람이 바뀝니다', '"언제 볼까?"를 묻는 쪽이 당신이 돼요.', '한 달째엔, 이 말이 늘어나요. "피곤해."'),
   ('EP.3', '한 달째, "피곤해"가 늘어납니다', '친구 만날 힘은 있는데, 당신 만날 힘만 없어요.', '두 달째엔, 휴대폰이 바뀝니다.'),
   ('EP.4', '두 달째, 휴대폰을 엎어 놓기 시작합니다', '숨기는 게 아니라, 당신과 연결된 게 귀찮아진 거예요.', '그리고 이상하게, 싸움이 줄어들어요.'),
   ('EP.5', '싸움이 줄어듭니다. 좋은 신호가 아니에요', '싸울 힘이 없는 거예요. 기대가 끝나면 싸울 이유도 없어요.', '그다음엔, 미래 얘기에서 당신이 빠져요.'),
   ('EP.6', '미래 얘기에서 당신이 빠집니다', '"우리"가 "나"로 바뀌어요. 여행 · 이사 · 연말 계획.', '여기까지 오면, 남자는 마지막으로 이걸 해요.'),
   ('EP.7', '이별을 결심한 남자가 마지막으로 하는 배려', '갑자기 다정해져요. 미안해서, 정리하는 중이라서.', '마지막 화. 식은 남자를 다시 돌아오게 한 여자들.'),
   ('EP.8', '식은 남자가 다시 돌아온 여자들의 공통점', '붙잡지 않았어요. 자기 하루를 살았어요.', '— 시즌 1 끝. 시즌 2: 다시 뜨거워지는 순서')]),
 ('답장 없는 남자 해독서', '#8fb3d6', '읽고 1시간부터 일주일 뒤 "뭐해?"까지, 시간대별로.',
  'R4 「읽고 답 안 할 때」 63만 · 공유 1.1만(1.75%)으로 가장 많이 보내진 소재. "읽고 몇 시간"이 제목에 있으면 지금 기다리는 사람이 바로 멈춰요.',
  '휴대폰 화면 클로즈업 + 얼굴 (카톡 화면은 그래픽으로)',
  [('EP.1', '읽고 1시간, 남자 머릿속', '답을 고르는 중이에요. 할 말이 정해져야 보내요.', '하루가 지나면, 머릿속이 바뀌어요.'),
   ('EP.2', '읽고 하루, 남자 머릿속', '"이제 와서 보내면 이상하겠지?" 미룰수록 더 못 보내요.', '사흘째엔, 남자가 기다리는 게 하나 생겨요.'),
   ('EP.3', '읽고 사흘, 남자가 기다리는 것', '당신이 먼저 "아무 일 없던 듯" 보내주길 기다려요.', '그런데 여기서 두 번째 메시지를 보내면…'),
   ('EP.4', '두 번째 메시지를 보내면, 남자 머릿속에서 생기는 일', '답할 숙제가 두 개가 돼요. 그래서 더 멀어져요.', '그럼 남자의 단답은 어떻게 읽어야 할까요.'),
   ('EP.5', '"ㅇㅇ" "ㅋㅋ" "웅" 단답, 남자 마음 등급표', '같은 단답도 뒤에 붙는 게 달라요. 질문이 붙으면 아직 괜찮아요.', '원래 답장 빠르던 남자가 느려졌다면?'),
   ('EP.6', '답장 빠르던 남자가 갑자기 느려질 때', '바쁜 건지, 식은 건지 구별하는 법 하나.', '그리고 일주일 뒤, 이 한 줄이 와요.'),
   ('EP.7', '일주일 만에 온 "뭐해?", 진짜 뜻', '미안함 · 외로움 · 간 보기. 그다음 질문을 보면 알아요.', '마지막 화. 다시 연락이 오게 만드는 한 줄.'),
   ('EP.8', '연락 없는 남자에게 보내도 되는, 단 한 줄', '질문 없는 한 줄. 답이 숙제가 되지 않는 문장.', '— 시즌 1 끝. 시즌 2: 남자가 먼저 연락하게 되는 순간들')]),
 ('헤어진 남자의 1년', '#b8a3d9', '헤어진 첫날 밤부터 1년 뒤까지, 남자 머릿속.',
  '「헤어지고 3개월」 캐러셀이 계정에서 가장 많이 보내졌어요(공유 252). 이별한 사람은 "지금 그 사람은 몇 화쯤일까"를 찾아 끝까지 봐요.',
  '차 안 · 엘리베이터 · 혼자 있는 밤 (조용한 톤)',
  [('EP.1', '헤어진 첫날 밤, 남자 머릿속', '해방감. 그리고 새벽 2시에 한 번 휴대폰을 봐요.', '일주일이 지나면, 괜찮은 척이 시작돼요.'),
   ('EP.2', '일주일, 괜찮은 척이 시작됩니다', '친구들 · 술자리 · 운동. 혼자 있는 시간을 피해요.', '한 달째, 처음으로 당신 프로필을 봐요.'),
   ('EP.3', '한 달, 당신 프로필을 처음 몰래 봅니다', '잘 지내는지가 아니라, 나 없이 괜찮은지를 봐요.', '석 달째, 진짜 후회가 와요.'),
   ('EP.4', '석 달, 진짜 후회가 옵니다', '괜찮은 척이 바닥나는 시기. 사소한 게 생각나요.', '반년째엔, 다른 여자를 만나요. 그런데…'),
   ('EP.5', '반년, 다른 여자를 만나도 비교합니다', '새 사람에게서 당신의 빈자리를 확인해요.', '1년이 지나도, 남자가 못 지우는 게 있어요.'),
   ('EP.6', '1년, 남자가 끝까지 못 지우는 것', '사진이 아니라, 당신과 하던 습관.', '그리고 어느 날, 이 한 줄을 보내요.'),
   ('EP.7', '헤어진 남자가 "잘 지내?"를 보내는 날', '미련 · 외로움 · 정리. 보내는 시간대가 말해줘요.', '마지막 화. 다시 만나면, 어떻게 될까.'),
   ('EP.8', '다시 만나면, 같은 이유로 헤어질까', '헤어진 이유가 바뀌었는지 확인하는 질문 하나.', '— 시즌 1 끝. 시즌 2: 다시 만난 남자의 1년')]),
]
LATER = [('위험한 남자 체크리스트 (시즌 1 다음)', '나르시시스트 사과 30.2만. "첫 만남 → 100일 → 1년" 순서로 위험 신호가 커지는 이야기. 3개 시리즈 중 반응이 가장 낮은 자리와 교체.'),
         ('그녀의 진짜 이유', '시리즈로 만들지 않고 격주 단독 릴스로 유지. R6(11/10) 7일 성적을 보고 결정.')]

DECIDE = [
 ('예전 릴스는 그대로 두고, 시리즈는 EP.1부터 새로', '이미 본 영상을 다시 묶으면 기존 팔로워에겐 새로울 게 없어요. 새 시리즈는 "처음부터 보는 이야기"라서 시리즈 탭의 목적(몰아보기)에 맞아요.'),
 ('업그레이드 ①  목록 → 이야기', '지금까지는 "식을 때 바뀌는 것 5가지"처럼 목록이었어요. 시리즈는 "첫 주 → 2주 → 한 달"처럼 시간이 흘러요. 보는 사람이 "우리는 지금 몇 화지?"를 찾게 돼요.'),
 ('업그레이드 ②  끝에 다음 화 한 줄', '마지막 팔로우 멘트 바로 앞에, 다음 화 내용을 한 줄로 걸어요. "그런데 2주째엔, 약속을 잡는 사람이 바뀝니다." 날짜 · 요일은 말하지 않아요(인스타가 "다음 화 보기"를 띄워요).'),
 ('업그레이드 ③  시리즈마다 고정 장면', '같은 시리즈는 같은 장소 · 옷 · 톤으로 찍어요. 피드에서 한 장면만 봐도 "그 시리즈네" 하고 알아보게요.'),
 ('업그레이드 ④  첫 화면에 EP 번호', '첫 3초 상단에 작은 글씨로 "남자가 식는 순서 · EP.3". 큰 제목은 지금처럼 훅 제목이라 처음 보는 사람도 한 편만으로 이해돼요.'),
 ('업그레이드 ⑤  댓글 질문 고정', '시리즈마다 같은 고정 댓글: "지금 몇 화 단계예요? 숫자만 남겨주세요 👇" — 댓글이 쌓이고, 다른 화로 들어가는 이유가 돼요.'),
 ('끝 멘트는 그대로', '"놓치기 싫으면 팔로우해두세요"는 유지(R3 전환 0.25%). 시리즈는 "다음 화를 놓치기 싫어서" 팔로우하는 구조라 더 잘 맞아요.'),
 ('올리는 순서', '화 · 목 · 일 21시에 시리즈를 번갈아 올려요. 시리즈마다 주 1화 → 8주에 시즌 1 완결. 캐러셀 · 상담 · 3권은 시리즈에 섞지 않아요.'),
]

SCHEDULE = [('11/15 일', '남자가 식는 순서 EP.1'), ('11/17 화', '답장 없는 남자 해독서 EP.1'), ('11/19 목', '헤어진 남자의 1년 EP.1'),
            ('11/22 일', '식는 순서 EP.2'), ('11/24 화', '해독서 EP.2'), ('11/26 목', '1년 EP.2'), ('…', '같은 순서로 매주 반복 → 1/8 전후 시즌 1 완결')]

SETUP = [
 '앱에서 릴스 올릴 때 "시리즈" 항목이 보이는지 확인 (없으면 아직 테스트 대상이 아니에요 · 그래도 EP 표시와 순서는 그대로 진행)',
 '시리즈 3개 만들기 · 이름은 위 그대로',
 '시리즈 표지 3장 (만들어 드릴게요)',
 'EP.1 3편부터 촬영 → 대본은 편마다 미리 써 드려요',
]
MEASURE = [
 ('다음 화로 넘어간 비율', '시리즈 페이지 인사이트에 보이면 가장 중요한 숫자. 몰아보기가 되는 시리즈에 시즌 2를 붙여요.'),
 ('EP.1의 팔로우 전환', '단독 릴스(R3 0.25%)보다 높은지. 시리즈는 "다음 화" 때문에 팔로우가 더 나와야 정상이에요.'),
 ('4주 뒤 판단 (12/13)', '3개 중 가장 낮은 시리즈는 EP.4에서 시즌을 닫고 "위험한 남자"로 교체해요.'),
]
DONT = ['예전 릴스를 시리즈에 다시 넣기', '목록형 회차 ("5가지")로 만들기 — 회차는 시간이 흘러야 해요', '"다음 화는 목요일" 같은 날짜 예고', '시리즈 이름을 큰 제목으로 쓰기', '한 시리즈를 연달아 올리기', '3권 · 상담 홍보를 회차에 넣기']

import importlib.util as _iu
def shots_block():
    sp = _iu.spec_from_file_location('s1e1shots', '/home/user/-/reels/series/s1_e1_shots.py'); M = _iu.module_from_spec(sp); sp.loader.exec_module(M)
    allp = '\n\n'.join(f'[{n} · {t}]\n{p}' for n, t, k, sc, ko, p, cam, ln, memo in M.SHOTS if p)
    cards = ''
    for n, t, k, sc, ko, p, cam, ln, memo in M.SHOTS:
        col = '#e0b46a' if k == '실사' else '#8fb3d6'
        body = f'<div class="sl"><b>대본</b> {e(sc)}</div><div class="sl"><b>장면</b> {e(ko)}</div>'
        body += f'<div class="sn">카메라: {e(cam)} · 길이: {e(ln)}' + (f' · {e(memo)}' if memo else '') + '</div>'
        if p:
            body += f'<div class="row"><button class="btn gold" data-ct="sh{n}">프롬프트 복사</button></div><pre id="sh{n}">{e(p)}</pre>'
        cards += (f'<details class="pc"><summary><span class="sr" style="background:{col};width:auto;padding:1px 8px">{e(k)}</span> '
                  f'<b>{e(n)}</b> · {e(t)}</summary><div style="padding:0 12px 12px">{body}</div></details>')
    tips = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(M.TIPS, 1))
    dont = ''.join(f'<li>{e(x)}</li>' for x in M.DONT)
    nai = sum(1 for x in M.SHOTS if x[2] != '실사')
    return f"""
    <h2>EP.1 장면 목록 · 힉스필드<small>헤어진 남자의 1년 · 실사 {len(M.SHOTS) - nai}컷 + AI {nai}컷 · 목소리는 전부 지훈님</small></h2>
    <p class="lead">실사(금색)는 지훈님 정면 · 같은 차 안. AI(파랑)는 대사 없이 내레이션 + 자막. 프롬프트는 영어가 더 정확해서 영어로 썼어요.</p>
    <h3>1. 인물 기준 사진 (먼저 1번만)</h3><div class="row"><button class="btn gold" data-ct="shchar">복사</button></div><pre id="shchar">{e(M.CHAR_SHEET)}</pre>
    <h3>2. 컷별</h3>{cards}
    <h3>AI 프롬프트 한 번에</h3><div class="row"><button class="btn" data-ct="shall">전체 복사</button></div><pre id="shall" style="max-height:220px;overflow:auto">{e(allp)}</pre>
    <h3>만드는 순서</h3><ol class="topics">{tips}</ol>
    <h3>하지 않을 것</h3><ol class="pc-notes">{dont}</ol>
"""

def pitch_block():
    sp = _iu.spec_from_file_location('pitch10', '/home/user/-/reels/higgs/pitch10.py'); M = _iu.module_from_spec(sp); sp.loader.exec_module(M)
    rank = sorted(M.P, key=lambda x: -sum(x[-1]))
    head = ''.join(f'<th>{e(c)}</th>' for c in M.CRIT)
    rows = ''.join(f'<tr{" class=top" if p[0] in M.TOP else ""}><td>{p[0]}</td><td><b>{e(p[2])}</b><br><span class="dim">{e(p[1])}</span></td>'
                   + ''.join(f'<td>{v}</td>' for v in p[-1]) + f'<td><b>{sum(p[-1])}</b></td></tr>' for p in rank)
    cards = ''
    for n, who, title, one, why, fmt, eps, hook, prod, risk, sc in M.P:
        el = ''.join(f'<li><span class="d">{e(a)}</span><span class="m"><b>{e(b)}</b><em style="color:#7fd8c8">끝 → {e(c)}</em></span></li>' for a, b, c in eps)
        star = ' ⭐' if n in M.TOP else ''
        cards += (f'<details class="pc"{" open" if n == M.TOP[0] else ""}><summary><b>{n}번 · {e(title)}</b>{star} <span class="dim">{e(who)} · {sum(sc)}점</span></summary><div style="padding:0 12px 12px">'
                  f'<p class="lead"><b>{e(one)}</b><br>{e(why)}</p>'
                  f'<div class="sl"><b>형식</b> {e(fmt)}</div><div class="sl"><b>EP.1 첫 3초</b> "{e(hook)}"</div>'
                  f'<ol class="plan subplan">{el}</ol>'
                  f'<div class="sl"><b>제작</b> {e(prod)}</div><div class="sn">위험 → 대책: {e(risk)}</div></div></details>')
    lv = {'상': '#7fd8c8', '중상': '#b5d68f', '중': '#e0b46a', '중하': '#d6a08f', '하': '#d68f8f'}
    byn = {p[0]: p for p in M.P}
    frows = ''.join(f'<tr><td>{n}</td><td><b>{e(byn[n][2])}</b></td>' + ''.join(f'<td style="color:{lv[v]}">{v}</td>' for v in M.FC[n][:5]) + '</tr>' for n in M.FC_RANK)
    fwhy = ''.join(f'<li><span class="n">{n}</span><span class="t"><b>{e(byn[n][2])}</b><br><span class="dim">{e(M.FC[n][5])}</span></span><span></span></li>' for n in M.FC_RANK)
    base = ''.join(f'<li><span class="n">{e(a)}</span><span class="t">{e(b)}</span><span></span></li>' for a, b in M.BASE)
    note = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(M.FC_NOTE, 1))
    fc = f"""
    <h2>반응 검토<small>조회 · 공유 · 댓글 · 저장 · 이어보기 · 계정 기록에 견준 상 · 중 · 하</small></h2>
    <p class="lead">AI 드라마 · 시리즈는 이 계정에 아직 기록이 없어서 숫자 예측은 하지 않았어요. 아래 기준에 견준 판단이에요.</p>
    <ol class="topics">{base}</ol>
    <div class="hxw"><table class="hx"><tr><th>#</th><th>기획 (반응 예상 순)</th><th>조회</th><th>공유</th><th>댓글</th><th>저장</th><th>이어보기</th></tr>{frows}</table></div>
    <details class="pc"><summary><b>기획별 근거</b></summary><div style="padding:0 12px 12px"><ol class="topics">{fwhy}</ol></div></details>
    <h3>짚어 둘 것</h3><ol class="topics">{note}</ol>
    <div class="note"><div>{e(M.FC_TEST)}</div></div>
"""
    return f"""
    <style>#p-series table.hx{{width:100%;border-collapse:collapse;font-size:14px;margin:8px 0 14px}}#p-series .hx th,#p-series .hx td{{border-bottom:1px solid var(--line,#333);padding:6px 4px;text-align:center}}#p-series .hx td:nth-child(2){{text-align:left}}#p-series .hx tr.top td{{background:rgba(224,180,106,.10)}}#p-series .hxw{{overflow-x:auto}}</style>
    <div class="tip"><b>힉스필드 시리즈 기획 공모 · 12/6</b> — 인스타 크리에이터 10명(전문 분야가 다른 가상의 기획자)이 각자 시선으로 낸 시즌 1 기획안이에요. 모두 6화 · 매 화 끝은 궁금증 · AI 영상이라 올릴 때 AI 라벨 필수. 점수는 조회수 예측이 아니라 기획 판단이에요.</div>
    <h2>한눈에 비교<small>5점 × 4 = 20점</small></h2>
    <div class="hxw"><table class="hx"><tr><th>#</th><th>기획</th>{head}<th>합계</th></tr>{rows}</table></div>
    <div class="note"><div>{e(M.PICK)}</div></div>
    {fc}
    <h2>기획안 10개<small>번호를 고르면 그 기획으로 인물 시트 · 컷별 프롬프트 · 대본을 만들어요</small></h2>
    {cards}
"""

def build():
    facts = ''.join(f'<li><span class="n">{e(a)}</span><span class="t">{e(b)}</span><span></span></li>' for a, b in FACTS)
    ser = ''
    for name, col, one, why, tone, eps in SERIES:
        rows = ''.join(f'<li><span class="d">{e(n)}</span><span class="m"><b>{e(t)}</b><em>{e(core)}</em><em style="color:{col}">→ {e(nx)}</em></span></li>' for n, t, core, nx in eps)
        ser += (f'<h2><span class="sr" style="background:{col};width:auto;padding:1px 8px">시즌 1 · {len(eps)}화</span> {e(name)}<small>{e(one)}</small></h2>'
                f'<p class="lead">{e(why)}<br><b>촬영 톤:</b> {e(tone)}</p><ol class="plan subplan">{rows}</ol>')
    later = ''.join(f'<li><span class="n">다음</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for a, b in LATER)
    dec = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(DECIDE, 1))
    sch = ''.join(f'<li><span class="d">{e(d)}</span><span class="m"><b>{e(t)}</b></span></li>' for d, t in SCHEDULE)
    st = ''.join(f'<li>{e(x)}</li>' for x in SETUP)
    me = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(MEASURE, 1))
    dont = ''.join(f'<li>{e(x)}</li>' for x in DONT)
    return pitch_block() + f"""
    <details class="pc" style="margin-top:22px"><summary><b>예전 기획 · 11/12 릴스 시리즈 3개</b> <span class="dim">헤어진 남자의 1년 EP.1 힉스필드 장면 목록 포함</span></summary><div style="padding:0 12px 12px">
    <div class="tip">{TIP}</div>
    <h2>정한 것<small>11/12 · 시리즈는 EP.1부터 새로</small></h2>
    <ol class="topics">{dec}</ol>
    <h2>올리는 순서<small>화 · 목 · 일 21시 · 제안</small></h2>
    <ol class="plan subplan">{sch}</ol>
    {ser}
    {shots_block()}
    <h2>그다음</h2>
    <ol class="topics">{later}</ol>
    <h2>시리즈 기능<small>11/12 확인 · 공식 자료가 적어요</small></h2>
    <ol class="topics">{facts}</ol>
    <h2>처음 할 일</h2>
    <ol class="pc-notes">{st}</ol>
    <h2>보는 숫자</h2>
    <ol class="topics">{me}</ol>
    <h2>하지 않을 것</h2>
    <ol class="pc-notes">{dont}</ol>
    <div class="note"><div><b>정해 주세요:</b> 시리즈를 지금 릴스 일정(R8 · R27 · R9 …)과 바꿀지, 따로 더할지. 바꾸면 11/15부터 위 순서로 릴스 탭을 다시 짜요.</div></div>
    </div></details>
"""

if __name__ == '__main__':
    P = sys.argv[1]
    t = open(P, encoding='utf-8').read()
    if 'id="tab-series"' not in t:
        a = '    <button class="tab" role="tab" id="tab-consult"'
        assert t.count(a) == 1
        t = t.replace(a, '    <button class="tab" role="tab" id="tab-series" aria-controls="p-series" aria-selected="false">힉스필드</button>\n' + a)
        a = '  <section class="panel" id="p-consult"'
        assert t.count(a) == 1
        t = t.replace(a, '  <section class="panel" id="p-series" role="tabpanel" aria-labelledby="tab-series" hidden>\n  </section>\n' + a)
    t = t.replace('aria-controls="p-series" aria-selected="false">시리즈</button>', 'aria-controls="p-series" aria-selected="false">힉스필드</button>')
    a = t.index('<section class="panel" id="p-series"'); a2 = t.index('>', a) + 1; b = t.index('</section>', a)
    t = t[:a2] + build() + '  ' + t[b:]
    open(P, 'w', encoding='utf-8').write(t)
    print('ok', len(SERIES), 'series', sum(len(x[5]) for x in SERIES), 'eps')
