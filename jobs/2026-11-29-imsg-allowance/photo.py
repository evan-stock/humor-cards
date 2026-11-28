"""화면 렌더(out/screen_<장>.png)를 '폰 화면을 다른 폰으로 찍은 사진'처럼 합성. AI 그림 없음.
@wamoyaaa 상위작 기준: 화면이 프레임을 거의 꽉 채우고(좌우 테두리만 살짝), 약간 기울고, 아래는 잘림.
진짜 같아 보이는 핵심: 화면 픽셀(RGB 서브픽셀) 격자를 그대로 찍어 생기는 모아레, 들뜬 검정, 천장 조명 반사, 아래로 갈수록 살짝 흐린 초점, 어두운 곳 노이즈.
사용: python3 photo.py s1 s2  (같은 각도·조명으로 여러 장)"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
rng = np.random.default_rng(11)

# 출력 위의 화면 네 모서리(왼위, 오른위, 오른아래, 왼아래). 아래쪽은 프레임 밖으로 나감.
QUAD = [(92, 64), (1000, 40), (1046, 2010), (58, 2046)]


def coeffs(dst, src):
    """PIL PERSPECTIVE: 출력 좌표(dst) → 입력 좌표(src)"""
    A, b = [], []
    for (X, Y), (x, y) in zip(dst, src):
        A += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y], [0, 0, 0, X, Y, 1, -y * X, -y * Y]]
        b += [x, y]
    return np.linalg.solve(np.array(A, float), np.array(b, float))


def subpixel(img):
    """각 화소를 3x3 서브픽셀(R|G|B 세로줄 + 아래 틈)로 펼친다 → 찍으면 모아레가 저절로 생김."""
    a = np.asarray(img.convert("RGB"))
    h, w, _ = a.shape
    big = np.zeros((h * 3, w * 3, 3), np.uint8)
    for c in range(3):
        big[0::3, c::3, c] = a[..., c]
        big[1::3, c::3, c] = a[..., c]
        big[2::3, c::3, c] = (a[..., c] * 0.55).astype(np.uint8)
    return Image.fromarray(big)


def shoot(name):
    scr = Image.open(os.path.join(HERE, "out", f"screen_{name}.png")).convert("RGB")
    sw, sh = scr.size
    # 화면 둥근 모서리
    m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw - 1, sh - 1), 150, fill=255)
    scr = Image.composite(scr, Image.new("RGB", (sw, sh)), m)
    big = subpixel(scr).filter(ImageFilter.GaussianBlur(1.15))  # 렌즈 번짐(모아레 세기 조절)
    S = 3
    src = [(0, 0), (sw * S, 0), (sw * S, sh * S), (0, sh * S)]
    shot = big.transform((W, H), Image.PERSPECTIVE, coeffs(QUAD, src), Image.BILINEAR)
    mask = m.resize((sw * S, sh * S)).transform((W, H), Image.PERSPECTIVE, coeffs(QUAD, src), Image.BILINEAR)
    # 서브픽셀 틈 때문에 어두워진 밝기 되돌림 + 들뜬 검정 + 살짝 차가운 화면색
    a = np.asarray(shot).astype(np.float32) * 3.3
    a = np.minimum(a, 255) * 0.9 + np.array([11, 12, 15], np.float32)

    # 천장 조명 반사(화면 오른쪽 위 큰 번짐) + 사선 광택
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    blob = np.exp(-(((xx - 760) / 260) ** 2 + ((yy - 300) / 200) ** 2)) * 34
    sheen = np.clip(1 - np.abs((xx * 0.55 + yy) - 900) / 420, 0, 1) * 9
    a += (blob + sheen)[..., None] * np.array([1.0, 0.97, 0.9])

    # 폰 몸통(검은 테두리) + 배경(어두운 책상)
    bg = np.zeros((H, W, 3), np.float32) + np.array([74, 64, 56])
    bg += ((xx / W) * 30)[..., None] - ((yy / H) * 10)[..., None]
    body = Image.new("L", (W, H), 0)
    q = QUAD; pad = 26
    ImageDraw.Draw(body).polygon([(q[0][0] - pad, q[0][1] - pad), (q[1][0] + pad, q[1][1] - pad), (q[2][0] + pad, q[2][1] + pad), (q[3][0] - pad, q[3][1] + pad)], fill=255)
    body = body.filter(ImageFilter.GaussianBlur(2))
    bm = np.asarray(body).astype(np.float32)[..., None] / 255
    phone = np.zeros((H, W, 3), np.float32) + 14
    edge = np.asarray(body.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)[..., None] / 255
    phone += edge * 90  # 테두리 금속 하이라이트
    base = bg * (1 - bm) + phone * bm
    sm = np.asarray(mask).astype(np.float32)[..., None] / 255
    out = base * (1 - sm) + a * sm

    # 초점: 아래로 갈수록 살짝 흐리게
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    soft = np.asarray(img.filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32)
    t = np.clip((yy - 750) / 700, 0, 1)[..., None]
    out = np.asarray(img).astype(np.float32) * (1 - t) + soft * t
    # 비네팅 + 어두운 곳 노이즈(색 노이즈 조금)
    out *= (1 - 0.22 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2))[..., None]
    lum = out.mean(2, keepdims=True)
    k = 6 - 4 * np.clip(lum / 200, 0, 1)
    out += rng.normal(0, 1, (H, W, 1)) * k + rng.normal(0, 1, (H, W, 3)) * k * 0.4
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    # 폰카 특유의 약한 샤픈 + JPEG
    img = img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=40, threshold=2))
    p = os.path.join(HERE, "out", f"{name}.jpg")
    img.save(p, quality=86)
    print(p)


for n in sys.argv[1:] or ["s1", "s2"]:
    shoot(n)
