"""예전 캐러셀을 편마다 파일 하나로 묶어요. 묶음은 작업실의 보관 공간에 따로 넣어요 (까닭과 순서는 README.md).
  python3 make.py <작업실 폴더>   예) python3 carousel/archive/make.py .work/dl
만드는 것: pack/cNNN.json (그림 전부 + 캡션 + 고정 댓글) · img/cNN_MM.mp4 (영상 장) · img/covers.jpg (표지 모음) · arc.js (저장 탭 목록)
글자형(#1~#33)은 세 편씩, 사진형(#34~)은 한 편씩 묶어요."""
import base64, io, json, math, os, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import data as d

EARLY = 33           # 여기까지는 글자형(가벼움) → 세 편씩
CW, CH, COLS = 160, 200, 10  # 표지 모음 칸
pack_of = lambda n: f'pack/c{(n - 1) // 3 * 3 + 1:03d}.json' if n <= EARLY else f'pack/c{n:03d}.json'

def jpg(path, early):
    b = io.BytesIO()
    im = Image.open(path).convert('RGB')
    if im.size != (1080, 1350): im = im.resize((1080, 1350), Image.LANCZOS)
    im.save(b, 'JPEG', quality=86, subsampling=0 if early else 2, optimize=True, progressive=True)
    return b.getvalue()

def one(a):
    f, ns, out = a
    j = {}
    for n in ns:
        cap, pin = d.text(n)
        j[str(n)] = dict(cap=cap, pin=pin, img=['data:image/jpeg;base64,' + base64.b64encode(jpg(os.path.join(d.C, s), n <= EARLY)).decode() for s in d.slides(n)])
    p = os.path.join(out, f); t = json.dumps(j, ensure_ascii=False, separators=(',', ':'))
    open(p, 'w', encoding='utf-8').write(t)
    return f, len(t.encode())

def covers(out, last):
    o = Image.new('RGB', (CW * COLS, CH * math.ceil(last / COLS)), (20, 20, 22))
    for n in range(1, last + 1):
        im = Image.open(os.path.join(d.C, d.slides(n)[0])).convert('RGB').resize((CW, CH), Image.LANCZOS)
        o.paste(im, ((n - 1) % COLS * CW, (n - 1) // COLS * CH))
    p = os.path.join(out, 'img', 'covers.jpg'); o.save(p, quality=80, optimize=True, progressive=True)
    return os.path.getsize(p)

if __name__ == '__main__':
    out = sys.argv[1]; last = int(sys.argv[2]) if len(sys.argv) > 2 else 120
    os.makedirs(os.path.join(out, 'pack'), exist_ok=True)
    g = {}
    for n in range(1, d.LAST + 1): g.setdefault(pack_of(n), []).append(n)
    with ProcessPoolExecutor() as ex: R = list(ex.map(one, [(f, ns, out) for f, ns in g.items()]))
    vids = [(n, i) for n in range(1, d.LAST + 1) for i in d.videos(n)]
    for n, i in vids: shutil.copyfile(os.path.join(d.C, f'c{n}_slide_{i:02d}.mp4'), os.path.join(out, 'img', f'c{n}_{i:02d}.mp4'))
    cv = covers(out, last)
    js = []
    for n in range(1, d.LAST + 1):
        r = [n, len(d.slides(n)), d.TITLE[n], d.when(n), 0 if n in d.NOREC else 1, d.videos(n), d.NOTE.get(n, '')]
        while r and r[-1] in ('', [], None): r.pop()
        js.append('  ' + json.dumps(r, ensure_ascii=False))
    open(os.path.join(out, 'arc.js'), 'w', encoding='utf-8').write(',\n'.join(js))
    big = max(R, key=lambda x: x[1])
    print(f'묶음 {len(R)}개 · {sum(x[1] for x in R) / 1e6:.0f}MB · 가장 큰 것 {big[0]} {big[1] / 1e6:.1f}MB · 영상 {len(vids)}개 · 표지 모음 {cv / 1000:.0f}KB')
