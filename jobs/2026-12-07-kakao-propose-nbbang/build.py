"""ㅋㅋ상회: '프로포즈 비용도 엔빵' 카톡 2장 캐러셀.
원본: X @ttaschiiii 2026-12-06 (틱톡 캡처 3장) 대화. 이름 가상(민수), 숫자는 원본 그대로.
틀: 2026-11-22-kakao-milddang/build_v3.py 그대로 복사(폰으로 찍은 카톡, AI 없음). 정산 카드는 캐릭터·로고 없이 직접 그림."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FD = os.path.join(ROOT, 'fonts')
def P(w, s): return ImageFont.truetype({'L': f'{FD}/Pretendard-Medium.otf', 'M': f'{FD}/Pretendard-Medium.otf', 'S': f'{FD}/Pretendard-Bold.otf', 'B': f'{FD}/Pretendard-Bold.otf', 'X': f'{FD}/Pretendard-ExtraBold.otf'}[w], s)
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
SW, SH = 1170, 2532
BG = (176, 186, 222); PILL = (226, 230, 244); DATE = (160, 170, 208); WHT = (255, 255, 255); YEL = (254, 229, 0); INK = (17, 17, 19); SUB = (92, 98, 118)
NAME = '민수'
SLIDES = {
 1: dict(clock='10:41', date=True, msgs=[
    ('me', '프로포즈 진짜 너무 고마워.. 자기랑 빨리 같이 살고 싶다', '오전 10:34'),
    ('card', None, '오전 10:39'),
 ]),
 2: dict(clock='10:47', date=False, msgs=[
    ('you', '호텔비용 : 700,000\n꽃 : 150,000\n케익 : 50,000\n저녁식사 : 550,000\n\n원래 145만원인데,\n내가 10만원 더 낼게요 :)', '오전 10:44'),
    ('me', '아.. 이것두 나누는 거였구나..', '오전 10:44'),
    ('you', '응 어차피 같이 결혼하는 거구\n같이 호텔 묵은 거고\n너와 나의 자리인데 내가\n다 부담하는 건 아닌 것 같아서 :)\n\n대신 선물은 자기 위해서 사주는 거야', '오전 10:46'),
 ]),
}
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(5 + N)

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

def icons(d, cx, cy, kind, col=INK, w=6):
    if kind == 'search': d.ellipse((cx - 26, cy - 26, cx + 14, cy + 14), outline=col, width=w); d.line((cx + 10, cy + 10, cx + 30, cy + 30), fill=col, width=w + 1)
    if kind == 'menu':
        for j in (-18, 0, 18): d.line((cx - 26, cy + j, cx + 26, cy + j), fill=col, width=w)
    if kind == 'phone':
        d.arc((cx - 28, cy - 28, cx + 28, cy + 28), 110, 250, fill=col, width=w)
        d.line((cx - 18, cy - 26, cx - 6, cy - 14), fill=col, width=w); d.line((cx + 4, cy + 10, cx + 18, cy + 22), fill=col, width=w)

def card(s, d, x0, y):
    """정산 요청 카드(캐릭터·회사 로고 없이 직접 그림). 반환: 높이"""
    cw = 770; top = 250
    m = Image.new('L', (cw, 900), 0)
    body = ['정산 내용을 확인해주세요.', '', '- 정산금액 : 1,350,000원', '- 요청인원 : 2명', '- 정산기한 : 2026. 12. 04.(금) 11:00까지', '', '675,000원을 송금해주세요.']
    f = P('M', 40); lh = 56
    ch = top + 40 + lh * len(body) + 40 + 110 + 40
    ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 42, fill=255)
    c = Image.new('RGB', (cw, 900), WHT); cd = ImageDraw.Draw(c)
    cd.rectangle((0, 0, cw, top), fill=YEL)
    cd.text((44, 66), '정산을', font=P('X', 62), fill=INK); cd.text((44, 140), '시작했어요', font=P('X', 62), fill=INK)
    # 동전 아이콘(직접 그림)
    for k, (cx, cy) in enumerate(((640, 125),)):
        cd.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=(240, 180, 40), outline=(200, 140, 20), width=6)
        cd.text((cx, cy + 2), '₩', font=P('X', 64), fill=(255, 236, 170), anchor='mm')
    yy = top + 40
    for t in body:
        cd.text((44, yy), t, font=f, fill=INK); yy += lh
    yy += 30
    for bx, lab in ((44, '바로 보내기'), (cw // 2 + 8, '정산현황 보기')):
        cd.rounded_rectangle((bx, yy, bx + cw // 2 - 52, yy + 96), 18, fill=(236, 236, 238))
        cd.text((bx + (cw // 2 - 52) / 2, yy + 48), lab, font=P('M', 38), fill=INK, anchor='mm')
    s.paste(c, (x0, y), m)
    return ch

def screen(cfg):
    s = Image.new('RGB', (SW, SH), BG); d = ImageDraw.Draw(s)
    d.text((170, 100), cfg['clock'], font=P('S', 54), fill=INK, anchor='mm')
    d.rounded_rectangle((398, 36, 772, 146), 55, fill=(0, 0, 0))
    for i, h in enumerate((15, 22, 29, 36)): d.rounded_rectangle((850 + i * 15, 116 - h, 860 + i * 15, 116), 3, fill=INK)
    for r in (34, 23, 12): d.arc((958 - r, 118 - r, 958 + r, 118 + r), 225, 315, fill=INK, width=7)
    d.rounded_rectangle((1008, 82, 1098, 122), 13, fill=INK); d.text((1053, 102), '71', font=P('B', 31), fill=WHT, anchor='mm'); d.rounded_rectangle((1100, 94, 1106, 110), 2, fill=INK)
    hy = 262
    d.rounded_rectangle((40, hy - 62, 300, hy + 62), 62, fill=PILL); d.line((112, hy - 26, 88, hy), fill=INK, width=7); d.line((88, hy, 112, hy + 26), fill=INK, width=7)
    d.text((140, hy), '23', font=P('M', 52), fill=INK, anchor='lm')
    d.text((SW / 2, hy), NAME, font=P('B', 58), fill=INK, anchor='mm')
    d.rounded_rectangle((780, hy - 62, 1130, hy + 62), 62, fill=PILL)
    icons(d, 850, hy, 'search'); icons(d, 955, hy, 'phone'); icons(d, 1060, hy, 'menu')
    y = 400
    if cfg['date']:
        d.rounded_rectangle((322, 380, 848, 446), 33, fill=DATE); d.text((585, 413), '2026년 12월 3일 목요일 >', font=P('M', 36), fill=(48, 52, 70), anchor='mm'); y = 500
    f = P('M', 50); lh = 68
    for kind, text, tm in cfg['msgs']:
        if kind in ('you', 'card'):
            d.rounded_rectangle((38, y, 158, y + 120), 46, fill=(143, 186, 178)); d.ellipse((79, y + 26, 117, y + 64), fill=WHT); d.chord((61, y + 64, 135, y + 124), 180, 360, fill=WHT)
            d.text((182, y - 2), NAME, font=P('M', 36), fill=(48, 52, 70), anchor='lt'); by = y + 54; x0 = 182
            if kind == 'card':
                h = card(s, d, x0, by); w = 770
            else:
                lines = wrap(d, text, f, 760); w = max(d.textlength(l, font=f) for l in lines) + 64 + (56 if text.endswith('사주는 거야') else 0); h = lh * len(lines) + 46
                d.rounded_rectangle((x0, by, x0 + w, by + h), 42, fill=WHT)
                for k, l in enumerate(lines): d.text((x0 + 32, by + 23 + lh * k), l, font=f, fill=INK)
                if text.endswith('사주는 거야'):
                    hx = x0 + 32 + d.textlength(lines[-1], font=f) + 10; hyy = by + 23 + lh * (len(lines) - 1) + 8
                    em = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); ImageDraw.Draw(em).text((0, 0), '\u2764\ufe0f', font=ImageFont.truetype(EMO, 109), embedded_color=True)
                    em = em.resize((50, 50), Image.LANCZOS); s.paste(em, (int(hx), int(hyy)), em)
            d.text((x0 + w + 16, by + h - 4), tm, font=P('M', 32), fill=SUB, anchor='lb')
            y = by + h + 46
        else:
            lines = wrap(d, text, f, 760); w = max(d.textlength(l, font=f) for l in lines) + 64; h = lh * len(lines) + 46
            x1 = SW - 40; x0 = x1 - w; d.rounded_rectangle((x0, y, x1, y + h), 42, fill=YEL)
            d.text((x0 - 16, y + h - 4), tm, font=P('M', 32), fill=SUB, anchor='rb')
            for k, l in enumerate(lines): d.text((x0 + 32, y + 23 + lh * k), l, font=f, fill=INK)
            y += h + 46
    return s, y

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
