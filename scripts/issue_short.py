"""ㅋㅋ상회 이슈 쇼츠 '참고 틀' 렌더러 (2026-12-14).

참고: 유튜브 쇼츠 SklKyNI1Yy4 '산에서 민폐짓했다고 논란되고 있는 여성'을 1080x1920 원본에서 재서 그대로 옮긴 틀.
  - 검은 바탕. 위 제목 2줄(G마켓 산스 Bold, 1줄 흰색 / 2줄 노랑 #F6FE03), 글자 위 186~284, 315~419.
  - 가운데 사진 칸: 가로 꽉(1080) x 세로 792, y 477~1268. 정지 화면 + 천천히 줌. 비판 대목만 흑백.
  - 칸 바로 아래(y 1298~) 자막 1~2줄, 줄 간격 100. 역할별 색:
      narr 하늘색 #0294FC (주아체) / hl 노랑 / white 흰색 / red 빨강 #F81A13 (주아체)
      quote 분홍 #F9C1CF, cmt 민트 #71FEFB (연성체, 따옴표 인용·댓글)
  - 전환: 기본 컷. whip(가로 모션 블러 0.13초), wave(물결 0.13초)는 지정한 곳만.
  - 아래 1/3은 비움(유튜브·인스타 버튼 자리).
사용: python3 scripts/issue_short.py jobs/<id>/spec.json
spec 형식은 jobs/2026-12-14-cheonma-ref/spec.json 참고.
"""
import os, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
F = os.path.join(ROOT, 'fonts')
W, H = 1080, 1920
BOX_Y, BOX_H = 477, 792
SUB_Y, SUB_LH = 1298, 100
GM = f'{F}/GmarketSansBold.otf'; JUA = f'{F}/BMJUA.otf'; YS = f'{F}/YeonSung-Regular.ttf'
PM = f'{F}/Pretendard-Medium.otf'; PB = f'{F}/Pretendard-Bold.otf'; GH = f'{F}/GrandHotel-Regular.ttf'
STY = {
    'narr': (JUA, (2, 148, 252)), 'hl': (JUA, (246, 254, 3)), 'white': (JUA, (255, 255, 255)),
    'red': (JUA, (248, 26, 19)), 'quote': (YS, (249, 193, 207)), 'cmt': (YS, (113, 254, 251)),
}
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']


def run(*a): subprocess.run(list(a), check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)


def fit_font(path, lines, size, maxw, d):
    while size > 30:
        f = ImageFont.truetype(path, size)
        if max(d.textlength(l, font=f) for l in lines) <= maxw: return f
        size -= 2
    return ImageFont.truetype(path, size)


# ---------- 사진 칸 그림 ----------
def cover(im, cy=0.5, cx=0.5):
    """그림을 1080x792 칸에 꽉 채워 자름. cy/cx = 자를 중심(0~1)"""
    s = max(W / im.width, BOX_H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(0, round(im.width * cx - W / 2)), im.width - W); y = min(max(0, round(im.height * cy - BOX_H / 2)), im.height - BOX_H)
    return im.crop((x, y, x + W, y + BOX_H))


def contain(im, bg=(0, 0, 0)):
    out = Image.new('RGB', (W, BOX_H), bg); fit = ImageOps.contain(im, (W, BOX_H))
    out.paste(fit, ((W - fit.width) // 2, (BOX_H - fit.height) // 2)); return out


def bubble(im, text, x=0, y=500):
    """원작자 자막 인용: 흰 네모에 검은 글씨(참고 쇼츠처럼 칸 왼쪽에 붙음)"""
    d = ImageDraw.Draw(im); lines = text.split('\n'); f = ImageFont.truetype(PM, 70)
    tw = max(d.textlength(l, font=f) for l in lines); lh = 92
    d.rectangle((x, y, x + tw + 56, y + lh * len(lines) + 34), fill=(255, 255, 255))
    for k, l in enumerate(lines): d.text((x + 28, y + 17 + lh * k), l, font=f, fill=(0, 0, 0))
    return im


def comments(items, hl=None):
    """인스타 댓글 캡처 느낌(어두운 화면). items=[(글, 좋아요)]. 아이디·프로필은 흐린 덩어리. hl 글귀에 빨간 네모."""
    im = Image.new('RGB', (W, BOX_H), (14, 14, 16)); d = ImageDraw.Draw(im)
    fT = ImageFont.truetype(PB, 58); fS = ImageFont.truetype(PB, 36); y = 70
    for text, likes in items:
        lines, cur = [], ''
        for ch in text:
            if d.textlength(cur + ch, font=fT) > W - 290: lines.append(cur); cur = ch
            else: cur += ch
        lines.append(cur)
        d.ellipse((50, y, 140, y + 90), fill=(80, 80, 86))
        im.paste(Image.new('RGB', (220, 34), (140, 140, 146)).filter(ImageFilter.GaussianBlur(5)), (170, y + 4))
        d.text((410, y + 21), '2일', font=fS, fill=(150, 150, 156), anchor='lm')
        ty = y + 56
        for k, l in enumerate(lines): d.text((170, ty + 76 * k), l, font=fT, fill=(240, 240, 240))
        if hl and hl in text:
            pre = text.split(hl)[0]; x0 = 170 + d.textlength(pre, font=fT)
            d.rectangle((x0 - 10, ty - 6, x0 + d.textlength(hl, font=fT) + 10, ty + 72), outline=(235, 30, 30), width=6)
        ly = ty + 76 * len(lines) + 14
        d.text((170, ly), (f'좋아요 {likes}개     ' if likes is not None else '') + '답글 달기', font=fS, fill=(150, 150, 156))
        d.text((W - 70, y + 60), '♡', font=ImageFont.truetype(PB, 46), fill=(170, 170, 176), anchor='mt')
        y = ly + 110
    return im


def insta_logo():
    im = Image.new('RGB', (W, BOX_H), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((W / 2, BOX_H / 2), 'Instagram', font=ImageFont.truetype(GH, 190), fill=(20, 20, 20), anchor='mm'); return im


def shot_image(sh, job, tmp, key):
    k = sh['type']
    if k == 'still':
        p = f'{tmp}/{key}_raw.png'
        run('ffmpeg', '-v', 'error', '-y', '-ss', f"{sh['t']:.2f}", '-i', os.path.join(job, sh['src']), '-frames:v', '1', p)
        im = cover(Image.open(p).convert('RGB'), sh.get('cy', 0.5), sh.get('cx', 0.5))
    elif k == 'image':
        im = Image.open(os.path.join(job, sh['src'])).convert('RGB')
        im = cover(im, sh.get('cy', 0.5)) if sh.get('fit', 'contain') == 'cover' else contain(im, tuple(sh.get('bg', (255, 255, 255))))
    elif k == 'comments':
        im = comments(sh['items'], sh.get('hl'))
    elif k == 'insta':
        im = insta_logo()
    elif k == 'titlecard':  # 참고 쇼츠 첫 2초: 검은 칸 가운데 회색 띠에 제목 한 줄
        im = Image.new('RGB', (W, BOX_H), (0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle((0, BOX_H // 2 - 70, W, BOX_H // 2 + 70), fill=(52, 52, 52))
        d.text((W / 2, BOX_H / 2), sh['text'], font=fit_font(PM, [sh['text']], 44, 980, d), fill=(235, 235, 235), anchor='mm')
    else:
        raise ValueError(k)
    if sh.get('bw'): im = ImageOps.grayscale(im).convert('RGB'); im = Image.eval(im, lambda v: max(0, min(255, int((v - 128) * 1.15 + 128))))
    if sh.get('bubble'): bubble(im, sh['bubble'], sh.get('bx', 0), sh.get('by', 470))
    p = f'{tmp}/{key}.png'; im.save(p); return p


def kenburns(img, nf, out, zoom='in', shake=False):
    z = {'in': f'1+0.08*on/{nf}', 'out': f'1.08-0.08*on/{nf}'}.get(zoom, '1')
    sx = '+10*sin(on*2.3)' if shake else ''; sy = '+7*cos(on*2.9)' if shake else ''
    vf = f"scale={W * 2}:{BOX_H * 2},zoompan=z='{z}':x='iw/2-(iw/zoom/2){sx}':y='ih/2-(ih/zoom/2){sy}':d={nf}:s={W}x{BOX_H}:fps=30,setsar=1"
    run('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', img, '-vf', vf, '-frames:v', str(nf), *ENC, out)


def head_fx(clip, kind, tmp, key, hn=4):
    if kind == 'whip': hv = 'gblur=sigma=55:sigmaV=0.3:steps=3'
    else: hv = "format=rgb24,geq=r='r(X+26*sin(Y/22+N*2.5),Y)':g='g(X+26*sin(Y/22+N*2.5),Y)':b='b(X+26*sin(Y/22+N*2.5),Y)',format=yuv420p"
    hd, tl, o = f'{tmp}/{key}_h.mp4', f'{tmp}/{key}_t.mp4', f'{tmp}/{key}_fx.mp4'
    run('ffmpeg', '-v', 'error', '-y', '-i', clip, '-vf', hv, '-frames:v', str(hn), *ENC, hd)
    run('ffmpeg', '-v', 'error', '-y', '-i', clip, '-vf', f'select=gte(n\\,{hn}),setpts=N/30/TB', *ENC, tl)
    open(f'{tmp}/{key}_l.txt', 'w').write(f"file '{hd}'\nfile '{tl}'\n")
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/{key}_l.txt', *ENC, o); return o


# ---------- 글자 ----------
def title_layer(lines):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    f = fit_font(GM, lines, 118, 960, d)
    for k, (l, col) in enumerate(zip(lines, [(255, 255, 255), (246, 254, 3)])):
        d.text((W / 2, 284 + 131 * k), l, font=f, fill=col, anchor='ms', stroke_width=1, stroke_fill=col)
    return im


def sub_layer(lines, style):
    font, col = STY[style]; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = fit_font(font, lines, 76 if font == JUA else 82, 900, d)
    for k, l in enumerate(lines): d.text((W / 2, SUB_Y + 4 + SUB_LH * k), l, font=f, fill=col, anchor='mt')
    return im


def split_times(words, subs, total):
    """자막 n개를 단어 시각에 맞춰 나눔: 각 자막 글자 수 누적에 맞는 단어 끝 시각"""
    if len(subs) < 2 or not words: return [total * (k + 1) / len(subs) for k in range(len(subs) - 1)]
    lens = [len(''.join(s['lines']).replace(' ', '').replace('"', '')) for s in subs]; out = []; acc = 0; need = 0
    for k in range(len(subs) - 1):
        need += lens[k]; acc = 0
        for w in words:
            acc += len(w['text'].replace(' ', ''))
            if acc >= need: out.append(w['end'] + 0.03); break
        else: out.append(total * (k + 1) / len(subs))
    return out


def scene_audio(tts, job, tmp, i, part_gap=0.12):
    """tts = 파일 경로 하나, 또는 [{"src": 경로, "upto": "단어"(그 단어까지만 자름)}, ...] 목록(남자 내레이션 + 여자 댓글 읽기처럼 이어 붙일 때).
    돌려주는 것: 장면 소리 wav, 장면 기준 단어 시각 목록"""
    parts = [{'src': tts}] if isinstance(tts, str) else tts
    files, words, off = [], [], 0.0
    for k, pt in enumerate(parts):
        src = os.path.join(job, pt['src']); wj = src[:-4] + '.json'; ws = json.load(open(wj)) if os.path.exists(wj) else []
        end = dur(src)
        if pt.get('upto'):
            hit = [w for w in ws if pt['upto'] in w['text']]
            end = hit[0]['end'] + 0.05 if hit else end; ws = [w for w in ws if w['end'] <= end + 0.01]
        o = f'{tmp}/a{i:02d}_{k}.wav'
        run('ffmpeg', '-v', 'error', '-y', '-i', src, '-t', f'{end:.3f}', '-af', f'aresample=44100,aformat=channel_layouts=stereo,apad=pad_dur={part_gap if k < len(parts) - 1 else 0}', o)
        words += [{**w, 'start': w['start'] + off, 'end': w['end'] + off} for w in ws]; off += dur(o); files.append(o)
    if len(files) == 1 and isinstance(tts, str): return os.path.join(job, tts), words
    out = f'{tmp}/a{i:02d}.wav'
    run('ffmpeg', '-v', 'error', '-y', *sum((['-i', f] for f in files), []), '-filter_complex', ''.join(f'[{k}:a]' for k in range(len(files))) + f'concat=n={len(files)}:v=0:a=1', out)
    return out, words


def main(spec_path):
    job = os.path.dirname(os.path.abspath(spec_path)); spec = json.load(open(spec_path))
    tmp = f"/tmp/issue_short/{os.path.basename(job)}"; os.makedirs(tmp, exist_ok=True); os.makedirs(f'{job}/out', exist_ok=True)
    gap = spec.get('gap', 0.06); clips, subs, nars, sfx, t = [], [], [], [], 0.0
    for i, sc in enumerate(spec['scenes']):
        nar, words = scene_audio(sc['tts'], job, tmp, i); d = dur(nar) + gap; nf = round(d * 30); nars.append((nar, nf / 30))
        cuts = split_times(words, sc['subs'], d)
        bounds = [0.0] + cuts + [nf / 30]
        for k, s in enumerate(sc['subs']): subs.append((t + bounds[k], t + bounds[k + 1], s))
        shots = sc['shots']
        # 장면 안 사진 바꾸는 시점: 'at' = 자막 번호(그 자막 시작에서 바뀜)
        sb = [0.0] + [bounds[s.get('at', k)] for k, s in enumerate(shots) if k > 0] + [nf / 30]
        for k, sh in enumerate(shots):
            key = f's{i:02d}_{k}'; n = round(sb[k + 1] * 30) - round(sb[k] * 30)
            img = shot_image(sh, job, tmp, key); out = f'{tmp}/{key}.mp4'
            kenburns(img, n, out, sh.get('zoom', 'in' if (i + k) % 2 == 0 else 'out'), sh.get('shake', False))
            if sh.get('fx'): out = head_fx(out, sh['fx'], tmp, key)
            clips.append(out)
            if sh.get('sfx'): sfx.append((os.path.join(job, sh['sfx']), t + round(sb[k] * 30) / 30 + sh.get('sfx_off', 0), sh.get('sfx_db', -9)))
        for e in sc.get('sfx', []):  # 장면 안 특정 자막이 뜰 때 효과음: {"src", "at_sub": 자막 번호, "db"}
            sfx.append((os.path.join(job, e['src']), t + bounds[e.get('at_sub', 0)] + e.get('off', 0), e.get('db', -9)))
        t += nf / 30
    total = t
    open(f'{tmp}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in clips))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt', *ENC, f'{tmp}/box.mp4')
    title_layer(spec['title']).save(f'{tmp}/bg.png')
    caps = []
    for j, (a, b, s) in enumerate(subs):
        p = f'{tmp}/cap{j}.png'; sub_layer(s['lines'], s.get('style', 'narr')).save(p); caps.append((p, a, b))
    ins = ['-loop', '1', '-t', f'{total:.3f}', '-i', f'{tmp}/bg.png', '-i', f'{tmp}/box.mp4'] + sum((['-i', p] for p, _, _ in caps), [])
    fc = f'[0:v][1:v]overlay=0:{BOX_Y}:shortest=1[v0]'; last = 'v0'
    for j, (_, a, b) in enumerate(caps):
        fc += f";[{last}][{j + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b - 0.001:.3f})'[v{j + 1}]"; last = f'v{j + 1}'
    fc += f';[{last}]format=yuv420p[vout]'
    # 소리: 내레이션 이어 붙이기 (+ 배경음 있으면 작게)
    na = len(caps) + 2; ains = sum((['-i', n] for n, _ in nars), [])
    fc += ';' + ''.join(f'[{na + i}:a]aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{L:.4f}[n{i}];' for i, (_, L) in enumerate(nars))
    fc += ''.join(f'[n{i}]' for i in range(len(nars))) + f'concat=n={len(nars)}:v=0:a=1[nar]'
    # 효과음: 사진이 바뀌는 순간(shot 'sfx'), 내레이션보다 -9dB 안팎
    if sfx:
        n0 = na + len(nars) + (1 if spec.get('bgm') else 0)
        for k, (f, at, db) in enumerate(sfx):
            ains += ['-i', f]; ms = max(0, int(at * 1000))
            fc += f';[{n0 + k}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume={db}dB[x{k}]'
        fc += ';[nar]' + ''.join(f'[x{k}]' for k in range(len(sfx))) + f'amix=inputs={1 + len(sfx)}:normalize=0:duration=first[nar2]'
        fc = fc  # 아래에서 nar2 사용
    nar_lbl = 'nar2' if sfx else 'nar'
    if spec.get('bgm'):
        ains += ['-stream_loop', '-1', '-i', os.path.join(job, spec['bgm'])]
        fc += f";[{na + len(nars)}:a]volume={spec.get('bgm_vol', 0.12)},atrim=0:{total:.3f}[bg];[{nar_lbl}][bg]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]"
    else:
        fc += f';[{nar_lbl}]alimiter=limit=0.95[aout]'
    out = f'{job}/out/reel.mp4'
    run('ffmpeg', '-v', 'error', '-y', *ins, *ains, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.3f}',
        '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out)
    # 커버 = 첫 장면 프레임
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(spec.get('cover_t', 0.5)), '-i', out, '-frames:v', '1', '-q:v', '2', f'{job}/out/cover.jpg')
    print('ok', round(total, 2), 'scenes', len(spec['scenes']), 'subs', len(subs))


if __name__ == '__main__':
    main(sys.argv[1])
