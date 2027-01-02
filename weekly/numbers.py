#!/usr/bin/env python3
"""매주 월요일 숫자 정리 (메트리쿨 답 → 글마다 한 줄 + 지난번과 비교)

  python3 weekly/numbers.py caps <작업실 index.html> <pack 폴더> <captions.json>
      캐러셀 번호와 릴스 번호를 알아내는 데 쓸 캡션 모음 만들기
  python3 weekly/numbers.py pull <대화 기록.jsonl> <새 폴더> [끝에서 읽을 MB, 기본 12]
      대화 기록에서 메트리쿨 답만 꺼내 <새 폴더>/raw_all.json
  python3 weekly/numbers.py make <새 폴더> <지난 폴더> <captions.json>
      cars.json · reels.json · days.json · aud.json, 비교 글 report.txt, 붙여 넣을 줄 paste.txt

숫자 파일은 저장소에 올리지 않아요(.work 안에만). 글 올린 시각은 UTC로 와서 9시간을 더해요."""
import sys, os, re, json, glob, math, difflib, datetime as dt

NO = ('0.0', '0', None)
GOAL = [('안전선 4.5만', 45000), ('도전 5만', 50000)]; GOAL_DAY = dt.date(2027, 1, 31)


def norm(x):
    x = re.sub(r'[“”„‟"″\'‘’`]', '', x or '')
    return re.sub(r'[\s·….,!?~%🙏👇💡📌📕①②③④⑤⑥\-—]+', '', x)


def rd(p, d):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d


def wr(p, o):
    json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)


def caps(html, pack, out):
    t = open(html, encoding='utf-8').read(); C = {}
    for p in sorted(glob.glob(os.path.join(pack, '*.json'))):
        for k, v in rd(p, {}).items():
            if isinstance(v, dict) and isinstance(v.get('cap'), str): C['c' + str(int(k))] = {'title': v.get('title', ''), 'cap': v['cap'][:600]}
    for k, ti, cap in re.findall(r"\{ key: '([^']+)'[^\n]*?title: '((?:[^'\\\n]|\\.)*)'.*?caption:\s*`((?:[^`\\]|\\.)*)`", t, re.S):
        m = re.match(r'c(\d+)$', k); C['c' + str(int(m.group(1))) if m else k] = {'title': ti.replace("\\'", "'"), 'cap': cap[:600]}
    for n, ti in re.findall(r'\[(\d+), \d+, "((?:[^"\\]|\\.)*)"', t):
        C.setdefault('c' + n, {'title': '', 'cap': ''})
        if not C['c' + n]['title']: C['c' + n]['title'] = ti.replace('\\"', '"')
    here = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'reels'); sys.path.insert(0, here)
    for p in sorted(glob.glob(os.path.join(here, 'R*.py'))):
        m = re.match(r'R(\d+)\.py$', os.path.basename(p))
        if not m: continue
        s = open(p, encoding='utf-8').read(); ti = re.search(r"['\"]?title['\"]?\s*[:=]\s*(['\"])(.*?)\1", s); g = {}
        try: exec(compile(s, p, 'exec'), {'__name__': 'x', '__file__': p}, g); r = g.get('R') or {}
        except Exception: r = {}
        C['R' + m.group(1)] = {'title': r.get('title') or (ti.group(2) if ti else ''), 'cap': (r.get('caption') or '')[:600]}
    wr(out, C); print('캡션', len(C), '· 캐러셀', sum(k[0] == 'c' and k[1:].isdigit() for k in C), '· 릴스', sum(k[0] == 'R' for k in C))


def pull(log, out, mb=12):
    n = os.path.getsize(log); calls, res = {}, []
    with open(log, 'rb') as f:
        f.seek(max(0, n - int(float(mb) * 1e6))); buf = f.read()
    for l in buf.split(b'\n'):
        if b'getAnalyticsDataByMetrics' not in l and b'tool_result' not in l: continue
        try: c = (json.loads(l).get('message') or {}).get('content')
        except Exception: continue
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_use' and 'getAnalyticsDataByMetrics' in b.get('name', ''): calls[b['id']] = b['input']
            if b.get('type') == 'tool_result' and b.get('tool_use_id') in calls:
                t = b.get('content')
                if isinstance(t, list): t = ''.join(x.get('text', '') for x in t if x.get('type') == 'text')
                try: res.append({'call': calls[b['tool_use_id']], 'data': json.loads(t)})
                except Exception: print('읽지 못한 답:', str(t)[:160])
    os.makedirs(out, exist_ok=True); wr(os.path.join(out, 'raw_all.json'), res)
    print('메트리쿨 답', len(res)); [print(' ', r['call']['from'][:10], '~', r['call']['to'][:10], r['call']['metrics'][0], len(r['data'].get('rows', [])), '줄') for r in res]


def make(new, old, capf):
    C = rd(capf, {}); J = lambda d, f, e: rd(os.path.join(d, f), e)
    P, E, D, A, S = {}, {}, {}, {}, {}
    for o in J(new, 'raw_all.json', []):
        i = 0; to = o['call']['to'][:10]
        for h in o['data'].get('headers', []):
            rows = [dict(zip(h['columns'], r)) for r in o['data']['rows'][i:i + h['rowCount']]]; i += h['rowCount']
            for r in rows:
                r = {k: v for k, v in r.items() if v is not None}
                if 'IGPO04' in r: P.setdefault(r['IGPO04'], {}).update(r)
                elif 'IGRE04' in r: E.setdefault(r['IGRE04'], {}).update(r)
                elif 'IGST02' in r: S[r.get('IGST06') or r['IGST02']] = r
                elif 'IGAG01' in r: A.setdefault(to, {})[r['IGAG01'] + r['IGAG02']] = float(r['IGAG03'])
                elif 'evdate' in r: D.setdefault(r['evdate'], {}).update({k: float(v) for k, v in r.items() if k != 'evdate' and v not in NO})
    kst = lambda s: (dt.datetime.strptime(s, '%Y%m%d%H%M%S') + dt.timedelta(hours=9)).strftime('%Y-%m-%d %H:%M')
    key = lambda u: re.sub(r'\?.*$', '', u or '')
    oc, or_ = J(old, 'cars.json', []), J(old, 'reels.json', []); oc_, or__ = {key(x['url']): x for x in oc}, {key(x['url']): x for x in or_}
    def who(text, pre):
        t = norm(text); best, sc = None, 0
        for k, v in C.items():
            if not (k.startswith(pre) and k[1:].isdigit()) or len(norm(v['cap'])) < 40: continue
            s = difflib.SequenceMatcher(None, norm(v['cap'])[:160], t[:160], autojunk=False).ratio()
            if s > sc: best, sc = k, s
        if sc >= .6: return best, round(sc, 2)
        for k, v in C.items():
            if k.startswith(pre) and k[1:].isdigit() and len(norm(v['title'])) > 9 and norm(v['title'])[:14] in t[:70]: return k, 0
        return None, round(sc, 2)
    cars, reels = dict(oc_), dict(or__)
    for r in P.values():
        f = lambda k: int(float(r.get(k, 0))); u = key(r.get('IGPO06')); o = oc_.get(u, {})
        k, sc = (None, 1) if o.get('n') or o else who(r.get('IGPO03'), 'c')
        cars[u] = {**o, 'n': o.get('n') if o else (int(k[1:]) if k else None), 'sim': o.get('sim', sc), 'd': kst(r['IGPO02']), 'views': f('IGPO28'), 'reach': f('IGPO14'), 'likes': f('IGPO13'), 'com': f('IGPO08'), 'saves': f('IGPO15'), 'shares': f('IGPO27'), 'fol': f('IGPO29'), 'url': u, 'first': (r.get('IGPO03') or o.get('first') or '').split('\n')[0][:60]}
    for r in E.values():
        f = lambda k: int(float(r.get(k, 0))); u = key(r.get('IGRE06')); o = or__.get(u, {}); g = lambda k, a: float(r[k]) if k in r else o.get(a)
        k, sc = (None, 1) if o else who(r.get('IGRE03'), 'R')
        reels[u] = {**o, 'r': o.get('r') if o else k, 'sim': o.get('sim', sc), 'd': kst(r['IGRE02']), 'views': f('IGRE23'), 'reach': f('IGRE11'), 'likes': f('IGRE10'), 'com': f('IGRE07'), 'saves': f('IGRE12'), 'shares': f('IGRE21'), 'watch': g('IGRE24', 'watch'), 'hold': g('IGRE28', 'hold'), 'skip': g('IGRE30', 'skip'), 'url': u, 'first': (r.get('IGRE03') or o.get('first') or '').split('\n')[0][:60]}
    cars = sorted(cars.values(), key=lambda a: a['d']); reels = sorted(reels.values(), key=lambda a: a['d'])
    days = {x['y']: x for x in J(old, 'days.json', [])}
    for k, v in D.items(): days[k] = {**days.get(k, {}), 'd': k[4:6] + '/' + k[6:], 'y': k, **v}
    days = [days[k] for k in sorted(days)]
    for f, o in (('cars', cars), ('reels', reels), ('days', days), ('aud', A or J(old, 'aud.json', {}))): wr(os.path.join(new, f + '.json'), o)
    report(new, cars, reels, days, A, S, oc_, or__, J(old, 'days.json', []), key)


up = lambda v: math.floor(v + .5)  # 반올림(0.5는 올림)


def report(new, cars, reels, days, A, S, oc, or_, od, key):
    L = []; w = L.append; pc = lambda a, b: a / b * 100 if b else 0; M = lambda v: f'{v / 1e4:.1f}만' if v >= 1e4 else f'{v:,}'
    D = lambda y: dt.date(int(y[:4]), int(y[4:6]), int(y[6:])); md = lambda d: f'{d.month}/{d.day}'
    fo = [(D(x['y']), int(x['IGEV01'])) for x in days if x.get('IGEV01')]; was = [(D(x['y']), int(x['IGEV01'])) for x in od if x.get('IGEV01')]
    w('■ 팔로워')
    if fo:
        d1, v1 = fo[-1]; w(f'  {md(d1)} {v1:,}명')
        if was and was[-1][0] < d1: d0, v0 = was[-1]; n = (d1 - d0).days; w(f'  지난번 {md(d0)} {v0:,}명 → {v1 - v0:+,}명 · 하루 {up((v1 - v0) / n)}명')
        elif was: w('  지난번 뒤로 새 숫자가 아직 없어요')
        if d1 < GOAL_DAY: w('  1/31까지 하루에 ' + ' · '.join(f'{a} {max(0, math.ceil((g - v1) / (GOAL_DAY - d1).days))}명' for a, g in GOAL))
    gl = [x for x in days if x.get('IGEV43') is not None and x.get('IGEV44') is not None][-7:]
    if gl: w(f'  최근 {len(gl)}일({gl[0]["d"]}~{gl[-1]["d"]}) 하루 팔로우 {up(sum(x["IGEV43"] for x in gl) / len(gl))} · 취소 {up(sum(x["IGEV44"] for x in gl) / len(gl))}')
    rc = [x for x in days if x.get('IGEV06')]; rc = rc[:-1] if rc and D(rc[-1]['y']) >= dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).date() else rc; av = lambda a: sum(x['IGEV06'] for x in a) / len(a) if a else 0
    w('■ 하루 본 사람(도달)')
    if len(rc) >= 14: w(f'  최근 7일 평균 {M(av(rc[-7:]))} ({rc[-7]["d"]}~{rc[-1]["d"]}) · 그 전 7일 {M(av(rc[-14:-7]))}'); w('  ' + ' · '.join(f'{x["d"]} {M(x["IGEV06"])}' for x in rc[-9:]))
    nc, nr = [x for x in cars if key(x['url']) not in oc], [x for x in reels if key(x['url']) not in or_]
    w(f'■ 지난번 뒤 새로 올라간 글: 캐러셀 {len(nc)} · 릴스 {len(nr)} · 스토리 {len(S)}')
    for x in nc: w(f'  {x["d"][5:]} #{x["n"] or "번호 모름"} {x["first"][:34]} | 조회 {M(x["views"])} · 공유 {pc(x["shares"], x["views"]):.2f}% · 저장 {pc(x["saves"], x["views"]):.2f}% · 팔로우 {x["fol"]}')
    for x in nr:
        h = x['hold']; sh = pc(x['shares'], x['views']); w(f'  {x["d"][5:]} {x["r"] or "번호 모름"} {x["first"][:34]} | 조회 {M(x["views"])} · 3초 넘게 {h}% {"✅60 넘음" if h and h >= 60 else "△55 넘음" if h and h >= 55 else "✕55 아래"} · 공유 {sh:.2f}% {"✅" if sh >= 1.5 else "✕1.5 아래"} · 저장 {pc(x["saves"], x["views"]):.2f}% · 평균 {x["watch"]}초 · 댓글 {x["com"]}')
    for nm, al, was_ in (('캐러셀', cars, oc), ('릴스', reels, or_)):
        g = sorted(((x['views'] - was_[key(x['url'])]['views'], x) for x in al if key(x['url']) in was_), key=lambda a: -a[0])[:6]; g = [a for a in g if a[0] > 0]
        if g: w(f'■ 지난번보다 많이 늘어난 {nm}'); [w(f'  +{M(a)} {("#" + str(x["n"])) if "n" in x else x["r"]} {x["first"][:30]} (지금 {M(x["views"])})') for a, x in g]
    for y in sorted({x['d'][:7] for x in cars + reels}):
        c, r = [x for x in cars if x['d'][:7] == y], [x for x in reels if x['d'][:7] == y]; w(f'■ {y} 캐러셀 {len(c)}편 조회 {M(sum(x["views"] for x in c))} · 릴스 {len(r)}편 조회 {M(sum(x["views"] for x in r))} · 글에서 바로 팔로우 {sum(x["fol"] for x in c)}명')
    t7 = [x for x in cars if (x['n'] or 0) >= 114]; w(f'■ #114부터 공유율 0.2% 넘은 편: {sum(pc(x["shares"], x["views"]) >= .2 for x in t7)}/{len(t7)} · ' + ' · '.join(f'#{x["n"]} {pc(x["shares"], x["views"]):.2f}' for x in t7))
    wm = ''
    if A:
        a = A[sorted(A)[-1]]; fm = sum(v for k, v in a.items() if k.endswith('F')); m = sum(v for k, v in a.items() if k.endswith('M')); tot = sum(a.values()); ag = {}
        for k, v in a.items(): ag[k[:-1]] = ag.get(k[:-1], 0) + v
        wm = f'{fm / (fm + m) * 100:.1f}%'; w(f'■ 여성 {wm} (성별을 아는 {fm + m:,.0f}명) · ' + ' · '.join(f'{k} {v / tot * 100:.1f}%' for k, v in sorted(ag.items())))
    un = [x['url'] for x in cars + reels if not (x.get('n') or x.get('r'))]; w(f'■ 번호를 못 붙인 글 {len(un)}개 (구독 미리보기 · 공지 포함)')
    open(os.path.join(new, 'report.txt'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L))
    ins = {x['n']: [x['views'], x['shares'], x['saves'], x['fol']] for x in cars if x.get('n') and x['n'] >= 37}
    dec = [x for x in days if x['y'] >= '20261201' and x.get('IGEV06')]
    with open(os.path.join(new, 'paste.txt'), 'w', encoding='utf-8') as f:
        f.write('const INS = {' + ','.join(f'{k}:{json.dumps(v, separators=(",", ":"))}' for k, v in sorted(ins.items())) + '}\n\n')
        f.write('const REACH = [' + ', '.join(str(int(x['IGEV06'])) for x in dec) + ']  // ' + (f'{dec[0]["d"]}~{dec[-1]["d"]}' if dec else '') + '\n\n')
        f.write('FOL: ' + ', '.join(f"['{md(a)}', {b}]" for a, b in fo) + '\n\n여성: ' + wm + '\n\n릴스 줄:\n')
        for x in reels: f.write(f"['{int(x['d'][5:7])}/{int(x['d'][8:10])}', '{x['r']}', …, '올림 · {M(x['views'])} · 공유율 {pc(x['shares'], x['views']):.1f}% · 3초 {x['hold'] and round(x['hold'])}%']  {x['d'][11:]}\n")


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('caps', 'pull', 'make'): sys.exit(__doc__)
    globals()[a[0]](*a[1:])
