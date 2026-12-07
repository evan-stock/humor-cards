"""ㅋㅋ상회 '본가 생활비 50' AI 그림판 (사용자 2026-12-07 '폰 캡쳐 말고 ai로').
그림: cardnews gemini-image(gemini-3-pro-image, 글씨 없이) → src/kk_living50_*.jpg
글씨·말풍선: 2026-11-22-ai-soomi-batch/build.py 대사형 틀(Pretendard ExtraBold 말풍선) 그대로."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, 'src'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'jobs', '2026-11-22-ai-soomi-batch'))
W, H = 1080, 1350
def pxb(size): return ImageFont.truetype(os.path.join(ROOT, 'fonts', 'Pretendard-ExtraBold.otf'), size)
src = open(os.path.join(ROOT, 'jobs', '2026-11-22-ai-soomi-batch', 'build.py'), encoding='utf-8').read()
ns = {'Image': Image, 'ImageDraw': ImageDraw}; exec(src[src.index('def bubble'):src.index('def exam')], ns); bubble = ns['bubble']
def fit(p, w, h, fy=0.5):
    im = Image.open(p).convert('RGB'); s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2; y = round((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
os.makedirs(os.path.join(HERE, 'out_ai'), exist_ok=True)
# 1장: 엄마 손 내밀기
cv = fit(f'{S}/kk_living50_mom.jpg', W, H); d = ImageDraw.Draw(cv)
bubble(d, (40, 110, 640, 290), ['아들, 이번 달부터', '생활비 월 50이다'], pxb(56), tail=(330, 420))
bubble(d, (520, 400, 1050, 530), ['엄마 나 아들인데..?'], pxb(50), tail=(830, 640))
cv.save(os.path.join(HERE, 'out_ai', '01.jpg'), quality=92)
# 2장: 자취 vs 본가 반반
cv = Image.new('RGB', (W, H), 'black'); hw = W // 2 - 3
cv.paste(fit(f'{S}/kk_living50_oneroom.jpg', hw, H, 0.6), (0, 0)); cv.paste(fit(f'{S}/kk_living50_home.jpg', hw, H, 0.5), (W - hw, 0))
d = ImageDraw.Draw(cv)
for cx, a, b in ((hw // 2, '자취', '월세만 60'), (W - hw // 2, '본가', '생활비 50')):
    d.text((cx, 120), a, font=pxb(70), fill='white', anchor='mm', stroke_width=8, stroke_fill='black')
    d.text((cx, 220), b, font=pxb(82), fill='white', anchor='mm', stroke_width=9, stroke_fill='black')
bubble(d, (190, 1120, 890, 1260), ['너네라면 어디 살 거임?'], pxb(56))
cv.save(os.path.join(HERE, 'out_ai', '02.jpg'), quality=92)
print('ok')
