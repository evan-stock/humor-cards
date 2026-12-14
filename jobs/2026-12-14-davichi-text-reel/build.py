"""ㅋㅋ상회: 다비치 '원더우먼' 2절 남녀 개사 → 다음 날 원곡 복귀, 텍스트 카드 릴스(내레이션·음악 없음, 음악은 앱에서).
사실: 스타뉴스 2026-12-14(12일 2절 남녀 호칭 바꿔 부름, 13일 원곡대로), 뉴스1·노컷 12-13(가사·전광판).
배경: 실존 인물 얼굴 없이 코드로 그린 흐린 무대 조명(생성 비용 없음).
디자인: retire20 릴스 틀(위 검정 띠 흰색 기울임 제목, @kk.sanghoe 딱지, 아래 주아체 흰 자막, 첫 프레임 흔들림, 장면 펀치 인).
"""
import os, subprocess, json, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
T = '/tmp/kkdavichi'; os.makedirs(T, exist_ok=True); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
W, H, BAND = 1080, 1920, 440; VH = H - BAND
JUA = f'{ROOT}/fonts/BMJUA.otf'; PB = f'{ROOT}/fonts/Pretendard-Bold.otf'; PX = f'{ROOT}/fonts/Pretendard-ExtraBold.otf'
RED = (235, 30, 30)

src = open(f'{ROOT}/jobs/2026-12-06-retire20-tts-reel/build.py').read()
ns = {'Image': Image, 'ImageDraw': ImageDraw, 'ImageFont': ImageFont, 'ImageFilter': ImageFilter,
      'W': W, 'JUA': JUA, 'PX': PX, 'ROOT': ROOT, 'YEL': (255, 214, 10)}
exec(src[src.index('def runs'):src.index('def photo')], ns); jua_lines, tag = ns['jua_lines'], ns['tag']

TITLE = ["다비치 원더우먼 개사", "하루 만에 복구ㅋㅋㅋ"]
COVER = ["다비치 원더우먼", "개사했다가 복구ㅋㅋㅋ"]
SRC_TXT = "출처: 스타뉴스, 뉴스1 (12.13~14)"

# (길이, 카드 종류, 카드 내용, 자막 줄들, 효과음(장면 안 초, 파일) 또는 None)
SC = [
    (1.5, 'label', ("12.12 KSPO돔 콘서트", "원더우먼 2절"), ["다비치 콘서트에서", "원더우먼 부르다가"], None),
    (2.2, 'swap', ("원곡", "여자들아", " 기죽지 마라", "남자들아"), ["2절 가사를", "남자로 바꿔 부름"], (0.45, 'dudung')),
    (2.0, 'swap', ("원곡", "여자들의", " 의리가 더 멋있잖아", "남자들의"), ["전광판에도", "바뀐 가사 띄움"], None),
    (2.0, 'vs', ("원곡 훼손", "팬서비스일 뿐"), ["영상 퍼지자", "여초에서 난리남"], (0.0, 'smack')),
    (1.8, 'label', ("12.13 둘째 날 공연", "원곡 그대로 부름"), ["다음 날 공연은", "슬쩍 원곡으로"], (0.0, 'chills')),
    (2.4, 'vote', ("1  원곡 훼손 맞음", "2  팬서비스인데 뭐 어때"), ["너는 어느 쪽?", "댓글로 번호 ㄱㄱ"], (0.0, 'bell')),
]
starts, t = [], 0.0
for s in SC: starts.append(t); t += s[0]
TOTAL = t


def stage_bg():
    """흐린 무대 조명: 위에서 내려오는 빔 + 아래 응원봉 보케. 1/4 크기로 그려 흐린 뒤 키움."""
    random.seed(7); w, h = W // 4, VH // 4
    im = Image.new('RGB', (w, h), (10, 6, 22)); d = ImageDraw.Draw(im)
    for y in range(h):  # 위는 보라, 아래는 짙은 남색
        k = y / h; d.line((0, y, w, y), fill=(int(40 - 28 * k), int(12 - 6 * k), int(60 - 30 * k)))
    beams = Image.new('RGB', (w, h), (0, 0, 0)); bd = ImageDraw.Draw(beams)
    for x, col in [(30, (255, 60, 160)), (95, (140, 80, 255)), (170, (255, 120, 200)), (240, (90, 120, 255))]:
        bd.polygon([(x - 4, 0), (x + 4, 0), (x + 55 + random.randint(-20, 20), h * 0.8), (x - 55 + random.randint(-20, 20), h * 0.8)], fill=tuple(c // 3 for c in col))
    beams = beams.filter(ImageFilter.GaussianBlur(10))
    im = Image.fromarray(__import__('numpy').clip(__import__('numpy').asarray(im, dtype='int16') + __import__('numpy').asarray(beams, dtype='int16'), 0, 255).astype('uint8'))
    bk = Image.new('RGBA', (w, h), (0, 0, 0, 0)); kd = ImageDraw.Draw(bk)
    for _ in range(90):
        x = random.uniform(0, w); y = random.uniform(h * 0.72, h); r = random.uniform(1.5, 4)
        col = random.choice([(255, 90, 170), (255, 200, 230), (170, 120, 255), (255, 255, 255)])
        kd.ellipse((x - r, y - r, x + r, y + r), fill=col + (random.randint(120, 230),))
    im = im.convert('RGBA'); im.alpha_composite(bk.filter(ImageFilter.GaussianBlur(1.5)))
    im = im.convert('RGB').filter(ImageFilter.GaussianBlur(2)).resize((W, VH), Image.BICUBIC)
    return im


BG = stage_bg()


def font(p, s): return ImageFont.truetype(p, s)


def card_box(d, x0, y0, x1, y1): d.rounded_rectangle((x0, y0, x1, y1), 36, fill=(0, 0, 0, 165), outline=(255, 255, 255, 70), width=3)


def pill(d, cx, y, text, fill=(255, 255, 255, 40)):
    f = font(PX, 40); tw = d.textlength(text, font=f)
    d.rounded_rectangle((cx - tw / 2 - 30, y, cx + tw / 2 + 30, y + 72), 36, fill=fill)
    d.text((cx, y + 37), text, font=f, fill='white', anchor='mm')


def jtext(d, x, y, s, size, anchor='ms'):
    f = font(JUA, size); d.text((x, y), s, font=f, fill='white', anchor=anchor, stroke_width=max(6, size // 10), stroke_fill='black')
    return f


def scene(kind, c, after):
    im = BG.copy().convert('RGBA'); lay = Image.new('RGBA', (W, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); cx = W // 2
    if kind == 'label':
        card_box(d, 70, 330, W - 70, 760); pill(d, cx, 390, c[0]); jtext(d, cx, 640, c[1], 120)
    elif kind == 'swap':
        lab, old, rest, new = c; size = 92 if len(old + rest) < 12 else 80
        card_box(d, 50, 220, W - 50, 960 if after else 560); pill(d, cx, 270, lab)
        f = font(JUA, size)
        def line(y, head, strike):
            wh = d.textlength(head, font=f); wr = d.textlength(rest, font=f); while_ = wh + wr
            x = cx - while_ / 2; d.text((x, y), head, font=f, fill='white', anchor='ls', stroke_width=9, stroke_fill='black')
            d.text((x + wh, y), rest, font=f, fill='white', anchor='ls', stroke_width=9, stroke_fill='black')
            if strike: d.line((x - 8, y - size * 0.33, x + wh + 8, y - size * 0.33), fill=RED, width=8)
            return x, wh
        x, wh = line(470, old, after)
        if after:
            d.polygon([(cx - 34, 560), (cx + 34, 560), (cx, 610)], fill=(255, 255, 255, 230))
            pill(d, cx, 650, "12일 공연", fill=(235, 30, 30, 200))
            x2, wh2 = line(860, new, False)
            d.rounded_rectangle((x2 - 14, 860 - size * 0.95, x2 + wh2 + 14, 860 + size * 0.22), 12, outline=RED, width=8)
    elif kind == 'vs':
        for k, s in enumerate(c):
            y0 = 230 + k * 420; card_box(d, 90, y0, W - 90, y0 + 260); jtext(d, cx, y0 + 165, s, 100)
        jtext(d, cx, 555, "VS", 110, anchor='mm')
    elif kind == 'vote':
        jtext(d, cx, 330, "너는 어느 쪽?", 110)
        for k, s in enumerate(c):
            y0 = 440 + k * 250; card_box(d, 70, y0, W - 70, y0 + 210); jtext(d, cx, y0 + 140, s, 80)
    im.alpha_composite(lay); return im.convert('RGB')


PUNCH = f"scale=w='2*trunc(540*max(1,1+0.06*exp(-t*14)))':h=-2:eval=frame,crop={W}:{VH},setsar=1"
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
clips = []
for i, (dur, kind, c, rows, sfx) in enumerate(SC):
    nf = round((starts[i] + dur) * 30) - round(starts[i] * 30)
    vf = f"scale=2160:-1,zoompan=z='1+0.0007*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{VH}:fps=30,{PUNCH}"
    outs = []
    for k, af in enumerate([False, True] if kind == 'swap' else [False]):
        img = f'{T}/i{i}_{k}.png'; scene(kind, c, af).save(img); o = f'{T}/s{i:02d}_{k}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', f'{nf / 30 + 0.2:.3f}', '-i', img, '-vf', vf, '-frames:v', str(nf), *ENC, o], check=True)
        outs.append(o)
    out = f'{T}/s{i:02d}.mp4'
    if len(outs) == 2:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', outs[0], '-i', outs[1], '-filter_complex', "[0:v][1:v]overlay=0:0:enable='gte(t,0.45)'", '-frames:v', str(nf), *ENC, out], check=True)
    else:
        os.replace(outs[0], out)
    clips.append(out)
open(f'{T}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in clips))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-t', f'{TOTAL:.3f}', *ENC, f'{T}/body.mp4'], check=True)

top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(top).rectangle((0, 0, W, BAND), fill=(8, 8, 10, 255))
tl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(tl, TITLE, 104, 285, lh=124, maxw=W - 90, shadow=False)
yc = 285 + 124 / 2 - 104 * 0.35
top.alpha_composite(tl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC)); tag(top)
ImageDraw.Draw(top).text((W - 40, BAND + 40), SRC_TXT, font=font(PB, 26), fill=(225, 225, 225, 255), anchor='rs', stroke_width=2, stroke_fill=(0, 0, 0, 255))
top.save(f'{T}/top.png')
caps = []
for i, s in enumerate(SC):
    rows = s[3]; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lh = 118; y = 1560 - lh * (len(rows) - 1) / 2 + 32
    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(cl, rows, 94, y, lh=lh, maxw=W - 90, shadow=True)
    yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
    im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
    p = f'{T}/cap{i}.png'; im.save(p); caps.append(p)

inputs = ['-i', f'{T}/body.mp4', '-i', f'{T}/top.png'] + sum((['-i', p] for p in caps), [])
fc = f'color=c=0x08080a:s={W}x{H}:r=30:d={TOTAL:.3f}[bg];[bg][0:v]overlay=0:{BAND}:shortest=1[s0];[s0][1:v]overlay=0:0[s1]'
last = 's1'; ends = starts[1:] + [TOTAL]
for i in range(len(SC)):
    a = 0 if i == 0 else starts[i] - 0.02; b = ends[i] - 0.02 if i < len(SC) - 1 else TOTAL + 1
    fc += f";[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[c{i}]"; last = f'c{i}'
fc += f";[{last}]scale=w='2*trunc(540*max(1,1+0.18*exp(-t*8)*cos(t*20)))':h=-2:eval=frame,crop={W}:{H},setsar=1,format=yuv420p[vout]"
sfx = [(starts[i] + s[4][0], s[4][1]) for i, s in enumerate(SC) if s[4]]
n0 = 2 + len(SC)
ains = sum((['-i', f'{ROOT}/assets/sfx/{f}.mp3'] for _, f in sfx), [])
fc += ';' + ';'.join(f'[{n0 + k}:a]volume=-8dB,adelay={int(t0 * 1000)}|{int(t0 * 1000)}[a{k}]' for k, (t0, _) in enumerate(sfx))
fc += ';' + ''.join(f'[a{k}]' for k in range(len(sfx))) + f'amix=inputs={len(sfx)}:normalize=0,aformat=channel_layouts=stereo,apad,atrim=0:{TOTAL:.3f}[aout]'
out = os.path.join(HERE, 'out', 'reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, *ains, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{TOTAL:.3f}',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', out], check=True)

# 커버: 무대 배경 + 가사 바뀐 카드 + 큰 주아체 제목 + 딱지
cv = Image.new('RGBA', (W, H), (8, 8, 10, 255)); cv.alpha_composite(scene('swap', SC[1][2], True).convert('RGBA'), (0, 560))
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, 700), fill=(8, 8, 10, 255)); cv.alpha_composite(sh)
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(cl, COVER, 140, 440, lh=175, maxw=W - 110)
cv.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * (440 + 87 - 140 * 0.35), 0, 1, 0), Image.BICUBIC)); tag(cv)
cv.convert('RGB').save(os.path.join(HERE, 'out', 'cover.jpg'), quality=92)
json.dump({'total': round(TOTAL, 2), 'starts': [round(x, 2) for x in starts], 'sfx': sfx}, open(os.path.join(HERE, 'out', 'timing.json'), 'w'), ensure_ascii=False)
print('ok', round(TOTAL, 2))
