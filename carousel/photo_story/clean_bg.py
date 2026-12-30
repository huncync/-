# 배경에 적힌 가게 이름만 지워요 (사람은 건드리지 않음) — 벽의 밝기는 주변에서 이어 붙이고, 벽의 거친 결은 옆 벽에서 가져와요
# from clean_bg import fill;  fill(im, mask, (x0, y0, x1, y1), avoid)
#   mask 지울 곳(255) · (x0…) 결을 가져올 빈 벽 · avoid 사람(머리카락 · 귀 · 옷) — 밝기를 가져오지도, 덧칠하지도 않아요
import cv2, numpy as np
def fill(im, mask, wall, avoid=None, keep=True, down=6, blur=5, grow=13):  # keep=False: 머리카락처럼 경계가 부드러워야 할 때
    h, w = im.shape[:2]; f = im.astype(np.float32)
    area = lambda m: (cv2.resize(m, (w // down, h // down), interpolation=cv2.INTER_AREA) > 0).astype(np.uint8) * 255
    ms = area(cv2.dilate(mask, np.ones((down * 2 + 1,) * 2, np.uint8)))
    if avoid is not None: ms = np.maximum(ms, area(cv2.dilate(avoid, np.ones((25, 25), np.uint8))))
    low = cv2.inpaint(cv2.resize(im, (w // down, h // down), interpolation=cv2.INTER_AREA), ms, 5, cv2.INPAINT_TELEA)
    low = cv2.resize(cv2.GaussianBlur(low, (0, 0), 1.6), (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    x0, y0, x1, y1 = wall; p = f[y0:y1, x0:x1]; n = p - cv2.GaussianBlur(p, (0, 0), blur)      # 벽의 결
    big = cv2.dilate(mask, np.ones((grow, grow), np.uint8)); ys, xs = np.where(big > 0)
    a, b, c, d = max(0, xs.min() - 12), max(0, ys.min() - 12), min(w, xs.max() + 13), min(h, ys.max() + 13)
    H, W = d - b, c - a
    n = cv2.copyMakeBorder(n, 0, max(0, H - n.shape[0]), 0, max(0, W - n.shape[1]), cv2.BORDER_REFLECT)[:H, :W]
    new = f.copy(); new[b:d, a:c] = low[b:d, a:c] + n
    k = cv2.GaussianBlur(big.astype(np.float32) / 255, (0, 0), 3.2)                              # 가장자리는 부드럽게
    if keep: k[mask > 0] = 1
    if keep and avoid is not None: k[(avoid > 0) & (mask == 0)] = 0
    k = k[..., None]
    return np.clip(f * (1 - k) + new * k, 0, 255).astype(np.uint8)
