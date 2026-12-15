"""ㅋㅋ상회 이야기형 릴스: 천마산 정상석 눈칠 논란 (2026-12-14).
참고 구성: 유튜브 쇼츠 @공포스런이야기 '산에서 민폐짓했다고 논란되고 있는 여성'(원본 클립 + 댓글 캡처 + 장면마다 자막).
디자인: jobs/2026-11-17-yoondy-reel3 틀(주아체 흰색·기울임, 위 검정 띠 440, 딱지). 펀치 전환만.
src/v01.mp4 = cardnews media/20261214-kk-cheonma/video/y1.mp4 (인스타 tae___nii 릴스 DgyatX6zQfU).
댓글 카드: 원본 게시물 실제 댓글(2026-12-14 01:30 확인) 글자·좋아요 수 그대로, 아이디·프로필은 흐림.
소리: 타입캐스트 필재 내레이션 + 효과음. 배경 음악은 사용자가 앱에서 넣는다.
"""
import os, subprocess, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, 'src'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
F = os.path.join(ROOT, 'fonts'); SFX = os.path.join(ROOT, 'assets', 'sfx')
T = '/tmp/kkcheonma2'; os.makedirs(T, exist_ok=True); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
W, H, BAND = 1080, 1920, 440; VH = H - BAND
JUA = f'{F}/BMJUA.otf'; PB = f'{F}/Pretendard-Bold.otf'; PX = f'{F}/Pretendard-ExtraBold.otf'; PM = f'{F}/Pretendard-Medium.otf'
LOGO = os.path.join(ROOT, 'brand', 'logo.png')
YEL = (255, 214, 10)

TITLE = ["천마산 정상석에 눈칠하다", "욕먹은 등산객 ㅋㅋㅋ"]
COVER = ["정상석 눈칠", "민폐 논란 ㅋㅋㅋ"]
# 장면: ('clip', 원본 시작 초, 길이, 자막) / ('card', 댓글 목록, 길이, 자막, 빨간 네모 칠 글귀)
SC = [
    ('clip', 7.0, 2.3, ["눈 쌓인 천마산 정상에서"]),
    ('clip', 14.6, 2.3, ["정상석 글씨 홈에", "눈을 꾹꾹 채워 넣음"]),
    ('clip', 9.6, 2.2, ["검은 장갑까지 합류"]),
    ('clip', 21.8, 2.3, ["천마산 세 글자", "하얗게 완성"]),
    ('card', [("곰팡이핀다 균열생긴다 하시는 분들 비오고 눈오는날 꼭 산 타고 올라가서 우산씌워주다 오세요~", "3,788")], 2.8, ["근데 민폐다 균열 생긴다", "욕하는 사람들 등장"], "곰팡이핀다 균열생긴다", (os.path.join(ROOT, 'jobs', '2026-12-14-cheonma-meme', 'src', 'v13.mp4'), 0.5, ["욕이 쏟아짐"])),
    ('card', [("하다하다 돌맘들도 있네", "10,052"), ("이걸 왜 욕함? 돌구멍맘은 처음보네", "3,618")], 2.8, ["그러자 나온 말", "하다하다 돌맘까지"], "하다하다 돌맘들도 있네", (os.path.join(ROOT, 'jobs', '2026-12-14-cheonma-meme', 'src', '02.jpg'), 0.55, ["돌한테 엄마가 생김 ㅋㅋㅋ"])),
    ('card', [("검은 장갑이 야물게 잘하네 ㅋㅋ", "16,401"), ("밑에 남양주시도 해주시징", "338")], 2.8, ["정작 1등 댓글은", "검은 장갑 칭찬 ㅋㅋㅋ"], "검은 장갑이 야물게 잘하네 ㅋㅋ"),
    ('clip', 23.0, 2.6, ["민폐다 vs 별거 아니다", "댓글로 싸워주셈"]),
]
SFXS = [('bell', 0.0, -10), ('dudung', None, -8), ('smack', None, -9), ('huh', None, -9)]  # None = 4·5·6번째 장면 시작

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





def comment_card(items, hl):
    """인스타 댓글 캡처 느낌의 카드(실제 댓글 글자·좋아요 수). 아이디·프로필은 흐린 덩어리."""
    im = Image.new('RGB', (W, VH), (12, 12, 14)); d = ImageDraw.Draw(im)
    fT = ImageFont.truetype(PB, 62); fS = ImageFont.truetype(PB, 38)
    y = 110; boxes = []
    for text, likes in items:
        # 줄바꿈
        lines, cur = [], ''
        for ch in text:
            if d.textlength(cur + ch, font=fT) > W - 300: lines.append(cur); cur = ch
            else: cur += ch
        lines.append(cur)
        d.ellipse((50, y, 160, y + 110), fill=(90, 90, 96))
        blur = Image.new('RGB', (260, 40), (150, 150, 156)); im.paste(blur.filter(ImageFilter.GaussianBlur(6)), (190, y + 8))
        d.text((475, y + 28), '2일', font=fS, fill=(150, 150, 156), anchor='lm')
        ty = y + 72
        for k, l in enumerate(lines):
            d.text((190, ty + 86 * k), l, font=fT, fill=(245, 245, 245), anchor='lt')
        if hl and text.startswith(hl[:4]):
            hw = min(d.textlength(hl, font=fT), W - 300)
            boxes.append((176, ty - 12, 190 + hw + 16, ty + 80))
        ly = ty + 86 * len(lines) + 20
        d.text((190, ly), f'좋아요 {likes}개    답글 달기', font=fS, fill=(150, 150, 156), anchor='lt')
        d.text((W - 70, y + 72), '♡', font=ImageFont.truetype(PB, 50), fill=(170, 170, 176), anchor='mt')
        y = ly + 140
    # 세로 가운데로
    off = 0
    out = Image.new('RGB', (W, VH), (12, 12, 14)); out.paste(im.crop((0, 0, W, VH - off)), (0, off))
    return out, [(a, b + off, c, e + off) for a, b, c, e in boxes]

# 0) 내레이션 길이로 장면 길이 정하기 (타입캐스트 필재, cardnews 맥북 tts_queue 20261214-kk-cheonma)
GAP = 0.12
NAR = [f'{S}/tts/n{i + 1:02d}.mp3' for i in range(len(SC))]
def _dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
SC = [tuple(list(sc[:2]) + [_dur(NAR[i]) + GAP] + list(sc[3:])) for i, sc in enumerate(SC)]
# 1) 장면 영상 만들기
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
CROP = 'crop=1080:1480:0:220'
PUNCH = "scale=w='{W}*(1+0.06*max(0\\,1-t/0.12))':h='{VH}*(1+0.06*max(0\\,1-t/0.12))':eval=frame,crop={W}:{VH}"
clips, starts = [], []; t = 0.0; SUB = []  # (장면, 밈 시작 시각, 밈 자막)
for i, sc in enumerate(SC):
    kind, dur = sc[0], sc[2]; out = f'{T}/s{i:02d}.mp4'; nf = round(dur * 30); starts.append(t)
    if kind == 'clip':
        vf = f'{CROP},scale={W}:{VH}:flags=lanczos,fps=30,' + PUNCH.format(W=W, VH=VH)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{sc[1]:.3f}', '-t', f'{dur + 0.3:.3f}', '-i', f'{S}/v01.mp4', '-vf', vf, '-frames:v', str(nf), *ENC, out], check=True)
    else:
        card, boxes = comment_card(sc[1], sc[4]); p0 = f'{T}/card{i}.png'; card.save(p0)
        p1 = f'{T}/card{i}b.png'; c2 = card.copy(); d2 = ImageDraw.Draw(c2)
        for bx in boxes: d2.rectangle(bx, outline=(235, 30, 30), width=7)
        c2.save(p1)
        # 0.6초 뒤 빨간 네모
        vf = f"[0:v][1:v]overlay=0:0:enable='gte(t,0.6)',fps=30,setsar=1," + PUNCH.format(W=W, VH=VH)
        meme = sc[5] if len(sc) > 5 else None
        na = round(nf * meme[1]) if meme else nf
        oa = f'{T}/s{i:02d}a.mp4' if meme else out
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{dur + 0.2:.3f}', '-i', p0, '-loop', '1', '-t', f'{dur + 0.2:.3f}', '-i', p1,
                        '-filter_complex', vf, '-frames:v', str(na), *ENC, oa], check=True)
        if meme:
            mp, nb = meme[0], nf - na; ob = f'{T}/s{i:02d}b.mp4'
            inp = ['-stream_loop', '-1', '-i', mp] if mp.endswith('.mp4') else ['-loop', '1', '-i', mp]
            mvf = (f'scale={W}:-2:flags=lanczos,pad={W}:{VH}:0:(oh-ih)/2-120:color=0x08080a,fps=30,setsar=1,' + PUNCH.format(W=W, VH=VH))
            subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-vf', mvf, '-frames:v', str(nb), *ENC, ob], check=True)
            open(f'{T}/m{i}.txt', 'w').write(f"file '{oa}'\nfile '{ob}'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/m{i}.txt', *ENC, out], check=True)
            SUB.append((i, (t + na / 30), meme[2]))
    clips.append(out); t += nf / 30
TOTAL = t; ends = starts[1:] + [TOTAL]
open(f'{T}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in clips))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-t', f'{TOTAL:.3f}', *ENC, f'{T}/body.mp4'], check=True)

# 2) 위 띠 + 자막
top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(top).rectangle((0, 0, W, BAND), fill=(8, 8, 10, 255))
tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(tl, TITLE, 104, 285, lh=124, maxw=W - 90, shadow=False)
yc = 285 + 124 / 2 - 104 * 0.35; SH = 0.2
tl = tl.transform((W, H), Image.AFFINE, (1, SH, -SH * yc, 0, 1, 0), Image.BICUBIC)
top.alpha_composite(tl); tag(top)
ImageDraw.Draw(top).text((W - 40, 500), "영상: 인스타 tae___nii", font=ImageFont.truetype(PB, 28), fill=(235, 235, 235, 255), anchor='rs', stroke_width=2, stroke_fill=(0, 0, 0, 255))
top.save(f'{T}/top.png')
caps = []
for i, sc in enumerate(SC):
    rows = sc[3]; im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    lh = 118; y = 1490 - lh * (len(rows) - 1) / 2 + 32
    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    jua_lines(cl, rows, 94, y, lh=lh, maxw=W - 90, shadow=True)
    yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
    im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
    p = f'{T}/cap{i}.png'; im.save(p); caps.append(p)

wins = [(0 if i == 0 else starts[i] - 0.02, ends[i] - 0.02) for i in range(len(SC))]
for i, tm, rows in SUB:
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lh = 118; y = 1490 - lh * (len(rows) - 1) / 2 + 32
    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(cl, rows, 94, y, lh=lh, maxw=W - 90, shadow=True)
    yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
    im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
    p = f'{T}/sub{i}.png'; im.save(p); caps.append(p); wins.append((tm - 0.02, ends[i] - 0.02)); wins[i] = (wins[i][0], tm - 0.02)
inputs = ['-i', f'{T}/body.mp4', '-i', f'{T}/top.png'] + sum((['-i', p] for p in caps), [])
fc = f'color=c=0x08080a:s={W}x{H}:r=30:d={TOTAL:.3f}[bg];[bg][0:v]overlay=0:{BAND}:shortest=1[s0];[s0][1:v]overlay=0:0[s1]'
last = 's1'
for i in range(len(caps)):
    a, b = wins[i]
    fc += f";[{last}][{i + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[c{i}]"; last = f'c{i}'
fc += f";[{last}]setsar=1,format=yuv420p[vout]"
n0 = 2 + len(caps)
sfx_t = [(n, starts[4 + k - 1] if tt is None else tt, db) for k, (n, tt, db) in enumerate(SFXS)]
ncat = f'{T}/nar.wav'
parts = sum((['-i', NAR[i]] for i in range(len(SC))), [])
fcn = ''.join(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={ends[i] - starts[i]:.3f}[n{i}];' for i in range(len(SC)))
fcn += ''.join(f'[n{i}]' for i in range(len(SC))) + f'concat=n={len(SC)}:v=0:a=1[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *parts, '-filter_complex', fcn, '-map', '[a]', ncat], check=True)
ains = ['-i', ncat] + sum((['-i', f'{SFX}/{n}.mp3'] for n, _, _ in sfx_t), [])
for k, (n, tt, db) in enumerate(sfx_t):
    ms = int(tt * 1000); fc += f';[{n0 + 1 + k}:a]adelay={ms}|{ms},volume={db}dB[x{k}]'
fc += f';[{n0}:a]' + ''.join(f'[x{k}]' for k in range(len(sfx_t))) + f'amix=inputs={1 + len(sfx_t)}:normalize=0,alimiter=limit=0.95,apad,atrim=0:{TOTAL:.3f}[aout]'
out = os.path.join(HERE, 'out', 'reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, *ains, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{TOTAL:.3f}',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)

# 커버
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '8.0', '-i', f'{S}/v01.mp4', '-frames:v', '1', '-vf', 'crop=1080:840:0:250', f'{T}/cv.png'], check=True)
cv = Image.new('RGBA', (W, H), (8, 8, 10, 255))
im = Image.open(f'{T}/cv.png').convert('RGBA').resize((W, 840), Image.LANCZOS); cv.alpha_composite(im, (0, 640))
for bx in [(150, 830, 340, 1000), (880, 1120, 1080, 1330)]:  # 일반인 옆얼굴 흐리게
    cv.paste(cv.crop(bx).filter(ImageFilter.GaussianBlur(28)), bx[:2])
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(cl, COVER, 150, 390, lh=190, maxw=W - 110)
cv.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * (390 + 95 - 150 * 0.35), 0, 1, 0), Image.BICUBIC)); tag(cv)
cv.convert('RGB').save(os.path.join(HERE, 'out', 'cover.jpg'), quality=92)
print('ok', round(TOTAL, 2), [round(s, 2) for s in starts])
