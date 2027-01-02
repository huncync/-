# 배경에 읽히는 이름 · 전화번호만 지우기 (1/1) · 사람은 없는 사진 2장 · 나머지 화소는 그대로
# python3 clean_signs.py → p116n/src_03.jpg (#116 3장: 아파트 이름 · 구 이름) · p119n/src_05.jpg (#119 5장: 가게 간판)
import cv2, numpy as np
from PIL import Image, ImageOps
rng = np.random.default_rng(7)
load = lambda p: np.asarray(ImageOps.exif_transpose(Image.open(p)).convert('RGB'))[:, :, ::-1].copy()

def wipe(im, box, dark=True, t=9, k=41, grow=2, keep=None, grain=2.0):
    """box(x0,y0,x1,y1) 안에서 바탕보다 어두운(밝은) 글씨만 골라 바탕으로 메움. keep = 남길 화소(전선)"""
    x0, y0, x1, y1 = box; p = 30; X0, Y0, X1, Y1 = max(0, x0 - p), max(0, y0 - p), min(im.shape[1], x1 + p), min(im.shape[0], y1 + p)
    z = im[Y0:Y1, X0:X1]; g = cv2.cvtColor(z, cv2.COLOR_BGR2GRAY); bg = cv2.medianBlur(g, k).astype(int); d = (bg - g) if dark else (g.astype(int) - bg)
    m = np.zeros(g.shape, np.uint8); a, b = slice(y0 - Y0, y1 - Y0), slice(x0 - X0, x1 - X0); m[a, b] = (d[a, b] > t) * 255
    if keep is not None: m[keep[Y0:Y1, X0:X1]] = 255
    m = cv2.dilate(m, np.ones((grow * 2 + 1,) * 2, np.uint8)); f = cv2.inpaint(z, m, 5, cv2.INPAINT_TELEA).astype(np.float32)
    f += rng.normal(0, grain, g.shape)[..., None]; s = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), .8)[..., None]
    im[Y0:Y1, X0:X1] = np.clip(z * (1 - s) + f * s, 0, 255).astype(np.uint8)

# ① #116 3장
o = load('p39/src_13.jpg'); im = o.copy(); g = cv2.cvtColor(o, cv2.COLOR_BGR2GRAY)
P = [(789.2, 1008), (852.4, 1111.4), (877.3, 1161.2), (904.1, 1211), (930.9, 1253.2), (999.8, 1337.4)]   # 글씨 위를 지나는 전선
ys = np.arange(1120, 1300); xs = np.interp(ys, [p[1] for p in P], [p[0] for p in P]); fx = []
for y, x in zip(ys, xs):
    c = np.arange(int(round(x)) - 6, int(round(x)) + 7); fx.append(c[np.argmin(g[y, c].astype(int) + np.abs(c - x) * 1.5)])
fx = np.polyval(np.polyfit(ys, fx, 3), ys); wire = np.zeros(g.shape, bool); band = np.zeros(g.shape, np.float32)
for y, x in zip(ys, fx):
    c = np.arange(int(x) - 5, int(x) + 7); band[y, c] = np.maximum(band[y, c], np.clip(2.6 - np.abs(c - x), 0, 1)); wire[y, c] |= np.abs(c - x) < 3.2
for b in ((860, 1146, 955, 1190), (876, 1206, 952, 1242), (884, 1245, 936, 1280)): wipe(im, b, keep=wire & (np.arange(g.shape[0])[:, None] >= b[1]) & (np.arange(g.shape[0])[:, None] < b[3]))
w = band[..., None]; im = (im * (1 - w) + o * w).astype(np.uint8)                                      # 전선은 원본 그대로 다시 얹음
wipe(im, (680, 1190, 722, 1221)); wipe(im, (896, 1554, 940, 1583), t=7); wipe(im, (1168, 1791, 1212, 1806), t=14, k=31, grow=1)
Image.fromarray(im[:, :, ::-1]).save('p116n/src_03.jpg', quality=93)
# ② #119 5장
im = load('p39/src_14.jpg'); wipe(im, (484, 1503, 592, 1610), dark=False, t=7, k=61, grow=2, grain=1.5)
Image.fromarray(im[:, :, ::-1]).save('p119n/src_05.jpg', quality=93); print('ok')
