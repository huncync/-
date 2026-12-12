# 작업실 "3권" 탭 (12/9) — 「대체 불가능한 여자가 되어라」 판매 전략 · 드라마 탭은 지훈님 요청으로 뺌(drama.py는 기록용)
# python3 ebook3.py <index.html>
# 지어낸 숫자 없음: 판매 수 예측은 하지 않아요. 책 내용 · 목차는 받기 전이라 문구에 넣지 않았어요.
import html, sys
e = html.escape

TITLE = '대체 불가능한 여자가 되어라'
TIP = (f'<b>3권 「{TITLE}」</b> · <b>얼리버드 12/29(월) ~ 1/4(일)</b> · <b>정식 판매 1/5(월)</b>. '
       '사업자 등록 · 통신판매업 신고 · 원고는 끝났어요(12/8). 남은 건 <b>결제 · 발송 테스트</b>와 가격 두 가지 확인이에요. '
       '판매 수는 근거(알림 신청자 수 등)가 없어서 예측하지 않았어요.')

# (상태, 항목, 설명)  done / todo / ask
NOW = [
 ('done', '사업자 등록', '12/8 완료'),
 ('done', '통신판매업 신고', '12/8 완료'),
 ('done', '원고', '12/8 전부 완료'),
 ('done', '가격', '1편 29,900원 · 2편 19,900원 · 얼리버드 부록 9,900원 (아래 두 가지 확인)'),
 ('done', '카톡 채널', '70명 (12/8) · 얼리버드 첫날 가장 먼저 알릴 사람들'),
 ('todo', '결제 받을 곳', '디지털 파일(PDF)을 팔 수 있는 곳으로 정하기 · 정해지면 판매 페이지에 결제 링크를 넣어요'),
 ('todo', 'PDF 보내는 방법', '결제한 곳에서 자동 발송 또는 메일 발송 · 결제할 때 받을 정보(이메일)가 여기서 정해져요'),
 ('todo', '테스트 결제 1건', '결제 → 결제 완료 화면 → 안내 메일 → PDF 도착까지 한 번'),
 ('todo', '판매 페이지 고치기', '저장소 index.html은 11월 3권(옛 제목 · 29,000원 선주문) 페이지예요. 새 제목 · 가격 · 날짜로 바꿔야 해요(제가)'),
 ('ask', '"1편 · 2편"이 무엇인지', '3권을 두 편으로 나눈 거면 그대로 · 1권 · 2권이면 지금 캡션마다 "1·2권 무료"라고 적혀 있어서 먼저 고쳐야 해요'),
 ('ask', '얼리버드 부록 방식', '(가) 얼리버드 때만 부록을 9,900원에 따로 판매 / (나) 얼리버드 구매자에게 부록 증정 · (나)면 "9,900원 상당"은 1/5 뒤에도 실제로 9,900원에 팔 때만 써요'),
]
STATE = {'done': ('완료', '#5fd68a'), 'todo': ('할 일', '#e0b46a'), 'ask': ('확인', '#ff8a8a')}

MEET = [
 ('수익화', '"남은 건 결제 · 발송 테스트뿐이에요"', '사업자 · 통신판매업 · 원고가 끝나서 날짜를 당길 수 있어요. 결제 받을 곳과 PDF 발송만 12/21까지 한 번 돌려 보면 돼요.'),
 ('데이터 분석', '"11월 선주문은 책이 덜 돼서 거둬들였어요"', '이번엔 원고가 먼저 끝났으니 같은 일은 없어요. 그래도 날짜는 테스트 결제가 끝난 뒤에 공개해요.'),
 ('캐러셀 에디터', '"크리스마스에 맞춘 판매는 근거가 없어요"', '#84 크리스마스 캐러셀 2일 1.4만 · 공유 0.05%. 제목이 "~되어라"라서 새해 결심과 맞아요 → 얼리버드가 12/31 · 1/1을 지나가게.'),
 ('그로스', '"릴스는 팔로워를 모으는 데만"', '12/31 R21 · 1/3 R31에 판매 문구는 넣지 않아요. 12/31 팔로워 4만 점검과 겹쳐서, 판매 주간에도 릴스는 평소대로.'),
 ('브랜드', '"광고만 따로 올리면 안 봐요"', '구독 전용 게시물 조회 0 · 7 · 9. 판매 안내는 평소 캐러셀 마지막 장 한 줄 + 캡션 끝 + 스토리로만.'),
 ('구독', '"구독 · 분석과 섞지 않기"', '11/1 분리 원칙 그대로. 3권을 분석 · 구독 혜택에 끼워 주지 않고 따로 팔아요.'),
 ('카톡 채널', '"70명에게 가장 먼저"', '얼리버드 첫날(12/29) 아침에 채널 소식 1번. 채널 글에는 "상담" 대신 "분석"(원칙 그대로).'),
]

PLAN = [  # (날짜, 할 일, 누가)
 ('~12/19', '결제 받을 곳 정하기 · 판매 페이지 새 제목 · 가격 · 날짜로 고치기 · 사업자 정보 넣기', '지훈님 + 제가'),
 ('~12/21', '테스트 결제 1건 (결제 → 메일 → PDF 도착)', '지훈님'),
 ('12/22 ~ 12/28', '예고 주간 · 캐러셀 마지막 장 · 캡션 끝을 3권 줄로 · 스토리 매일 1개 · 프로필 첫 링크 = 판매 페이지', '제가 만들고 지훈님이 올리기'),
 ('12/24 · 12/25', '크리스마스엔 예고만 (판매 글 X)', ''),
 ('12/29 (월)', '얼리버드 시작 · 카톡 채널 소식 · 스토리 링크 스티커', '지훈님'),
 ('12/31 · 1/1', '새해 스토리 2개 ("새해엔 대체 불가능한 여자로")', '제가 쓰고 지훈님이 올리기'),
 ('1/3 (토)', '얼리버드 D-1 스토리', ''),
 ('1/4 (일)', '얼리버드 마지막 날 · 스토리 · 채널 소식 1번 더', ''),
 ('1/5 (월)', '정식 판매 · 캐러셀 마지막 장은 "3권 판매 중"으로', ''),
]

CHANNEL = [
 ('캐러셀', '마지막 장 전자책 줄과 캡션 끝을 3권 줄로 바꿔요(12/22~). 본문은 평소 주제 그대로.'),
 ('스토리', '하루 1개 · 링크 스티커는 12/29부터. 질문 · 투표 스티커로 반응을 먼저 받기.'),
 ('프로필', '첫 번째 링크 = 3권 판매 페이지(12/22~). 소개글 한 줄도 3권으로.'),
 ('카톡 채널 70명', '12/29 아침 · 1/4 마감 날 두 번만.'),
 ('릴스', '판매 문구 넣지 않아요. 팔로워 모으기 전용.'),
]

RULES = [
 ('가짜 정가 금지', '할인 전 가격을 적으려면 그 가격에 실제로 팔아야 해요. 부록 "9,900원 상당"도 같아요.'),
 ('"댓글 남기면 보내드려요" 금지', '알림 · 구매는 프로필 링크로만 (11/20 스팸 삭제 기록).'),
 ('판매 페이지 필수 표시', '상호 · 대표자 · 사업자등록번호 · 통신판매업 신고번호 · 연락처. 디지털 상품은 내려받은 뒤 청약철회가 제한될 수 있어서, 그 내용을 결제 전에 보이게 알려야 제한을 적용할 수 있어요.'),
 ('없는 내용 쓰지 않기', '책 내용 · 목차 · 후기는 실제 원고와 실제 후기만. 지어낸 사연 · 숫자 없음.'),
 ('분리 원칙', '구독 · 분석 혜택과 섞지 않기.'),
]

WATCH = [
 ('매일', '판매 수 · 프로필 링크 클릭 · 카톡 채널 친구 수'),
 ('12/29 밤', '첫날 판매 수 → 1/1 새해 스토리 문구를 그대로 갈지 정하기'),
 ('1/5', '얼리버드 7일 합계 → 정식 판매 뒤 캐러셀 끝 줄을 얼마나 오래 둘지 정하기'),
]

COPY = [
 ('ec-slide', '캐러셀 마지막 장 한 줄 (12/22 ~ 12/28)',
  f'📕 3권 「{TITLE}」 · 12/29 얼리버드 · 프로필 링크'),
 ('ec-slide2', '캐러셀 마지막 장 한 줄 (12/29 ~ 1/4)',
  f'📕 3권 「{TITLE}」 · 얼리버드 1/4까지 · 프로필 링크'),
 ('ec-cap', '캡션 끝 (12/22 ~ 12/28 · 지금 END 줄 대신)',
  f'📕 「남자들끼리 하는 말」 3권 「{TITLE}」\n12/29(월) 얼리버드가 열려요. 프로필 링크에서 확인하세요.'),
 ('ec-kakao', '카톡 채널 소식 · 12/29 아침',
  f'남자들끼리 하는 말 지훈이에요.\n\n「남자들끼리 하는 말」 3권\n「{TITLE}」가 나왔어요.\n채널 친구분들께 가장 먼저 알려드려요.\n\n📕 1편 29,900원 · 2편 19,900원\n🎁 얼리버드 (12/29 ~ 1/4): [부록 방식 확정 뒤 한 줄]\n\n👉 [판매 링크]\n\n1/5부터는 얼리버드가 끝나요.'),
 ('ec-kakao2', '카톡 채널 소식 · 1/4 마감 날',
  f'오늘 밤까지예요.\n3권 「{TITLE}」 얼리버드가 오늘로 끝나요.\n\n👉 [판매 링크]'),
]
STORY = [
 ('12/22', '제목 공개', f'3권 제목: 「{TITLE}」 + "12/29 얼리버드" · 카운트다운 스티커'),
 ('12/23', '질문 스티커', '"남자에게 \'이 사람은 대체 못 한다\'고 느끼게 한 순간, 있어요?" · 답은 다음 날 2~3개 공유(아이디 가림)'),
 ('12/24', '크리스마스 · 예고만', '판매 문구 없이 카운트다운 스티커만'),
 ('12/26', '본문 한 줄', '원고에서 지훈님이 고른 한 문장 (원고 그대로)'),
 ('12/27', '투표 스티커', '"1편부터 / 2편부터" 또는 책 주제에 맞는 투표 (1편 · 2편이 무엇인지 확인 뒤)'),
 ('12/28', 'D-1', '"내일 아침 얼리버드" · 알림 받기 스티커'),
 ('12/29', '오픈', '링크 스티커 · 가격 · 얼리버드 기간'),
 ('12/31', '새해 1', '"새해엔, 대체 불가능한 여자로." + 링크 스티커'),
 ('1/1', '새해 2', '원고 한 문장 + 링크 스티커'),
 ('1/3', 'D-1', '"얼리버드 내일까지"'),
 ('1/4', '마감', '"오늘 밤까지" · 링크 스티커'),
]
ALT = [
 ('12월 안에 판매 (12/15 얼리버드)', '준비는 거의 끝났지만 결제 테스트 시간이 빠듯하고, 크리스마스 주간과 겹쳐요. 크리스마스 캐러셀 숫자가 약했어요.'),
 ('5만 달성 뒤 (2월)', '보는 사람은 더 많아요. 대신 1/31 목표가 확실하지 않아 날짜가 밀릴 수 있고, 새해 분위기가 지나가요.'),
]

def build():
    now = ''.join(f'<li><span class="n"><span class="sr" style="background:{STATE[s][1]};color:#111">{STATE[s][0]}</span></span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for s, a, b in NOW)
    meet = ''.join(f'<tr><td><b>{e(a)}</b></td><td style="text-align:left">{e(b)}<br><span class="dim">{e(c)}</span></td></tr>' for a, b, c in MEET)
    plan = ''.join(f'<tr><td><b>{e(a)}</b></td><td style="text-align:left">{e(b)}</td><td class="dim">{e(c)}</td></tr>' for a, b, c in PLAN)
    ch = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(CHANNEL, 1))
    rules = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(RULES, 1))
    watch = ''.join(f'<tr><td><b>{e(a)}</b></td><td style="text-align:left">{e(b)}</td></tr>' for a, b in WATCH)
    copy = ''.join(f'<h3>{e(t)}</h3><div class="row"><button class="btn gold" data-ct="{k}">복사</button></div><pre id="{k}">{e(x)}</pre>' for k, t, x in COPY)
    story = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td style="text-align:left">{e(c)}</td></tr>' for a, b, c in STORY)
    alt = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(ALT, 1))
    T = lambda rows, head: f'<div class="hxw"><table class="hx"><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr>{rows}</table></div>'
    return f"""
    <style>#p-ebook pre{{white-space:pre-wrap;word-break:break-word}}#p-ebook table.hx{{width:100%;border-collapse:collapse;font-size:14px;margin:8px 0 14px}}#p-ebook .hx th,#p-ebook .hx td{{border-bottom:1px solid var(--line,#333);padding:7px 6px;text-align:center;vertical-align:top}}#p-ebook .hxw{{overflow-x:auto}}#p-ebook .hx td:first-child{{white-space:nowrap}}</style>
    <div class="tip">{TIP}</div>
    <h2>지금 상태<small>12/8 지훈님 답 반영</small></h2><ol class="topics">{now}</ol>
    <h2>팀 회의<small>12/8 · 왜 12/29인가</small></h2>{T(meet, ['담당', '의견 · 근거'])}
    <h2>일정<small>얼리버드 12/29 ~ 1/4 · 정식 1/5</small></h2>{T(plan, ['날짜', '할 일', '누가'])}
    <h2>어디서 알리나<small>판매 글만 따로 올리지 않기</small></h2><ol class="topics">{ch}</ol>
    <h2>문구<small>[ ] 칸은 결제 링크 · 부록 방식이 정해지면 채워요</small></h2>{copy}
    <h2>스토리 11개<small>하루 1개 · 링크 스티커는 12/29부터</small></h2>{T(story, ['날짜', '종류', '내용'])}
    <h2>지킬 것</h2><ol class="topics">{rules}</ol>
    <h2>판매 중에 볼 숫자<small>예측 대신 매일 기록</small></h2>{T(watch, ['언제', '무엇'])}
    <h2>다른 안<small>고르지 않은 이유</small></h2><ol class="topics">{alt}</ol>
    <div class="note"><div><b>다음:</b> 위 "확인" 두 가지(1편 · 2편 · 부록 방식)와 결제 받을 곳을 알려주시면 판매 페이지(저장소 index.html)를 새 제목 · 가격으로 고치고, 12/22부터 올릴 캐러셀 마지막 장 · 캡션 끝 줄을 바꿔 둘게요.</div></div>
"""

if __name__ == '__main__':
    F = sys.argv[1]; t = open(F, encoding='utf-8').read()
    # 드라마 탭 빼기 (12/9 지훈님 요청)
    btn = '    <button class="tab" role="tab" id="tab-drama" aria-controls="p-drama" aria-selected="false">드라마</button>\n'
    if btn in t:
        t = t.replace(btn, '')
        a = t.index('  <section class="panel" id="p-drama"'); b = t.index('</section>', a) + len('</section>\n')
        t = t[:a] + t[b:]
    assert 'p-drama' not in t
    if 'id="tab-ebook"' not in t:
        a = '    <button class="tab" role="tab" id="tab-story"'
        assert t.count(a) == 1
        t = t.replace(a, '    <button class="tab" role="tab" id="tab-ebook" aria-controls="p-ebook" aria-selected="false">3권</button>\n' + a)
        a = '  <section class="panel" id="p-story"'
        assert t.count(a) == 1
        t = t.replace(a, '  <section class="panel" id="p-ebook" role="tabpanel" aria-labelledby="tab-ebook" hidden>\n  </section>\n' + a)
    a = t.index('<section class="panel" id="p-ebook"'); a2 = t.index('>', a) + 1; b = t.index('</section>', a)
    t = t[:a2] + build() + '\n  ' + t[b:]
    open(F, 'w', encoding='utf-8').write(t)
    print('ebook3 ok')
