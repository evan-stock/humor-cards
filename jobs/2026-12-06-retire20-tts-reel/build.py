"""ㅋㅋ상회: '퇴직금 세후 20억 주면 나갈까' 블라인드 글 + TTS 릴스.
사진: 블라인드 글 캡처(src/01.jpg, 루리웹 유머 베스트 77633046 경유) + 원글 페페 짤(02.jpg) + 루리웹 댓글 화면 캡처(c01.png, c02.png, 닉네임 열은 잘라 냄).
내레이션: Gemini TTS Fenrir 7문장 따로(src/gemini_Fenrir_kkretire_N.mp3) → 2배속, 문장 간격 0.1초.
디자인: 2026-11-15-kangsungtae-tts-reel/build.py 틀 그대로(위 띠 흰색 기울임 제목 + 가운데 사진 + 아래 주아체 자막), 캡처 장면은 빨간 네모 강조.
"""
import os, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
S = os.path.join(HERE, 'src')
T = '/tmp/kkretire'; os.makedirs(T, exist_ok=True); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
W, H, BAND = 1080, 1920, 440; VH = H - BAND; INTRO = 0.15
JUA = f'{ROOT}/fonts/BMJUA.otf'; PB = f'{ROOT}/fonts/Pretendard-Bold.otf'; PX = f'{ROOT}/fonts/Pretendard-ExtraBold.otf'
YEL = (255, 214, 10)

# (자막 줄들, 사진 키, 자르기 [x0,y0,x1,y1] 원본 픽셀 또는 None, 빨간 네모 [x0,y0,x1,y1] 자른 뒤 픽셀 또는 None)
SC = [
    (["블라인드에 올라온", "공기업 직원 고민"], '01', None, (4, 2, 518, 44)),
    (["퇴직 조건으로", "세후 20억 준다면?"], '01', None, (4, 310, 386, 358)),
    (["인생 긴데", "이걸로 살 수 있을까"], '01', None, (4, 182, 312, 228)),
    (["20억이 과연", "큰돈인가..."], '02', None, None),
    (["바보라서", "내보내는 거 아님?"], 'c01', (262, 0, 720, 245), (6, 28, 252, 102)),
    (["은행 이자만", "1년에 6천인데?"], 'c02', (262, 40, 620, 112), (6, 14, 212, 60)),
    (["20억 받고 퇴사 vs 존버", "댓글로 ㄱㄱ"], '01', None, None),
]
TITLE = ["퇴직금 세후 20억인데", "고민 중인 직장인ㅋㅋㅋ"]
COVER = ["세후 20억 줘도", "고민된다는 직장인ㅋㅋㅋ"]
SRC_TXT = "사진: 블라인드 / 루리웹 유머게시판 댓글"


def runs(line):
    out, cur, on = [], '', False
    for ch in line:
        if ch in '[]':
            if cur: out.append((cur, on))
            cur, on = '', ch == '['; continue
        cur += ch
    if cur: out.append((cur, on))
    return out


def jua_lines(layer, lines, size, y_first, lh=None, maxw=W - 120, shadow=True):
    d0 = ImageDraw.Draw(layer)
    while size > 40:
        f = ImageFont.truetype(JUA, size)
        if max(sum(d0.textlength(s, font=f) for s, _ in runs(l)) for l in lines) <= maxw: break
        size -= 2
    f = ImageFont.truetype(JUA, size); st = max(8, round(size * 0.12)); lh = lh or round(size * 1.28)
    def draw(d, dx, dy, color_fn, sw, sf):
        for k, l in enumerate(lines):
            rs = runs(l); w = sum(d.textlength(s, font=f) for s, _ in rs); x = (W - w) / 2 + dx
            for s, on in rs:
                d.text((x, y_first + lh * k + dy), s, font=f, fill=color_fn(on), anchor='ls', stroke_width=sw, stroke_fill=sf)
                x += d.textlength(s, font=f)
    if shadow:
        sh = Image.new('RGBA', layer.size, (0, 0, 0, 0))
        draw(ImageDraw.Draw(sh), 4, 8, lambda on: (0, 0, 0, 160), st + 4, (0, 0, 0, 160))
        layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(layer)
    draw(d, 0, 0, lambda on: (0, 0, 0, 255), st + 1, (0, 0, 0, 255))
    draw(d, 0, 0, lambda on: YEL if on else (255, 255, 255), 0, (0, 0, 0))


def tag(layer):
    d = ImageDraw.Draw(layer); f = ImageFont.truetype(PX, 34); t = '@kk.sanghoe'; r = 54; x0, y0 = 40, 120
    tw = d.textlength(t, font=f)
    d.rounded_rectangle((x0, y0, x0 + r + 30 + tw + 26, y0 + r + 12), radius=(r + 12) // 2, fill=(0, 0, 0, 150))
    av = Image.open(f'{ROOT}/brand/logo.png').convert('RGBA'); s = max(r / av.width, r / av.height)
    av = av.resize((round(av.width * s), round(av.height * s)), Image.LANCZOS)
    av = av.crop(((av.width - r) // 2, (av.height - r) // 2, (av.width - r) // 2 + r, (av.height - r) // 2 + r))
    m = Image.new('L', (r, r), 0); ImageDraw.Draw(m).ellipse((0, 0, r - 1, r - 1), fill=255)
    layer.paste(av, (x0 + 6, y0 + 6), m)
    d.text((x0 + r + 20, y0 + (r + 12) / 2), t, font=f, fill='white', anchor='lm')


def photo(key):
    p = f'{S}/{key}.jpg' if os.path.exists(f'{S}/{key}.jpg') else f'{S}/{key}.png'
    im = Image.open(p).convert('RGB')
    if key in ('c01', 'c02'):  # 화면 캡처에 찍힌 마우스 커서 지우기(줄 배경색으로)
        d = ImageDraw.Draw(im); y = 62 if key == 'c01' else 72
        d.rectangle((858, y - 6, 900, y + 42), fill=im.getpixel((940, y + 10)))
    return im


# 1) 내레이션: 문장 파일마다 앞뒤 무음 자르고 2배속
SPEED, GAP = 2.0, 0.1
CUT = {0: 3.04}  # 0번 파일은 같은 문장을 세 번 읽어서(무음으로 나뉜 3덩어리) 첫 번째만 쓴다
pieces, starts, t = [], [], INTRO
for i in range(len(SC)):
    p = f'{T}/p{i}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *(['-t', str(CUT[i])] if i in CUT else []), '-i', f'{S}/gemini_Fenrir_kkretire_{i}.mp3', '-ac', '1', '-ar', '44100', '-af',
                    f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo={SPEED}', p], check=True)
    d_ = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
    pieces.append(p); starts.append(t); t += d_ + GAP
TOTAL = t + 0.6; ends = starts[1:] + [TOTAL]
print('길이', round(TOTAL, 2), [round(x, 2) for x in starts])

# 2) 장면(흐린 배경 + 가운데 둥근 사진 + 천천히 확대 + 펀치 인), 빨간 네모는 장면 시작 0.35초 뒤
PUNCH = "scale=w='2*trunc(540*max(1,1+0.06*exp(-t*14)))':h=-2:eval=frame,crop={W}:{VH},setsar=1"
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']


def scene_img(im, box):
    bg = im.resize((W, VH)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new('RGB', (W, VH), (0, 0, 0)), 0.55)
    box_w, box_h = 1000, 860; s = min(box_w / im.width, box_h / im.height)
    ph = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if box:
        d = ImageDraw.Draw(ph); x0, y0, x1, y1 = [round(v * s) for v in box]
        d.rounded_rectangle((x0, y0, x1, y1), 10, outline=(235, 30, 30), width=8)
    m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.width - 1, ph.height - 1), 22, fill=255)
    bg.paste(ph, ((W - ph.width) // 2, 60 + (box_h - ph.height) // 2), m)
    return bg


clips = []
for i, (_, key, cr, box) in enumerate(SC):
    im = photo(key)
    if cr: im = im.crop(cr)
    b0 = 0 if i == 0 else starts[i]; nf = round(ends[i] * 30) - round(b0 * 30)
    vf = (f"scale=2160:-1,zoompan=z='1+0.0007*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{VH}:fps=30,{PUNCH.format(W=W, VH=VH)}")
    outs = []
    for k, bx in enumerate([None, box] if box else [None]):
        img = f'{T}/i{i}_{k}.png'; scene_img(im, bx).save(img)
        o = f'{T}/s{i:02d}_{k}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', f'{nf / 30 + 0.2:.3f}', '-i', img, '-vf', vf, '-frames:v', str(nf), *ENC, o], check=True)
        outs.append(o)
    out = f'{T}/s{i:02d}.mp4'
    if box:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', outs[0], '-i', outs[1], '-filter_complex', "[0:v][1:v]overlay=0:0:enable='gte(t,0.35)'", '-frames:v', str(nf), *ENC, out], check=True)
    else:
        os.replace(outs[0], out)
    clips.append(out)
open(f'{T}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in clips))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-t', f'{TOTAL:.3f}', *ENC, f'{T}/body.mp4'], check=True)

# 3) 위 띠(제목 + 딱지), 장면별 자막
top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(top).rectangle((0, 0, W, BAND), fill=(8, 8, 10, 255))
tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))  # 제목: 강조색 없이 흰색, 기울임(cheat-tts-reel과 같게)
jua_lines(tl, [x.replace('[', '').replace(']', '') for x in TITLE], 104, 285, lh=124, maxw=W - 90, shadow=False)
yc = 285 + 124 / 2 - 104 * 0.35; SH = 0.2
top.alpha_composite(tl.transform((W, H), Image.AFFINE, (1, SH, -SH * yc, 0, 1, 0), Image.BICUBIC)); tag(top); top.save(f'{T}/top.png')
caps = []
for i, (rows, *_r) in enumerate(SC):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    src = SRC_TXT
    d.text((W - 40, BAND + 40), src, font=ImageFont.truetype(PB, 26), fill=(225, 225, 225, 255), anchor='rs', stroke_width=2, stroke_fill=(0, 0, 0, 255))
    lh = 118; y = 1560 - lh * (len(rows) - 1) / 2 + 32  # 자막: 흰색만, 기울임(cheat-tts-reel과 같게)
    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    jua_lines(cl, [x.replace('[', '').replace(']', '') for x in rows], 94, y, lh=lh, maxw=W - 90, shadow=True)
    yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
    im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
    p = f'{T}/cap{i}.png'; im.save(p); caps.append(p)

inputs = ['-i', f'{T}/body.mp4', '-i', f'{T}/top.png'] + sum((['-i', p] for p in caps), [])
fc = f'color=c=0x08080a:s={W}x{H}:r=30:d={TOTAL:.3f}[bg];[bg][0:v]overlay=0:{BAND}:shortest=1[s0];[s0][1:v]overlay=0:0[s1]'
last = 's1'
for i in range(len(SC)):
    a = 0 if i == 0 else starts[i] - 0.02; b = ends[i] - 0.02
    fc += f";[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[c{i}]"; last = f'c{i}'
fc += f";[{last}]scale=w='2*trunc(540*max(1,1+0.18*exp(-t*8)*cos(t*20)))':h=-2:eval=frame,crop={W}:{H},setsar=1,format=yuv420p[vout]"
n0 = 2 + len(SC); N = len(SC)
ains = sum((['-i', p] for p in pieces), [])
fc += ';' + ';'.join(f'[{n0 + i}:a]adelay={int(starts[i] * 1000)}|{int(starts[i] * 1000)}[a{i}]' for i in range(N))
fc += ';' + ''.join(f'[a{i}]' for i in range(N)) + f'amix=inputs={N}:normalize=0,loudnorm=I=-15:TP=-1.5,apad,atrim=0:{TOTAL:.3f}[aout]'
out = os.path.join(HERE, 'out', 'reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, *ains, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{TOTAL:.3f}',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', out], check=True)

# 4) 커버: 블라인드 글 캡처 + 큰 주아체 제목 + 딱지
cv = Image.new('RGBA', (W, H), (8, 8, 10, 255))
im = photo('01'); s = W / im.width; im = im.resize((W, round(im.height * s)), Image.LANCZOS).convert('RGBA')
cv.alpha_composite(im, (0, 820))
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(cl, [x.replace('[', '').replace(']', '') for x in COVER], 150, 470, lh=185, maxw=W - 110)
cv.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * (470 + 92 - 150 * 0.35), 0, 1, 0), Image.BICUBIC)); tag(cv)
cv.convert('RGB').save(os.path.join(HERE, 'out', 'cover.jpg'), quality=92)
json.dump({'total': round(TOTAL, 2), 'starts': [round(x, 2) for x in starts]}, open(os.path.join(HERE, 'out', 'timing.json'), 'w'))
print('ok', round(TOTAL, 2))
