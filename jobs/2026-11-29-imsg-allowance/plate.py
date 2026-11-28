"""실제 사진(손에 든 폰, 초록 화면) 위에 우리 화면을 끼워 넣는다. 손·폰·조명·배경은 진짜 사진 그대로.
바탕: Pexels 무료 사진(src/plate_<n>.jpg). 사용: python3 plate.py <바탕번호> s1 s2
- 초록 영역을 찾아 네 모서리를 잡고 화면을 원근 변형해 넣음(서브픽셀 모아레 포함)
- 초록 화면의 밝기 얼룩(반사·그늘)을 그대로 곱해 넣어 실제 빛이 화면 위에 남게 함
- 화면이 프레임을 거의 채우도록 4:5로 바짝 잘라냄(wamoyaaa 구도)"""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
rng = np.random.default_rng(3)


def green_mask(a):
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV)
    m = ((hsv[..., 0] > 35) & (hsv[..., 0] < 90) & (hsv[..., 1] > 70) & (hsv[..., 2] > 60)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    return ((lab == k) * 255).astype(np.uint8)


def corners(m):
    cnt = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea).reshape(-1, 2).astype(np.float32)
    # 각 방향으로 가장 먼 점 → 둥근 모서리라 안쪽으로 들어가므로 직선 맞춤으로 보정
    hull = cv2.convexHull(cnt).reshape(-1, 2)
    for eps in np.linspace(0.005, 0.08, 60):
        ap = cv2.approxPolyDP(hull, eps * cv2.arcLength(hull, True), True).reshape(-1, 2)
        if len(ap) == 4:
            break
    # 네 변을 윤곽 점들로 직선 맞춤해 교점을 진짜 모서리로
    ap = order(ap.astype(np.float32))
    lines = []
    for i in range(4):
        p, q = ap[i], ap[(i + 1) % 4]
        d = q - p; L = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / L
        t = ((cnt - p) @ d) / L ** 2; dist = np.abs((cnt - p) @ nrm)
        sel = cnt[(t > 0.2) & (t < 0.8) & (dist < 12)]
        vx, vy, x0, y0 = cv2.fitLine(sel, cv2.DIST_HUBER, 0, 0.01, 0.01).ravel()
        lines.append((np.array([x0, y0]), np.array([vx, vy])))
    pts = []
    for i in range(4):
        (p1, d1), (p2, d2) = lines[i - 1], lines[i]
        A = np.array([d1, -d2]).T; s = np.linalg.solve(A, p2 - p1)
        pts.append(p1 + s[0] * d1)
    return order(np.array(pts, np.float32))


def order(p):
    c = p.mean(0); ang = np.arctan2(p[:, 1] - c[1], p[:, 0] - c[0])
    p = p[np.argsort(ang)]  # 시계방향(y 아래) 정렬, 왼위부터
    i = np.argmin(p.sum(1)); return np.roll(p, -i, 0)


def subpixel(a):
    h, w, _ = a.shape; big = np.zeros((h * 3, w * 3, 3), np.uint8)
    for c in range(3):
        big[0::3, c::3, c] = a[..., c]; big[1::3, c::3, c] = a[..., c]; big[2::3, c::3, c] = (a[..., c] * 0.55).astype(np.uint8)
    return big


def run(plate, names):
    P = np.asarray(Image.open(os.path.join(HERE, "src", f"plate_{plate}.jpg")).convert("RGB"))
    s = 2000 / max(P.shape[:2])
    if s < 1: P = cv2.resize(P, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    m = green_mask(P); q = corners(m)
    # 화면 비율 확인(아이폰 세로 0.46)
    wq = (np.linalg.norm(q[1] - q[0]) + np.linalg.norm(q[2] - q[3])) / 2; hq = (np.linalg.norm(q[3] - q[0]) + np.linalg.norm(q[2] - q[1])) / 2
    print("green quad", q.round(1).tolist(), "aspect", round(wq / hq, 3))
    alpha = cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 1.0).astype(np.float32)[..., None] / 255
    # 초록 화면의 밝기 얼룩 → 반사·그늘 맵
    g = P[..., 1].astype(np.float32); gm = g[m > 0]
    shade = np.clip(cv2.GaussianBlur(g, (0, 0), 6) / np.median(gm), 0.6, 1.5)[..., None]
    spec = np.clip((P.astype(np.float32).min(2) - np.percentile(P[m > 0].min(1), 50)), 0, 255)[..., None]  # 초록에 없는 흰 반사
    for name in names:
        scr = np.asarray(Image.open(os.path.join(HERE, "out", f"screen_{name}.png")).convert("RGB"))
        big = cv2.GaussianBlur(subpixel(scr), (0, 0), 1.3)
        sh, sw = scr.shape[:2]
        src = np.float32([[0, 0], [sw * 3, 0], [sw * 3, sh * 3], [0, sh * 3]])
        M = cv2.getPerspectiveTransform(src, q)
        warped = cv2.warpPerspective(big, M, (P.shape[1], P.shape[0]), flags=cv2.INTER_LINEAR).astype(np.float32) * 3.2
        warped = np.minimum(warped, 255) * 0.9 + 12
        lit = np.minimum(warped * shade + spec * 0.6, 255)
        out = P.astype(np.float32) * (1 - alpha) + lit * alpha
        # 초록 번짐 제거: 화면 가장자리 띠에서 G를 R·B 평균 이상 못 넘게
        band = (cv2.dilate(m, np.ones((25, 25), np.uint8)) > 0) & ~(cv2.erode(m, np.ones((25, 25), np.uint8)) > 0)  # 화면 가장자리 띠만
        r, gg, bb = out[..., 0], out[..., 1], out[..., 2]
        cyan = band & (np.maximum(gg, bb) > r + 12)
        k = np.minimum(r, np.minimum(gg, bb))
        for c in range(3):
            out[..., c] = np.where(cyan, k * [1.0, 0.98, 1.02][c], out[..., c])
        # 4:5로 바짝: 화면 폭이 프레임의 ~88%, 위쪽은 화면 위 끝 살짝 위부터
        x0, x1 = q[:, 0].min(), q[:, 0].max(); y0 = q[:, 1].min()
        cw = (x1 - x0) / 0.88; ch = cw * H / W
        cx = (x0 + x1) / 2; top = max(0, y0 - 0.04 * ch)
        bx = int(max(0, min(P.shape[1] - cw, cx - cw / 2)))
        crop = out[int(top):int(top + ch), bx:int(bx + cw)]
        img = cv2.resize(crop, (W, int(round(crop.shape[0] * W / crop.shape[1]))), interpolation=cv2.INTER_AREA)
        if img.shape[0] < H:  # 사진이 모자라면 아래를 사진 그대로 이어 붙이지 않고 그냥 위로 맞춤
            img = cv2.copyMakeBorder(img, 0, H - img.shape[0], 0, 0, cv2.BORDER_REPLICATE)
        img = img[:H]
        img += rng.normal(0, 2.5, img.shape)
        pil = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.0, 30, 2))
        p = os.path.join(HERE, "out", f"p{plate}_{name}.jpg"); pil.save(p, quality=87); print(p)


run(sys.argv[1], sys.argv[2:] or ["s1", "s2"])
