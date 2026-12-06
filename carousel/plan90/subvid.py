# 작업실 구독 탭에 "구독 전용 1분 모션그래픽" 칸 넣기 (12/6) · 데이터 reels/subvid/topics.py · python3 subvid.py <index.html>
import html, sys, importlib.util
e = html.escape
sp = importlib.util.spec_from_file_location('sv', '/home/user/-/reels/subvid/topics.py'); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
DATES = ['12/13 (일)', '12/20 (일)', '12/27 (일)', '1/3 (일)']

def build():
    spec = ''.join(f'<li><span class="n">{e(a)}</span><span class="t">{e(b)}</span><span></span></li>' for a, b in M.SPEC)
    first = ''.join(f'<li><span class="d">{d}</span><span class="m"><b>No.V{n:02d} · {e(M.T[n-1][1])}</b><em>{e(M.T[n-1][2])}</em></span></li>' for d, n in zip(DATES, M.FIRST))
    cards = ''
    for n, t, shape, steps, last, why in M.T:
        st = ''.join(f'<li>{e(s)}</li>' for s in steps)
        mark = ' ⭐' if n in M.FIRST else ''
        cards += (f'<details class="pc"><summary><b>V{n:02d} · {e(t)}</b>{mark} <span class="dim">{e(why)}</span></summary><div style="padding:0 12px 12px">'
                  f'<div class="sl"><b>도형</b> {e(shape)}</div><ol class="pc-notes">{st}</ol>'
                  f'<div class="sl"><b>마지막 한 문장</b> <span class="gold">"{e(last)}"</span></div></div></details>')
    return f"""<!--subvid-->
    <h2>구독 전용 · 1분 모션그래픽<small>12/6 · 주제 12개 · 주 1편 제안</small></h2>
    <div class="tip"><b>미니멀 모션그래픽 1분</b> — 무료 피드에 없는 "쓰는 법 · 순서 · 기준"만 영상으로. 도형 하나가 1분 동안 변하면서 설명해요. 주제를 고르시면 대본(내레이션 250자) · 화면 글씨 · 영상까지 만들어 드려요.</div>
    <h3>만드는 틀</h3><ol class="topics">{spec}</ol>
    <h3>12월 순서 제안</h3><ol class="plan subplan">{first}</ol>
    <h3>주제 12개</h3>{cards}
    <div class="note"><div><b>짚어 둘 것:</b> 최근 인사이트에서 구독 전용 게시물(No.03~07) 조회가 0~9였어요(구독자가 한 자릿수). 영상만 늘리면 보는 사람이 그대로예요. 매달 첫 편 앞 15초를 공개 스토리로 올려 "이런 게 매주 온다"를 보여주는 게 같이 가야 해요.</div></div>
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
