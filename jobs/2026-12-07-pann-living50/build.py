"""ㅋㅋ상회: '본가 살면서 생활비 월 50' 2장 캐러셀.
원본: 네이트판 톡커들의 선택 2026-12-07 '본가 살면서 생활비 월 50 내라는 게 맞아?'(본문: 자취하면 월세만 60이긴 함).
1장 = 익명 게시판 글(우리가 그린 무브랜드 화면, 문장·숫자 원본 그대로), 2장 = 메모장 계산(우리 해설, 숫자는 원본 50·60만).
틀: 2026-12-07-kakao-propose-nbbang/build.py 폰 촬영 틀 그대로. AI 그림 없음."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FD = os.path.join(ROOT, 'fonts')
def P(w, s): return ImageFont.truetype({'L': f'{FD}/Pretendard-Medium.otf', 'M': f'{FD}/Pretendard-Medium.otf', 'S': f'{FD}/Pretendard-Bold.otf', 'B': f'{FD}/Pretendard-Bold.otf', 'X': f'{FD}/Pretendard-ExtraBold.otf'}[w], s)
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
SW, SH = 1170, 2532
BG = (176, 186, 222); PILL = (226, 230, 244); DATE = (160, 170, 208); WHT = (255, 255, 255); YEL = (254, 229, 0); INK = (17, 17, 19); SUB = (92, 98, 118)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(5 + N)
LINE = (232, 232, 236); GRY = (130, 132, 140); RED = (236, 72, 72)

def wrap(d, text, font, maxw):
    res = []
    for raw in text.split('\n'):
        out, line = [], ''
        for wd in raw.split(' '):
            t = (line + ' ' + wd) if line else wd
            if d.textlength(t, font=font) > maxw and line: out.append(line); line = wd
            else: line = t
        res += out + [line]
    return res

def status(d, clock):
    d.text((170, 100), clock, font=P('S', 54), fill=INK, anchor='mm')
    d.rounded_rectangle((398, 36, 772, 146), 55, fill=(0, 0, 0))
    for i, h in enumerate((15, 22, 29, 36)): d.rounded_rectangle((850 + i * 15, 116 - h, 860 + i * 15, 116), 3, fill=INK)
    for r in (34, 23, 12): d.arc((958 - r, 118 - r, 958 + r, 118 + r), 225, 315, fill=INK, width=7)
    d.rounded_rectangle((1008, 82, 1098, 122), 13, fill=INK); d.text((1053, 102), '64', font=P('B', 31), fill=WHT, anchor='mm'); d.rounded_rectangle((1100, 94, 1106, 110), 2, fill=INK)

def back(d, x, y):
    d.line((x + 22, y - 26, x - 2, y), fill=INK, width=7); d.line((x - 2, y, x + 22, y + 26), fill=INK, width=7)

def post_screen():
    """익명 게시판 글(브랜드·로고 없음). 제목·본문은 원본 그대로."""
    s = Image.new('RGB', (SW, SH), WHT); d = ImageDraw.Draw(s)
    status(d, '1:17')
    hy = 250; back(d, 60, hy)
    d.text((SW / 2, hy), '익명 게시판', font=P('B', 52), fill=INK, anchor='mm')
    for j in (-16, 0, 16): d.ellipse((1090 - 6, hy + j - 6, 1090 + 6, hy + j + 6), fill=INK)
    d.line((0, 340, SW, 340), fill=LINE, width=3)
    y = 400
    d.rounded_rectangle((60, y, 330, y + 70), 35, fill=(240, 241, 245)); d.text((195, y + 35), '사는 이야기', font=P('S', 36), fill=(70, 72, 84), anchor='mm')
    y += 110
    for l in wrap(d, '본가 살면서 생활비 월 50 내라는 게 맞아?', P('X', 98), SW - 120):
        d.text((60, y), l, font=P('X', 98), fill=INK); y += 130
    y += 20
    d.ellipse((60, y, 140, y + 80), fill=(214, 218, 228)); d.ellipse((84, y + 14, 116, y + 46), fill=WHT); d.chord((72, y + 48, 128, y + 96), 180, 360, fill=WHT)
    d.text((165, y + 4), 'ㅇㅇ', font=P('B', 40), fill=INK); d.text((165, y + 50), '2026.12.07', font=P('M', 32), fill=GRY)
    y += 150; d.line((60, y, SW - 60, y), fill=LINE, width=3); y += 70
    d.text((60, y), '자취하면 월세만 60이긴 함', font=P('M', 70), fill=INK); y += 300
    # 추천/반대 버튼(숫자 없음)
    for bx, lab in ((SW / 2 - 230, '추천'), (SW / 2 + 30, '반대')):
        d.rounded_rectangle((bx, y, bx + 200, y + 96), 48, outline=(210, 212, 220), width=4)
        d.text((bx + 100, y + 48), lab, font=P('B', 40), fill=(70, 72, 84), anchor='mm')
    y += 96
    return s, y

def memo_screen():
    s = Image.new('RGB', (SW, SH), (252, 251, 246)); d = ImageDraw.Draw(s)
    status(d, '1:24')
    hy = 250; back(d, 60, hy); d.text((110, hy), '메모', font=P('M', 50), fill=(214, 160, 20), anchor='lm')
    d.text((SW - 70, hy), '완료', font=P('B', 50), fill=(214, 160, 20), anchor='rm')
    y = 360
    d.text((70, y), '본가 vs 자취 계산해봄', font=P('X', 74), fill=INK); y += 140
    f = P('M', 54); fb = P('X', 58); lh = 84
    def hl(x, yy, text, font):
        w = d.textlength(text, font=font); d.rectangle((x - 6, yy + 34, x + w + 6, yy + 70), fill=(255, 226, 90))
    rows = [
        ('h', '자취'),
        ('l', '- 월세 60', True),
        ('l', '- 관리비, 전기 가스, 인터넷 따로'),
        ('l', '- 밥 빨래 휴지 전부 내 돈'),
        ('g', ''),
        ('h', '본가'),
        ('l', '- 생활비 50', True),
        ('l', '- 밥 나옴, 빨래 됨, 휴지 무한'),
        ('l', '- 대신 잔소리랑 통금 포함'),
        ('g', ''),
        ('q', '근데 부모님한테 50은 좀..?'),
    ]
    for r in rows:
        if r[0] == 'h': d.text((70, y), r[1], font=fb, fill=INK); y += lh + 10
        elif r[0] == 'g': y += 40
        elif r[0] == 'q': d.text((70, y), r[1], font=P('X', 60), fill=RED); y += lh
        else:
            if len(r) > 2: hl(70, y, r[1], f)
            d.text((70, y), r[1], font=f, fill=INK); y += lh
    return s, y

def screen(cfg):
    return post_screen() if N == 1 else memo_screen()
SLIDES = {1: None, 2: None}
scr, endy = screen(SLIDES[N])
B = 42; PW, PH = SW + 2 * B, SH + 2 * B
phone = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); pd = ImageDraw.Draw(phone)
pd.rounded_rectangle((0, 0, PW - 1, PH - 1), 175, fill=(16, 16, 18)); pd.rounded_rectangle((4, 4, PW - 5, PH - 5), 171, outline=(96, 96, 104), width=5)
m = Image.new('L', (SW, SH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, SW - 1, SH - 1), 135, fill=255)
# 찍은 티(적당히): 대비 약간↓, 옅은 모아레, 반사 줄 2개, 먼지 조금
a = np.asarray(scr).astype(float) * 0.93 + 10
yy, xx = np.mgrid[0:SH, 0:SW]
for c, p0 in enumerate((0, 2.1, 4.2)): a[..., c] += 4 * np.sin((xx * 0.95 + yy * 0.3) * 0.6 + p0) * np.sin((xx * 0.2 - yy * 0.9) * 0.5)
s2 = Image.fromarray(np.clip(a, 0, 255).astype('uint8')).convert('RGBA'); dd = ImageDraw.Draw(s2)
for _ in range(90):
    x, y = rng.integers(0, SW), rng.integers(0, SH); r = rng.choice([1, 2, 2, 3]); g = int(rng.integers(200, 250))
    dd.ellipse((x - r, y - r, x + r, y + r), fill=(g, g, g, int(rng.integers(70, 160))))
glare = Image.new('L', (SW, SH), 0); gd = ImageDraw.Draw(glare)
gd.line((SW * 0.05, SH * 0.55, SW * 0.9, SH * 0.02), fill=110, width=34); gd.line((SW * 0.3, SH * 0.62, SW * 1.05, SH * 0.18), fill=70, width=18)
glare = glare.filter(ImageFilter.GaussianBlur(14))
s2 = Image.composite(Image.new('RGBA', (SW, SH), (255, 252, 240, 255)), s2, glare)
phone.paste(s2, (B, B), m)
W, H = 1080, 1350
# 배경: 흐린 이불(밝은 회갈색 주름)
bg = np.zeros((H, W, 3), float); bg[:] = (196, 188, 178); yy2, xx2 = np.mgrid[0:H, 0:W]
bg += (np.sin(xx2 * 0.012 + np.sin(yy2 * 0.006) * 3) * 10 + np.sin(yy2 * 0.02 + xx2 * 0.004) * 6)[..., None]
canvas = Image.fromarray(np.clip(bg, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(6)).convert('RGBA')
# 보이는 부분: 폰 위 끝 ~ 마지막 말풍선 아래 조금
visible = phone.crop((0, 0, PW, min(PH, endy + B + 420)))
tw = 900; sc = tw / PW; ph = visible.resize((tw, round(visible.height * sc)), Image.LANCZOS)
w0, h0 = ph.size
src = [(0, 0), (w0, 0), (w0, h0), (0, h0)]; dst = [(26, 0), (w0 - 4, 14), (w0 + 10, h0), (-6, h0 - 8)]
def coeffs(pa, pb):
    A = []
    for (x, y), (X, Y) in zip(pa, pb): A += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y], [0, 0, 0, X, Y, 1, -y * X, -y * Y]]
    return np.linalg.solve(np.array(A, float), np.array(pa, float).reshape(8))
ph = ph.transform((w0 + 20, h0 + 10), Image.PERSPECTIVE, coeffs(src, dst), Image.BICUBIC).rotate(-1.8, resample=Image.BICUBIC, expand=True)
ox, oy = (W - ph.width) // 2, 14
sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); sh.paste(Image.new('RGBA', ph.size, (0, 0, 0, 110)), (ox + 10, oy + 16), ph.split()[3]); canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
canvas.alpha_composite(ph, (ox, oy))
img = canvas.convert('RGB')
r, g, b = img.split(); img = Image.merge('RGB', (ImageChops.offset(r, 1, 0), g, ImageChops.offset(b, -1, 0))).crop((3, 3, W - 3, H - 3)).resize((W, H), Image.BICUBIC)
img = img.filter(ImageFilter.GaussianBlur(0.6)).resize((W * 3 // 4, H * 3 // 4), Image.BILINEAR).resize((W, H), Image.BICUBIC)
a = np.asarray(img).astype(float) + rng.normal(0, 4, (H, W, 3))
yy, xx = np.mgrid[0:H, 0:W]; a *= (1 - 0.18 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2))[..., None]
a[..., 0] *= 1.02; a[..., 2] *= 0.98
Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(os.path.join(HERE, 'out', f'{N:02d}.jpg'), quality=84)
print('ok', endy)
