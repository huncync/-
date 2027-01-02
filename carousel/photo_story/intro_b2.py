# 소개 캐러셀 B안 보강안 · 10장 (12/28) · intro_b.py 디자인 그대로, 아래만 바꿈
#  - 표지 한 줄: "여자분들께" · 3장: 시작한 이유(12/21 지훈님 답) + "실제 카톡" 문구 뺌(신청서의 "분석에만 쓰고"와 부딪혀 보임)
#  - 새 장 「이런 날, 여기로 오십시오」 · 순서: 번역 → 예시 → 이런 날 → 바라는 것
#  - 표지 로고: 프로필에 고정했을 때 핀 아이콘에 가리지 않게 왼쪽으로 (12/28 저녁)
#  - 글자가 얼굴을 덮던 장(번역기 · 지키는 것)은 글자를 아래로 · 마지막 장은 얼굴이 다 보이게
# python3 intro_b2.py → node render66.js cintro_b2 → ../cintro_b2_slide_NN.png
import intro_b as B

def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)

css = rep(B.CSS, '&display=block"', '&family=IBM+Plex+Sans+KR:wght@500;700&display=block"')
css = rep(css, '</style>', '''
#s1 .c { font-size:44px; font-weight:900; color:#ffe07a; margin-top:24px; }
/* 고정하면 오른쪽 위에 핀 아이콘이 얹혀 로고의 N이 가려짐 → 로고를 아래 제목과 같은 왼쪽 선에 맞추고 조금 줄임 */
#s1 .mast { left:6%; right:auto; text-align:left; font-size:108px; }
#s1 .sub { left:6.4%; right:auto; text-align:left; top:14.6%; }
#s3 .hd2 { font-size:40px; line-height:1.45; }
#s3 .w small { font-family:'Noto Serif KR'; }
/* 번역기 장 · 얼굴이 보이게 카드를 내리고, 바닥 쪽은 어둡게 */
#s5 .t { top:56%; } #s5 .hd2 { top:50%; }
#s5 .shade { height:46%; background:linear-gradient(transparent, rgba(0,0,0,.55) 45%, rgba(0,0,0,.94) 78%); }
/* 지키는 것 · 번호를 글 왼쪽으로 옮겨 높이를 줄이고, 얼굴 아래에서 시작 */
#s7 .t { top:62%; }
#s7 .li { display:grid; grid-template-columns:84px 1fr; align-items:start; margin-top:26px; }
#s7 .li i { font-size:44px; line-height:1.5; } #s7 .li b { font-size:56px; }
/* 마지막 장 · 얼굴 전체 + 왼쪽 벽에 한마디 + 아래 명함 */
#s9 img.bg { height:100%; }
#s9 .q { left:5%; right:auto; top:19%; }
#s9 .q .a { font-size:44px; line-height:1.4; color:#fff; font-weight:700; text-shadow:0 2px 12px rgba(0,0,0,.45); }
#s9 .q .b { font-size:52px; line-height:1.35; color:#fff; margin-top:10px; text-shadow:0 2px 12px rgba(0,0,0,.45); }
#s9 .card { left:5%; right:5%; top:71%; background:#f6f1e7; padding:30px 42px 28px; box-shadow:0 18px 40px rgba(0,0,0,.45); }
#s9 .rule { margin:18px 0 0; }
#s9 .cta { margin-top:18px; }
#s9 .hd, #s9 .ser { color:rgba(255,255,255,.85); text-shadow:0 1px 6px rgba(0,0,0,.6); }
/* 새 장 · 이런 날: 검정 바탕 + 노란 빈 체크 칸(IBM Plex Sans KR) */
#s10 { background:#141414; }
#s10 .t { left:7%; right:7%; top:13%; font-family:'IBM Plex Sans KR'; color:#fff; }
#s10 .a { font-size:92px; font-weight:700; line-height:1.2; letter-spacing:-.02em; } #s10 .a b { color:#ffcb3d; }
#s10 .l { margin-top:44px; border-top:2px solid rgba(255,255,255,.18); }
#s10 .r { display:grid; grid-template-columns:58px 1fr; gap:32px; align-items:center; padding:38px 0; border-bottom:2px solid rgba(255,255,255,.18); font-size:52px; font-weight:500; line-height:1.3; }
#s10 .r i { width:54px; height:54px; border:5px solid #ffcb3d; border-radius:12px; }
#s10 .c { font-size:46px; font-weight:700; margin-top:46px; color:#ffcb3d; }
</style>''')

S = list(B.S)
S[0] = rep(S[0], '그의 말, 남자 입장에서 번역해 드립니다.', '여자분들께, 그의 말을 번역해 드립니다.')
S[2] = rep(S[2], '그 뒤로, 제가 하게 된 일', '그 뒤로, 여자를 제대로 이해하고 싶었습니다.<br>말 한마디, 행동 하나까지 공부했습니다.')
S[2] = rep(S[2], '박지훈이 하는 일', '그래서 제가 하는 일')
S[2] = rep(S[2], '여성분들이 보여 준 실제 카톡에서,<br>남자가 보낸 말 한마디의 뜻을<br>', '당신이 헷갈려 하는 그의 말 한마디를,<br>')
S[8] = ('<div class="q"><div class="a">그의 말이<br>헷갈릴 때,</div><div class="b">제가 번역해<br>드리겠습니다.</div></div>'
        '<div class="card"><div class="nm">박지훈</div><div class="ti">히즈모션 대표 · 남자 심리 번역</div><div class="rule"></div>'
        '<div class="cta">📕 <span>전자책 1·2권 무료</span> · 프로필 링크</div><div class="fo">팔로우해 두시면, 매일 하나씩 번역해 드립니다.</div></div>')
DAYS = ('그가 읽고도 답이 없는 날', '그의 "괜찮아"가 안 괜찮게 들리는 날', '싸우고, 먼저 연락할지 망설이는 날', '헤어진 이유를 아직도 모르겠는 날')
NEW = ('<div class="t"><div class="a">이런 날,<br><b>여기로 오십시오.</b></div><div class="l">'
       + ''.join(f'<div class="r"><i></i><span>{x}</span></div>' for x in DAYS)
       + '</div><div class="c">하나라도 있다면, 잘 오셨습니다.</div></div>')

ORDER = [1, 2, 3, 5, 10, 4, 6, 7, 8, 9]  # B안의 원래 장 번호 · 10 = 새 장
if __name__ == '__main__':
    out = css; n = len(ORDER)
    for i, k in enumerate(ORDER, 1):
        body, pic = (NEW, 0) if k == 10 else (S[k-1], B.PIC[k-1])
        bg = f'<img class="bg" src="pintro/{pic:02d}.jpg"><div class="shade"></div>' if pic else ''
        ser = '넘겨 보십시오 →' if i == 1 else '처음 오신 분께'
        out += f'<section class="slide" id="s{k}">{bg}{body}<div class="num">{i}/{n}</div><div class="hd">@mszexc</div><div class="ser">{ser}</div></section>\n'
    open('cintro_b2.html', 'w', encoding='utf-8').write(out + '</body></html>'); print('ok', n)
