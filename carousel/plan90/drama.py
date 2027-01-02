# 작업실 "드라마" 탭 (12/6) — 힉스필드 AI 인플루언서 시리즈 「그 남자의 속마음」 · 데이터는 reels/drama/s1.py · python3 drama.py <index.html>
import html, sys, importlib.util
e = html.escape
sp = importlib.util.spec_from_file_location('dr1', '/home/user/-/reels/drama/s1.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
STATUS = {}  # 화 → 진행 상황 (예: 'EP.1': '✅ 12/9 업로드 · 3일 12만') — 지훈님이 알려주면 채워요

def build():
    chars = ''.join(f'<h3>{e(n)}</h3><div class="row"><button class="btn gold" data-ct="drc{i}">복사</button></div><pre id="drc{i}">{e(p)}</pre>' for i, (n, p) in enumerate(S.CHARS))
    places = ''.join(f'<li>{e(x)}</li>' for x in S.PLACES)
    rules = ''.join(f'<li><span class="n">{i}</span><span class="t"><b>{e(a)}</b><br><span class="dim">{e(b)}</span></span><span></span></li>' for i, (a, b) in enumerate(S.RULES, 1))
    over = ''.join(f'<li><span class="d">{e(n)}</span><span class="m"><b>{e(t)}</b><em>{e(conf)}</em><em style="color:#7fd8c8">끝 → {e(end)}</em>'
                   + (f'<em>{e(STATUS[n])}</em>' if n in STATUS else '') + '</span></li>' for n, t, conf, narr, cuts, end, pin, cap, tg in S.EPS)
    eps = ''
    for k, ep in enumerate(S.EPS):
        n, t, conf, narr, cuts, end, pin, cap, tg = ep
        rows = ''
        allp = []
        for j, (tm, scene, sub, pr) in enumerate(cuts):
            full = pr + '. ' + S.STYLE
            allp.append(f'[{n} · 컷 {j+1} · {tm}]\n{full}')
            rows += (f'<div class="sc"><div class="st">{e(tm)} <b>컷 {j+1}</b></div><div class="sl">{e(scene)}</div>'
                     + (f'<div class="sn">자막: {e(sub)}</div>' if sub else '<div class="sn">자막 없음 · 0.5초 검은 화면</div>')
                     + f'<div class="row"><button class="btn" data-ct="dr{k}_{j}">프롬프트 복사</button></div><pre id="dr{k}_{j}">{e(full)}</pre></div>')
        script = f'[0~3초 내레이션 · 지훈님]\n{narr}\n\n' + '\n'.join(f'[{tm}] 자막: {sub or "(없음 · 검은 화면)"}' for tm, scene, sub, pr in cuts) + f'\n\n[끝 자막] {end}'
        if n == 'EP.8': script += f'\n\n[컷 3 위 내레이션 · 지훈님]\n{S.FINALE}'
        eps += (f'<details class="pc"><summary><b>{e(n)}</b> · {e(t)}' + (f' <span class="dim">{e(STATUS[n])}</span>' if n in STATUS else '') + '</summary><div style="padding:0 12px 12px">'
                f'<p class="lead">{e(conf)}<br><b>첫 3초 (지훈님 목소리):</b> {e(narr)}<br><b>끝 자막:</b> <span style="color:#7fd8c8">{e(end)}</span></p>'
                f'<div class="row"><button class="btn gold" data-ct="drs{k}">대본 복사</button><button class="btn" data-ct="dra{k}">프롬프트 4개 한 번에</button>'
                f'<button class="btn" data-ct="drp{k}">캡션 복사</button><button class="btn" data-ct="drn{k}">고정 댓글 복사</button></div>'
                f'<pre id="drs{k}" hidden>{e(script)}</pre><pre id="dra{k}" hidden>{e(chr(10).join(allp))}</pre>'
                f'<div class="scs">{rows}</div>'
                f'<div class="pl">캡션</div><pre id="drp{k}">{e(S.caption(ep))}</pre><div class="pl">고정 댓글</div><pre id="drn{k}">{e(pin)}</pre></div></details>')
    return f"""
    <style>#p-drama pre{{white-space:pre-wrap;word-break:break-word}}</style>
    <div class="tip"><b>{e(S.TITLE)} · 시즌 1 · 8화</b> — {e(S.ONE)} 힉스필드로 두 사람(AI 인플루언서)을 만들고, 화마다 4컷(15초 안팎)을 뽑아 편집해요. {e(S.SCHEDULE)}</div>
    <h2>1. 인물 먼저<small>한 번 만들고 시드 고정 · 모든 컷에서 참조</small></h2>{chars}
    <h3>고정 장소</h3><ol class="pc-notes">{places}</ol>
    <h2>2. 8화 한눈에<small>매 화 끝 = 궁금증 · 다음 화 첫 3초 = 답</small></h2>
    <ol class="plan subplan">{over}</ol>
    <h2>3. 화별 제작<small>컷별 프롬프트 · 자막 · 내레이션 · 캡션 · 고정 댓글</small></h2>
    <p class="lead">프롬프트 끝에 공통 스타일이 붙어 있어요. 화면 속 글자(카톡 · 알림)는 편집에서 얹어요.</p>
    {eps}
    <h2>4. 규칙</h2><ol class="topics">{rules}</ol>
    <div class="note"><div><b>진행 기록:</b> 화마다 만들고 올린 날 · 조회수를 알려주시면 위 목록에 적어 두고, 3화 결과로 이어 갈지 · 편집 방식을 바꿀지 판단해요.</div></div>
"""

if __name__ == '__main__':
    F = sys.argv[1]; t = open(F, encoding='utf-8').read()
    if 'id="tab-drama"' not in t:
        a = '    <button class="tab" role="tab" id="tab-story"'
        assert t.count(a) == 1
        t = t.replace(a, '    <button class="tab" role="tab" id="tab-drama" aria-controls="p-drama" aria-selected="false">드라마</button>\n' + a)
        a = '  <section class="panel" id="p-story"'
        assert t.count(a) == 1
        t = t.replace(a, '  <section class="panel" id="p-drama" role="tabpanel" aria-labelledby="tab-drama" hidden>\n  </section>\n' + a)
    a = t.index('<section class="panel" id="p-drama"'); a2 = t.index('>', a) + 1; b = t.index('</section>', a)
    t = t[:a2] + build() + '\n  ' + t[b:]
    open(F, 'w', encoding='utf-8').write(t)
    print('drama ok')
