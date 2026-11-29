"""ㅋㅋ상회 채팅 캡처형 기본 틀: '폰 든 손' 바탕 사진(초록 #00FF00 화면)에 화면 렌더를 끼워 넣는다.
바탕: assets/phone_base/base01.png (2026-11-29 사용자 승인, 폰 위쪽·다이내믹 아일랜드 보이고 아래는 잘린 클로즈업)
화면: 1206x2622 아이폰 화면 렌더(상태바 포함). 예) jobs/2026-11-29-imsg-allowance/out/screen_s1.png

사용: python3 scripts/phone_photo.py <화면.png> <출력.jpg> [--base assets/phone_base/base01.png]

- 초록 영역의 위·왼·오른 가장자리를 직선으로 맞춰 화면 위쪽 두 모서리와 기울기를 구하고,
  아래는 프레임 밖이므로 아이폰 화면 비율(1206:2622)로 아래 모서리를 연장한다.
- 다이내믹 아일랜드·테두리·손가락은 바탕 사진 그대로(초록이 아닌 곳은 안 건드림).
- 화면 모아레(서브픽셀 격자)와 유리 반사는 '살짝'만.
"""
import argparse, os
import numpy as np, cv2
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCR_AR = 2622 / 1206  # 화면 세로/가로


def green_mask(a):
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
    m = ((hsv[..., 0] > 35) & (hsv[..., 0] < 90) & (hsv[..., 1] > 90) & (hsv[..., 2] > 80)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    m = ((lab == k) * 255).astype(np.uint8)
    # 다이내믹 아일랜드 같은 구멍은 메운 '화면 전체' 마스크도 따로
    full = m.copy(); cnts = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    cv2.drawContours(full, cnts, -1, 255, -1)
    return m, full


def fit(pts):
    vx, vy, x0, y0 = cv2.fitLine(np.float32(pts), cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
    return np.array([x0, y0]), np.array([vx, vy])


def meet(l1, l2):
    (p1, d1), (p2, d2) = l1, l2
    s = np.linalg.solve(np.array([d1, -d2]).T, p2 - p1)
    return p1 + s[0] * d1


def screen_quad(full):
    h, w = full.shape
    ys, xs = np.nonzero(full)
    y0, y1 = ys.min(), ys.max(); x0, x1 = xs.min(), xs.max()
    # 왼·오른 가장자리: 둥근 모서리를 피해 화면 높이의 위 25%~아래 끝-10px
    rows = range(int(y0 + 0.25 * (y1 - y0)), y1 - 10, 4)
    L = [(np.argmax(full[r] > 0), r) for r in rows]
    R = [(w - 1 - np.argmax(full[r, ::-1] > 0), r) for r in rows]
    cols = range(int(x0 + 0.3 * (x1 - x0)), int(x1 - 0.3 * (x1 - x0)), 4)
    T = [(c, np.argmax(full[:, c] > 0)) for c in cols]
    lL, lR, lT = fit(L), fit(R), fit(T)
    tl, tr = meet(lT, lL), meet(lT, lR)
    wtop = np.linalg.norm(tr - tl)
    dL = lL[1] * np.sign(lL[1][1]); dR = lR[1] * np.sign(lR[1][1])
    bl, br = tl + dL * wtop * SCR_AR, tr + dR * wtop * SCR_AR
    return np.float32([tl, tr, br, bl])


def subpixel(a):
    h, w, _ = a.shape; big = np.zeros((h * 3, w * 3, 3), np.uint8)
    for c in range(3):
        big[0::3, c::3, c] = a[..., c]; big[1::3, c::3, c] = a[..., c]; big[2::3, c::3, c] = (a[..., c] * 0.6).astype(np.uint8)
    return big


def compose(screen_path, out_path, base_path, seed=7):
    rng = np.random.default_rng(seed)
    P = np.asarray(Image.open(base_path).convert("RGB"))
    H, W = P.shape[:2]
    m, full = green_mask(P)
    q = screen_quad(full)
    scr = np.asarray(Image.open(screen_path).convert("RGB"))
    sh, sw = scr.shape[:2]
    # 모아레 살짝: 서브픽셀 격자를 강하게 흐린 뒤 원래 화면과 섞음
    big = cv2.GaussianBlur(subpixel(scr), (0, 0), 1.6).astype(np.float32) * 2.9
    plain = cv2.resize(scr, (sw * 3, sh * 3), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    big = np.clip(plain * 0.6 + np.minimum(big, 255) * 0.4, 0, 255).astype(np.uint8)
    src = np.float32([[0, 0], [sw * 3, 0], [sw * 3, sh * 3], [0, sh * 3]])
    warped = cv2.warpPerspective(big, cv2.getPerspectiveTransform(src, q), (W, H), flags=cv2.INTER_AREA).astype(np.float32)
    warped = warped * 0.93 + 9  # 화면을 찍으면 검정이 살짝 뜬다

    # 유리 반사 살짝: 사선 광택 + 위쪽 넓은 번짐
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sheen = np.clip(1 - np.abs((xx * 0.8 + yy) - 0.55 * (W + H)) / (0.35 * H), 0, 1) ** 2 * 10
    glow = np.exp(-(((xx - 0.72 * W) / (0.45 * W)) ** 2 + ((yy - 0.18 * H) / (0.3 * H)) ** 2)) * 8
    warped += (sheen + glow)[..., None] * np.array([1.0, 0.98, 0.95])

    alpha = cv2.GaussianBlur(m, (0, 0), 0.9).astype(np.float32)[..., None] / 255
    out = P.astype(np.float32) * (1 - alpha) + np.minimum(warped, 255) * alpha
    # 초록 번짐 제거(화면 가장자리·아일랜드 둘레 띠만)
    edge = cv2.dilate(m, np.ones((11, 11), np.uint8)) & ~cv2.erode(m, np.ones((11, 11), np.uint8))
    r, g, b = out[..., 0], out[..., 1], out[..., 2]
    spill = ((edge > 0) | ((full > 0) & (m == 0))) & (g > np.maximum(r, b) + 4)  # 아일랜드 안쪽 초록기도
    out[..., 1] = np.where(spill, np.maximum(r, b), g)
    isl = ((full > 0) & (m == 0))[..., None]
    out = np.where(isl, out * 0.55, out)  # 아일랜드는 화면보다 더 검게

    out += rng.normal(0, 2.2, out.shape)
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((1080, round(1080 * H / W)), Image.LANCZOS)
    if img.height > 1350:
        img = img.crop((0, 0, 1080, 1350))
    img = img.filter(ImageFilter.UnsharpMask(1.0, 25, 2))
    img.save(out_path, quality=90)
    print(out_path, "quad", q.round(1).tolist())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("screen"); ap.add_argument("out")
    ap.add_argument("--base", default=os.path.join(ROOT, "assets/phone_base/base01.png"))
    a = ap.parse_args()
    compose(a.screen, a.out, a.base)
