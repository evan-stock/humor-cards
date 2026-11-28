"""ㅋㅋ상회 영상 릴스: 에스파 데뷔 6주년 팬미팅 산타 드레스코드 카리나 (2026-11-28).
원본: 인스타 @bythepulse https://www.instagram.com/p/DgSZifJo3v3/ 첫 영상(12.4초, 소리 없음). cardnews fetch-video(yt-dlp)로 받음.
틀: jobs/2026-11-22-choo-reel/build.py 복사(주아체 흰색·기울임, 위 검정 띠).
바꾼 것: 원본에 소리가 없어서 원본 소리 대신 배경음악 Moonlit(유튜브 오디오 보관함, 표기 불필요) 65초부터 + 효과음.
사실(원 게시물 캡션): 고려대 화정체육관 6주년 팬미팅 'MY 보고 싶다 ae가' 1회차, 드레스코드 산타, 오프닝 검은 재킷 → 산타복, Jingle Bell Rock 무대.
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
F = os.path.join(ROOT, 'fonts'); SFX = os.path.join(ROOT, 'assets', 'sfx')
T = '/tmp/kkkarina'; os.makedirs(T, exist_ok=True); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
W, H, BAND = 1080, 1920, 440; VH = H - BAND
JUA = f'{F}/BMJUA.otf'; PB = f'{F}/Pretendard-Bold.otf'; PX = f'{F}/Pretendard-ExtraBold.otf'; LOGO = os.path.join(ROOT, 'brand', 'logo.png')
YEL = (255, 214, 10)
VID = os.path.join(HERE, 'src', 'v01.mp4'); BGM = os.path.join(HERE, 'src', 'bgm.mp3'); BGM_AT = 65.0; LABEL = ''  # 사용자(11-29): bythepulse는 2차 창작자라 출처 표기에서 뺌
CROP = 'crop=880:960:0:0'; VW = W; VHH = round(960 * W / 880 / 2) * 2; VY = BAND + 40
PARTS = [(0.0, 12.4)]   # 원본 전체
SC = [  # (자막, 시작 초(완성본 기준), 길이)
    (["에스파 6주년 팬미팅", "드레스코드가 산타였음"], 0.0, 3.1),
    (["멤버 전원 산타복 입고", "징글벨 락 무대까지"], 3.1, 3.1),
    (["오프닝은 검은 재킷 오피스룩", "중간에 산타복으로 환복"], 6.2, 3.1),
    (["오피스룩 vs 산타복", "댓글로 골라주셈"], 9.3, 3.1),
]
TITLE = ["에스파 팬미팅 드레스코드", "산타였는데 카리나 실화냐"]
COVER = ["오늘자 산타 카리나", "실화냐?!"]
LAST = None
SFXS = [('bell', 0.05), ('swoosh_short', 6.2), ('dingdongdang', 9.3)]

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
    """ㅋㅋ상회 글씨: 주아체 흰색(강조 노랑) + 두꺼운 검정 외곽선 + 그림자. y_first = 첫 줄 글자 아래(baseline)"""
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
    draw(d, 0, 0, lambda on: YEL if on else (255, 255, 255), 1, YEL)
    # 강조 아닌 글자의 1px 외곽선은 흰색이어야 해서 한 번 더
    draw(d, 0, 0, lambda on: YEL if on else (255, 255, 255), 0, (0, 0, 0))


def tag(layer):
    """왼쪽 위 채널 딱지(humor-cards render_reel.tag_layer와 같은 모양)"""
    d = ImageDraw.Draw(layer); f = ImageFont.truetype(PX, 34); t = '@kk.sanghoe'; r = 54; x0, y0 = 40, 120
    tw = d.textlength(t, font=f)
    d.rounded_rectangle((x0, y0, x0 + r + 30 + tw + 26, y0 + r + 12), radius=(r + 12) // 2, fill=(0, 0, 0, 150))
    av = Image.open(LOGO).convert('RGBA'); s = max(r / av.width, r / av.height)
    av = av.resize((round(av.width * s), round(av.height * s)), Image.LANCZOS)
    av = av.crop(((av.width - r) // 2, (av.height - r) // 2, (av.width - r) // 2 + r, (av.height - r) // 2 + r))
    m = Image.new('L', (r, r), 0); ImageDraw.Draw(m).ellipse((0, 0, r - 1, r - 1), fill=255)
    layer.paste(av, (x0 + 6, y0 + 6), m)
    d.text((x0 + r + 20, y0 + (r + 12) / 2), t, font=f, fill='white', anchor='lm')



TOTAL = sum(b - a for a, b in PARTS)
SC = SC + ([(LAST[0], LAST[1], TOTAL - LAST[1])] if LAST else [])
starts = [x[1] for x in SC]; ends = starts[1:] + [TOTAL]
segs = []
for i, (a, b) in enumerate(PARTS):
    o = f'{T}/p{i}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', VID, '-filter_complex',
                    f'[0:v]{CROP},scale={VW}:{VHH}:flags=lanczos,fps=30,setsar=1[v]',
                    '-map', '[v]', '-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', o], check=True)
    segs.append(o)
open(f'{T}/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-c', 'copy', f'{T}/body.mp4'], check=True)

top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(top).rectangle((0, 0, W, BAND), fill=(8, 8, 10, 255))
tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(tl, TITLE, 104, 285, lh=124, maxw=W - 90, shadow=False)
yc = 285 + 124 / 2 - 104 * 0.35; SH = 0.2
tl = tl.transform((W, H), Image.AFFINE, (1, SH, -SH * yc, 0, 1, 0), Image.BICUBIC)
top.alpha_composite(tl); tag(top)
ImageDraw.Draw(top).text((W - 40, VY - 10), LABEL, font=ImageFont.truetype(PB, 28), fill=(235, 235, 235, 255), anchor='rs', stroke_width=2, stroke_fill=(0, 0, 0, 255))
top.save(f'{T}/top.png')
caps = []
for i, (rows, _, _) in enumerate(SC):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    lh = 118; y = 1640 - lh * (len(rows) - 1) / 2 + 32
    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    jua_lines(cl, rows, 94, y, lh=lh, maxw=W - 90, shadow=True)
    yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
    im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
    p = f'{T}/cap{i}.png'; im.save(p); caps.append(p)

inputs = ['-i', f'{T}/body.mp4', '-i', f'{T}/top.png'] + sum((['-i', p] for p in caps), [])
fc = f'color=c=0x08080a:s={W}x{H}:r=30:d={TOTAL:.3f}[bg];[bg][0:v]overlay=0:{VY}:shortest=1[s0];[s0][1:v]overlay=0:0[s1]'
last = 's1'
for i in range(len(SC)):
    a = 0 if i == 0 else starts[i] - 0.02; b = (starts[i] + SC[i][2]) - 0.02
    fc += f";[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[c{i}]"; last = f'c{i}'
fc += f";[{last}]setsar=1,format=yuv420p[vout]"
ains = ['-ss', f'{BGM_AT}', '-i', BGM] + sum((['-i', f'{SFX}/{n}.mp3'] for n, _ in SFXS), [])
k0 = 2 + len(caps)
fc += f';[{k0}:a]atrim=0:{TOTAL:.3f},aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.3,afade=t=out:st={TOTAL - 0.8:.3f}:d=0.8[orig]'; k0 += 1
mix = ['[orig]']
for j, (_, t0) in enumerate(SFXS):
    fc += f';[{k0 + j}:a]aresample=44100,aformat=channel_layouts=stereo,volume=-8dB,adelay={int(t0 * 1000)}|{int(t0 * 1000)}[x{j}]'; mix.append(f'[x{j}]')
fc += f";{''.join(mix)}amix=inputs={len(mix)}:duration=longest:normalize=0,atrim=0:{TOTAL:.3f}[aout]"
out = os.path.join(HERE, 'out', 'reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, *ains, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{TOTAL:.3f}',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)

# 커버: 웃는 얼굴 장면(4.0초) + 큰 주아체 제목
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '4.0', '-i', VID, '-frames:v', '1', '-vf', f'{CROP},scale={W}:{VHH}', f'{T}/cv.png'], check=True)
cv = Image.new('RGBA', (W, H), (8, 8, 10, 255))
im = Image.open(f'{T}/cv.png').convert('RGBA'); cv.alpha_composite(im, (0, 680))
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(cl, COVER, 150, 390, lh=190, maxw=W - 110)
cv.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * (390 + 95 - 150 * 0.35), 0, 1, 0), Image.BICUBIC)); tag(cv)
cv.convert('RGB').save(os.path.join(HERE, 'out', 'cover.jpg'), quality=92)
print('ok', round(TOTAL, 2))
