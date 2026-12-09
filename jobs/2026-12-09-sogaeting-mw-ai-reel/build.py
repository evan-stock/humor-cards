"""ㅋㅋ상회 남녀 비교 1화: '소개팅 전날 밤 남자 vs 여자' AI 영상 릴스.
영상: Google Flow(Omni 1.2 Flash)로 만든 8초 세로 영상 3개(src/v_man, v_woman, v_cafe), 원본 소리 사용.
디자인: retire20 릴스 틀(위 검정 띠 흰색 기울임 제목, 아래 주아체 흰 자막, @kk.sanghoe 딱지, 첫 프레임 흔들림, 장면 펀치 인).
"""
import os, subprocess, importlib.util
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
S = os.path.join(HERE, 'src'); T = '/tmp/kksogae'; os.makedirs(T, exist_ok=True)
W, H, BAND = 1080, 1920, 440; VH = H - BAND
JUA = f'{ROOT}/fonts/BMJUA.otf'; PB = f'{ROOT}/fonts/Pretendard-Bold.otf'; PX = f'{ROOT}/fonts/Pretendard-ExtraBold.otf'

# retire20 build.py의 jua_lines, tag 그대로 가져오기(전역 값만 맞춤)
src = open(f'{ROOT}/jobs/2026-12-06-retire20-tts-reel/build.py').read()
ns = {'Image': Image, 'ImageDraw': ImageDraw, 'ImageFont': ImageFont, 'ImageFilter': __import__('PIL.ImageFilter', fromlist=['x']),
      'W': W, 'JUA': JUA, 'PX': PX, 'ROOT': ROOT, 'YEL': (255, 214, 10)}
start = src.index('def runs'); end = src.index('def photo')
exec(src[start:end], ns); jua_lines, tag = ns['jua_lines'], ns['tag']

# (파일, 시작, 끝, 속도, [(자막 줄, 장면 안 시작초)])
SEG = [
    ('v_man', 0.5, 5.5, 1.0, [(["남자의 소개팅 전날 밤"], 0.0), (["알림 확인", "냄새 체크 끝"], 2.0)]),
    ('v_woman', 0.0, 6.4, 1.4, [(["여자의 소개팅 전날 밤"], 0.0), (["3시간째", "옷 고르는 중"], 2.0)]),
    ('v_cafe', 0.0, 6.6, 1.0, [(["그리고 다음 날"], 0.0), (["누가 더 현실이냐", "댓글로 싸워주셈"], 2.6)]),
]
TITLE = ["소개팅 전날 밤", "남자 vs 여자ㅋㅋㅋ"]
COVER = ["소개팅 전날 밤", "남자 vs 여자ㅋㅋㅋ"]
SRC_TXT = "AI로 만든 상황극"
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30']
# 1180폭으로 키워 위아래를 잘라 1080x1480 영상 칸에 맞춤(아래쪽 Flow 반짝이 표시도 잘려 나감)
VF = ("scale=1180:2098,crop=1080:1480:50:300,"
      "scale=w='2*trunc(540*max(1,1+0.06*exp(-t*14)))':h=-2:eval=frame,crop=1080:1480,setsar=1,fps=30")

clips, starts, t = [], [], 0.0
for i, (f, a, b, sp, _) in enumerate(SEG):
    o = f'{T}/seg{i}.mp4'; dur = (b - a) / sp
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', f'{S}/{f}.mp4',
                    '-filter_complex', f'[0:v]setpts=(PTS-STARTPTS)/{sp},{VF}[v];[0:a]atempo={sp},aresample=44100[a]',
                    '-map', '[v]', '-map', '[a]', '-t', f'{dur:.3f}', *ENC, '-c:a', 'aac', '-ar', '44100', o], check=True)
    clips.append(o); starts.append(t); t += dur
TOTAL = t
open(f'{T}/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in clips))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', *ENC, '-c:a', 'aac', f'{T}/body.mp4'], check=True)

top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(top).rectangle((0, 0, W, BAND), fill=(8, 8, 10, 255))
tl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
jua_lines(tl, TITLE, 104, 285, lh=124, maxw=W - 90, shadow=False)
yc = 285 + 124 / 2 - 104 * 0.35
top.alpha_composite(tl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC)); tag(top)
ImageDraw.Draw(top).text((W - 40, BAND + 40), SRC_TXT, font=ImageFont.truetype(PB, 26), fill=(225, 225, 225, 255), anchor='rs', stroke_width=2, stroke_fill=(0, 0, 0, 255))
top.save(f'{T}/top.png')

caps = []  # (png, 시작, 끝)
for i, (_, a, b, sp, subs) in enumerate(SEG):
    seg_end = starts[i] + (b - a) / sp
    for k, (rows, st) in enumerate(subs):
        s0 = starts[i] + st; s1 = starts[i] + subs[k + 1][1] if k + 1 < len(subs) else seg_end
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lh = 118; y = 1560 - lh * (len(rows) - 1) / 2 + 32
        cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(cl, rows, 94, y, lh=lh, maxw=W - 90, shadow=True)
        yc = y + lh * (len(rows) - 1) / 2 - 94 * 0.35
        im.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * yc, 0, 1, 0), Image.BICUBIC))
        p = f'{T}/cap{i}_{k}.png'; im.save(p); caps.append((p, s0, s1))

inputs = ['-i', f'{T}/body.mp4', '-i', f'{T}/top.png'] + sum((['-i', p] for p, _, _ in caps), [])
fc = f'color=c=0x08080a:s={W}x{H}:r=30:d={TOTAL:.3f}[bg];[bg][0:v]overlay=0:{BAND}:shortest=1[s0];[s0][1:v]overlay=0:0[s1]'
last = 's1'
for j, (_, s0, s1) in enumerate(caps):
    fc += f";[{last}][{j + 2}:v]overlay=0:0:enable='between(t,{max(0, s0 - 0.02):.3f},{s1 - 0.02:.3f})'[c{j}]"; last = f'c{j}'
fc += f";[{last}]scale=w='2*trunc(540*max(1,1+0.18*exp(-t*8)*cos(t*20)))':h=-2:eval=frame,crop={W}:{H},setsar=1,format=yuv420p[vout]"
fc += ';[0:a]loudnorm=I=-15:TP=-1.5[aout]'
out = os.path.join(HERE, 'out', 'reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[vout]', '-map', '[aout]', '-t', f'{TOTAL:.3f}',
                '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', out], check=True)

# 커버: 카페에서 여자가 쳐다보는 장면 + 큰 제목
fr = f'{T}/cover_src.png'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '5.0', '-i', f'{S}/v_cafe.mp4', '-frames:v', '1', '-vf', 'scale=1180:2098,crop=1080:1480:50:300', fr], check=True)
cv = Image.new('RGBA', (W, H), (8, 8, 10, 255)); cv.alpha_composite(Image.open(fr).convert('RGBA'), (0, BAND))
cl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); jua_lines(cl, COVER, 150, 700, lh=185, maxw=W - 110)
cv.alpha_composite(cl.transform((W, H), Image.AFFINE, (1, 0.2, -0.2 * (700 + 92 - 150 * 0.35), 0, 1, 0), Image.BICUBIC)); tag(cv)
cv.convert('RGB').save(os.path.join(HERE, 'out', 'cover.jpg'), quality=92)
print('ok', round(TOTAL, 2), [round(x, 2) for x in starts])
