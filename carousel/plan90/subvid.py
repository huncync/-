# 작업실 구독 탭에 "구독 전용 1분 모션그래픽" 칸 넣기 (12/6) · 데이터 reels/subvid/topics.py · python3 subvid.py <index.html>
import html, sys, importlib.util
e = html.escape
sp = importlib.util.spec_from_file_location('sv', '/home/user/-/reels/subvid/topics.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
sp = importlib.util.spec_from_file_location('n1', '/home/user/-/reels/subvid/v01/narration.py'); N1 = importlib.util.module_from_spec(sp); sp.loader.exec_module(N1)
DATES = ['12/13 (일)', '12/20 (일)', '12/27 (일)', '1/3 (일)']

def narr():
    script = '\n'.join(a + ('\n' + b if b else '') + '\n' for t, a, b in N1.LINES).strip()
    rows = ''.join(f'<li><span class="d">{e(t)}</span><span class="m"><b>{e(a)}</b>' + (f'<em>{e(b)}</em>' if b else '') + '</span></li>' for t, a, b in N1.LINES)
    how = ''.join(f'<li><span class="n">{e(a)}</span><span class="t">{e(b)}</span><span></span></li>' for a, b in N1.HOW)
    return (f'<h3>V01 내레이션 · 지훈님 목소리<small> 약 200자 · 40초 안팎</small></h3>'
            f'<div class="row"><button class="btn gold" data-ct="v01n">대본 복사 (녹음용)</button></div><pre id="v01n" hidden>{e(script)}</pre>'
            f'<ol class="plan subplan">{rows}</ol><ol class="topics">{how}</ol>')

def build():
    spec = ''.join(f'<li><span class="n">{e(a)}</span><span class="t">{e(b)}</span><span></span></li>' for a, b in M.SPEC)
    first = ''.join(f'<li><span class="d">{d}</span><span class="m"><b>No.V{n:02d} · {e(M.T[n-1][1])}</b>{' 🔓 공개' if n in M.PUBLIC else ' 🔒 구독'}<em>{e(M.T[n-1][2])}</em></span></li>' for d, n in zip(DATES, M.FIRST))
    cards = ''
    for n, t, shape, steps, last, why in M.T:
        st = ''.join(f'<li>{e(s)}</li>' for s in steps)
        mark = (' ⭐' if n in M.FIRST else '') + (' <span style="color:#7fd19a">🔓 공개</span>' if n in M.PUBLIC else ' <span style="color:#ff9a80">🔒 구독</span>')
        cards += (f'<details class="pc"><summary><b>V{n:02d} · {e(t)}</b>{mark} <span class="dim">{e(why)}</span></summary><div style="padding:0 12px 12px">'
                  f'<div class="sl"><b>도형</b> {e(shape)}</div><ol class="pc-notes">{st}</ol>'
                  f'<div class="sl"><b>마지막 한 문장</b> <span class="gold">"{e(last)}"</span></div></div></details>')
    return f"""<!--subvid-->
    <h2>구독 전용 · 1분 모션그래픽<small>12/6 · 주제 12개 · 공개 3 + 구독 9 · 주 1편</small></h2>
    <div class="tip"><b>미니멀 모션그래픽 1분</b> — 무료 피드에 없는 "쓰는 법 · 순서 · 기준"만 영상으로. 도형 하나가 1분 동안 변하면서 설명해요. 공개 3편(V01 · V02 · V08)은 누구나 보는 맛보기, 나머지 9편은 구독자 전용이에요. <b>V01 「남자의 연락 배터리」 영상 완성(43초)</b> — 아래 「구독 콘텐츠 이미지」에서 가입 선물 바로 다음에 있어요.</div>
    {narr()}
    <h3>만드는 틀</h3><ol class="topics">{spec}</ol>
    <h3>12월 순서 제안</h3><ol class="plan subplan">{first}</ol>
    <h3>주제 12개</h3>{cards}
    <div class="note"><div><b>짚어 둘 것:</b> 최근 인사이트에서 구독 전용 게시물(No.03~07) 조회가 0~9였어요(구독자가 한 자릿수). 그래서 공개 3편이 구독으로 들어오는 문 역할을 해요. 공개 편 3일 뒤 구독자 수가 늘었는지 확인하고, 안 늘면 끝 카드 문구를 바꿔요.</div></div>
    <!--/subvid-->
"""

if __name__ == '__main__':
    F = sys.argv[1]; t = open(F, encoding='utf-8').read()
    a = t.index('<section class="panel" id="p-sub"')
    if '<!--subvid-->' in t:
        i = t.index('<!--subvid-->'); j = t.index('<!--/subvid-->') + len('<!--/subvid-->\n')
        t = t[:i] + t[j:]
    k = t.index('<h2>구독 콘텐츠 이미지</h2>', a)
    t = t[:k] + build().lstrip() + '    ' + t[k:]
    open(F, 'w', encoding='utf-8').write(t)
    print('subvid ok', len(M.T))
