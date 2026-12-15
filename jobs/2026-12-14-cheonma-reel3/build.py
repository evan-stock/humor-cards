"""ㅋㅋ상회 이야기형 릴스 3차: 천마산 정상석 눈칠 논란 (2026-12-14).
참고: 유튜브 쇼츠 '산에서 민폐짓했다고 논란되고 있는 여성'(SklKyNI1Yy4) Gemini 분석
 (/mnt/project-files/kk-issue/ref/ref_short_analysis_SklKyNI1Yy4.md):
 원본은 정지 화면 + 천천히 줌인, 비판 대목 흑백, 감정 대목만 밈·일러스트, 자막은 내레이션 구절마다, 2.5초 안팎 컷.
디자인: yoondy-reel3 틀(주아체 흰색·기울임, 위 검정 띠 440, 딱지).
src/v01.mp4 = cardnews media/20261214-kk-cheonma/video/y1.mp4 (인스타 tae___nii). 내레이션: 타입캐스트 필재(cardnews media/20261214-kk-cheonma3/tts).
밈: jobs/memes-pepe-pinterest, jobs/2026-12-14-cheonma-meme(네이버 블로그 페페), jobs/2026-12-14-cheonma-meme2(이라스토야 화난 여자).
"""
import os, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(HERE, 'src'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
F = os.path.join(ROOT, 'fonts'); SFX = os.path.join(ROOT, 'assets', 'sfx'); J = os.path.join(ROOT, 'jobs')
T = '/tmp/kkcheonma3'; os.makedirs(T, exist_ok=True); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
W, H, BAND = 1080, 1920, 440; VH = H - BAND
JUA = f'{F}/BMJUA.otf'; PB = f'{F}/Pretendard-Bold.otf'; PX = f'{F}/Pretendard-ExtraBold.otf'; PM = f'{F}/Pretendard-Medium.otf'
LOGO = os.path.join(ROOT, 'brand', 'logo.png')
YEL = (255, 214, 10)
PEPE = f'{J}/memes-pepe-pinterest/src'
TITLE = ["천마산 정상석에 눈칠하다", "욕먹은 등산객 ㅋㅋㅋ"]
COVER = ["정상석 눈칠", "민폐 논란 ㅋㅋㅋ"]
# 장면 = 내레이션 한 줄. ('still', 원본 초, 흑백?) / ('meme', 경로) / ('card', 댓글들, 빨간 네모 글귀, 뒤에 붙일 밈 경로 또는 None)
# 자막: 내레이션을 구절 둘로 나눠 바꿈(caps 두 줄 목록)
SC = [
    (('still', 7.0, False), [["눈 쌓인 천마산 정상에서"], ["찍힌 영상 하나가"]], 'swish'),
    (('still', 0.6, False), [["좋아요 8만 개 넘기며"], ["난리가 났는데"]], None),
    (('still', 3.2, False), [["정상석에 새겨진"], ["천마산 세 글자 홈에"]], None),
    (('still', 15.0, False), [["눈을 꾹꾹"], ["채워 넣은 거임"]], None),
    (('still', 22.4, False), [["검은 장갑까지 합류해서"], ["하얗게 완성"]], 'dingdongdang'),
    (('still', 12.0, True), [["일부에선 곰팡이 핀다"], ["균열 생긴다며"]], 'chills'),
    (('meme', f'{J}/2026-12-14-cheonma-meme2/src/01.jpg'), [["민폐라는 소리까지", "나왔는데"]], 'buzz_wrong'),
    (('card', [("하다하다 돌맘들도 있네", "10,052"), ("이걸 왜 욕함? 돌구멍맘은 처음보네", "3,618")], "하다하다 돌맘들도 있네", f'{J}/2026-12-14-cheonma-meme/src/02.jpg'), [["정작 반응은"], ["하다하다 돌맘들도 있네 ㅋㅋㅋ"]], 'smack'),
    (('meme', f'{PEPE}/06.jpg'), [["눈은 어차피", "녹는 건데 말이죠"]], 'huh'),
    (('card', [("검은 장갑이 야물게 잘하네 ㅋㅋ", "16,401"), ("밑에 남양주시도 해주시징", "338")], "검은 장갑이 야물게 잘하네 ㅋㅋ", f'{PEPE}/18.jpg'), [["1등 댓글은"], ["검은 장갑이 야물게 잘하네 ㅋㅋ"]], None),
    (('still', 23.2, False), [["여러분은 어떰?"], ["민폐다 vs 별거 아니다"]], 'bell'),
]
NAR = [f'{S}/tts/m{i + 1:02d}.mp3' for i in range(len(SC))]
WORDS = [f'{S}/tts/m{i + 1:02d}.json' for i in range(len(SC))]
GAP = 0.08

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


def _dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
DUR = [_dur(f) + GAP for f in NAR]

def split_time(i, k):
    """내레이션 i의 자막을 k개로 나눌 때 두 번째 자막 시작(장면 기준 초): 단어 시각 중 글자 수 비율이 맞는 곳"""
    try: ws = json.load(open(WORDS[i]))
    except Exception: ws = []
    if k < 2 or not ws: return []
    first = ''.join(SC[i][1][0]).replace(' ', ''); tot = sum(len(''.join(c).replace(' ', '')) for c in SC[i][1])
    acc = 0
    for w in ws:
        acc += len(w['text'].replace(' ', ''))
        if acc >= len(first): return [w['end'] + 0.02]
    return [DUR[i] / 2]

ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
PUNCH = "scale=w='{W}*(1+0.06*max(0\\,1-t/0.12))':h='{VH}*(1+0.06*max(0\\,1-t/0.12))':eval=frame,crop={W}:{VH}"

def kenburns(img_path, nf, out, zin=True, shake=False):
    """정지 그림을 천천히 줌인(또는 줌아웃). 2026-12-14 사용자: 펀치 빼고 참고 쇼츠처럼 컷 + 천천히 줌만.
    shake=True: 감정 대목(화난 일러스트)만 참고 쇼츠처럼 살짝 흔들림"""
    z = f"1+0.10*on/{nf}" if zin else f"1.10-0.10*on/{nf}"
    sx = "+14*sin(on*2.1)" if shake else ""; sy = "+10*cos(on*2.7)" if shake else ""
    vf = f"scale={W * 2}:{VH * 2},zoompan=z='{z}':x='iw/2-(iw/zoom/2){sx}':y='ih/2-(ih/zoom/2){sy}':d={nf}:s={W}x{VH}:fps=30,setsar=1"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', img_path, '-vf', vf, '-frames:v', str(nf), *ENC, out], check=True)

def meme_canvas(path):
    im = Image.open(path).convert('RGB'); bg = Image.new('RGB', (W, VH), (8, 8, 10))
    fit = ImageOps.contain(im, (W - 60, 900)); bg.paste(fit, ((W - fit.width) // 2, 60 + (900 - fit.height) // 2))
    return bg

clips, starts, SUBT = [], [], []; t = 0.0
for i, (sc, caps_rows, _) in enumerate(SC):
    nf = round(DUR[i] * 30); out = f'{T}/s{i:02d}.mp4'; starts.append(t); kind = sc[0]
    if kind == 'still':
        fr = f'{T}/fr{i}.png'
        vf = 'crop=1080:1480:0:220' + (',hue=s=0,eq=contrast=1.15' if sc[2] else '')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{sc[1]:.2f}', '-i', f'{S}/v01.mp4', '-frames:v', '1', '-vf', vf, fr], check=True)
        kenburns(fr, nf, out, zin=(i % 2 == 0))
    elif kind == 'meme':
        p = f'{T}/mm{i}.png'; meme_canvas(sc[1]).save(p); kenburns(p, nf, out, zin=True, shake=(i == 6))
    else:
        cardim, boxes = comment_card(sc[1], sc[2]); c2 = cardim.copy(); d2 = ImageDraw.Draw(c2)
        for bx in boxes: d2.rectangle(bx, outline=(235, 30, 30), width=7)
        na = round(nf * 0.68) if sc[3] else nf  # 댓글 카드를 충분히 보여주고 끝 30%만 밈
        p1 = f'{T}/card{i}.png'; c2.save(p1); oa = f'{T}/s{i:02d}a.mp4'
        kenburns(p1, na, oa if sc[3] else out)
        if sc[3]:
            p2 = f'{T}/mm{i}.png'; meme_canvas(sc[3]).save(p2); ob = f'{T}/s{i:02d}b.mp4'; kenburns(p2, nf - na, ob)
            open(f'{T}/m{i}.txt', 'w').write(f"file '{oa}'\nfile '{ob}'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/m{i}.txt', *ENC, out], check=True)
    clips.append(out)
    # 자막 구간
    st = split_time(i, len(caps_rows)); bounds = [0.0] + st + [nf / 30]
    for k, rows in enumerate(caps_rows):
        SUBT.append((t + bounds[k], t + bounds[k + 1], rows))
    t += nf / 30
TOTAL = t
# 장면 전환: 참고 쇼츠 원본을 1/30초로 확인(2026-12-14) → 기본은 그냥 컷, 중요한 곳만
#  'whip' = 들어오는 장면 첫 0.13초 가로 모션 블러로 휙 쓸림, 'wave' = 첫 0.13초 물결 일렁임(흑백 전환 때).
HEADFX = {1: 'whip', 5: 'wave', 7: 'whip', 9: 'whip'}
HN = 4
final = []
for i, c in enumerate(clips):
    fxn = HEADFX.get(i)
    if not fxn: final.append(c); continue
    hd, tl = f'{T}/h{i:02d}.mp4', f'{T}/t{i:02d}.mp4'
    if fxn == 'whip':
        hv = "gblur=sigma=55:sigmaV=0.3:steps=3"
    else:
        hv = (f"format=rgb24,geq=r='r(X+28*sin(Y/22+N*2.5),Y)':g='g(X+28*sin(Y/22+N*2.5),Y)':b='b(X+28*sin(Y/22+N*2.5),Y)',format=yuv420p")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c, '-vf', hv, '-frames:v', str(HN), *ENC, hd], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c, '-vf', f'select=gte(n\\,{HN}),setpts=N/30/TB', *ENC, tl], check=True)
    open(f'{T}/hl{i}.txt', 'w').write(f"file '{hd}'\nfile '{tl}'\n")
    o = f'{T}/fx{i:02d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/hl{i}.txt', *ENC, o], check=True)
    final.append(o)
open(f'{T}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in final))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-t', f'{TOTAL:.3f}', *ENC, f'{T}/body.mp4'], check=True)

top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(top).rectangle((0, 0, W, BAND), fill=(8, 8, 10, 255))
tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(tl, TITLE, 104, 285, lh=124, maxw=W - 90, shadow=False)
yc = 285 + 124 / 2 - 104 * 0.35; SH = 0.2
tl = tl.transform((W, H), Image.AFFINE, (1, SH, -SH * yc, 0, 1, 0), Image.BICUBIC)
top.alpha_composite(tl); tag(top)
ImageDraw.Draw(top).text((W - 40, 500), "영상: 인스타 tae___nii", font=ImageFont.truetype(PB, 28), fill=(235, 235, 235, 255), anchor='rs', stroke_width=2, stroke_fill=(0, 0, 0, 255))
top.save(f'{T}/top.png')
caps = []
for j, (a, b, rows) in enumerate(SUBT):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lh = 118; y = 1490 - lh * (len(rows) - 1) / 2 + 32
    cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(cl, rows, 94, y, lh=lh, maxw=W - 90, shadow=True)
    yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
    im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
    p = f'{T}/cap{j}.png'; im.save(p); caps.append(p)
inputs = ['-i', f'{T}/body.mp4', '-i', f'{T}/top.png'] + sum((['-i', p] for p in caps), [])
fc = f'color=c=0x08080a:s={W}x{H}:r=30:d={TOTAL:.3f}[bg];[bg][0:v]overlay=0:{BAND}:shortest=1[s0];[s0][1:v]overlay=0:0[s1]'
last = 's1'
for j, (a, b, _) in enumerate(SUBT):
    fc += f";[{last}][{j + 2}:v]overlay=0:0:enable='between(t,{max(0, a - 0.02):.3f},{b - 0.02:.3f})'[c{j}]"; last = f'c{j}'
fc += f";[{last}]setsar=1,format=yuv420p[vout]"
# 소리: 내레이션 이어 붙이기 + 효과음
parts = sum((['-i', f] for f in NAR), [])
fcn = ''.join(f'[{i}:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={DUR[i]:.3f},atrim=0:{round(DUR[i]*30)/30:.4f}[n{i}];' for i in range(len(SC)))
fcn += ''.join(f'[n{i}]' for i in range(len(SC))) + f'concat=n={len(SC)}:v=0:a=1[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *parts, '-filter_complex', fcn, '-map', '[a]', f'{T}/nar.wav'], check=True)
sfx = [(SC[i][2], starts[i]) for i in range(len(SC)) if SC[i][2]]
n0 = 2 + len(caps)
ains = ['-i', f'{T}/nar.wav'] + sum((['-i', f'{SFX}/{n}.mp3'] for n, _ in sfx), [])
for k, (n, tt) in enumerate(sfx):
    ms = int(tt * 1000); fc += f';[{n0 + 1 + k}:a]adelay={ms}|{ms},volume=-9dB[x{k}]'
fc += f';[{n0}:a]' + ''.join(f'[x{k}]' for k in range(len(sfx))) + f'amix=inputs={1 + len(sfx)}:normalize=0,alimiter=limit=0.95,apad,atrim=0:{TOTAL:.3f}[aout]'
out = os.path.join(HERE, 'out', 'reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, *ains, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{TOTAL:.3f}',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)

# 커버
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '8.0', '-i', f'{S}/v01.mp4', '-frames:v', '1', '-vf', 'crop=1080:840:0:250', f'{T}/cv.png'], check=True)
cv = Image.new('RGBA', (W, H), (8, 8, 10, 255))
im = Image.open(f'{T}/cv.png').convert('RGBA').resize((W, 840), Image.LANCZOS); cv.alpha_composite(im, (0, 640))
for bx in [(150, 830, 340, 1000), (880, 1120, 1080, 1330)]:
    cv.paste(cv.crop(bx).filter(ImageFilter.GaussianBlur(28)), bx[:2])
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(cl, COVER, 150, 390, lh=190, maxw=W - 110)
cv.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * (390 + 95 - 150 * 0.35), 0, 1, 0), Image.BICUBIC)); tag(cv)
cv.convert('RGB').save(os.path.join(HERE, 'out', 'cover.jpg'), quality=92)
print('ok', round(TOTAL, 2), [round(s, 2) for s in starts])
