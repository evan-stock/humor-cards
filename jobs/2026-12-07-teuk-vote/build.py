import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1], sys.argv[2]
F = "/home/claude/humor-cards/fonts/Pretendard-Black.otf"
W, H, TOP = 1080, 1920, 450   # 제목은 프로필 격자(가운데 3:4, y 240~1680) 안에 들어오게
def find(n):
    for e in ("png", "jpg"):
        p = f"{SRC}/{n}.{e}"
        if os.path.exists(p): return Image.open(p).convert("RGB")
    raise SystemExit(n)
def cover(im, w, h, fy=0.5):
    r = max(w/im.width, h/im.height); im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
    x = (im.width-w)//2; y = round((im.height-h)*fy); return im.crop((x, y, x+w, y+h))
def base(lines):
    c = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(c)
    size = 82 if len(lines) == 1 else 80
    f = ImageFont.truetype(F, size)
    for t in lines:
        while d.textlength(t, font=f) > W-50: size -= 2; f = ImageFont.truetype(F, size)
    lh = size*1.22; y0 = 250 + (TOP-250-lh*len(lines))/2
    for i, t in enumerate(lines): d.text((W/2, y0+i*lh+lh/2), t, font=f, fill="black", anchor="mm")
    return c, d
def label(d, t, cx, y, size=56):
    f = ImageFont.truetype(F, size); d.text((cx, y), t, font=f, fill="white", anchor="md", stroke_width=8, stroke_fill="black")
def save(name, c):
    os.makedirs(f"{OUT}/{name}/out", exist_ok=True); o = f"{OUT}/{name}/out"
    c.save(f"{o}/cover.jpg", quality=93)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", f"{o}/cover.jpg",
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "3", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", f"{o}/reel.mp4"], check=True)
PH = H-TOP
# A
c, d = base(["연봉 3천 직장인", "월요일 출근 얼굴 특"]); c.paste(cover(find("kkt_salary2"), W, PH, 0.6), (0, TOP)); save("A_salary", c)
# B
c, d = base(["요즘 정병 온", "20대 자취방 특"]); c.paste(cover(find("kkt_room"), W, PH), (0, TOP)); save("B_room", c)
# C
c, d = base(["남들 주말 vs 내 주말"]); g = 8; ph = (PH-g)//2
c.paste(cover(find("kkt_insta"), W, ph), (0, TOP)); c.paste(cover(find("kkt_reality"), W, ph, 0.3), (0, TOP+ph+g))
label(d, "인스타 속 친구들", W/2, TOP+ph-24); label(d, "현실 나", W/2, H-40); save("C_insta", c)
# D
c, d = base(["외모 vs 돈", "결혼은 몇 번까지 가능?"]); g = 8; cw = (W-g)//2; ch = (PH-g)//2
nf = ImageFont.truetype(F, 54); lf = ImageFont.truetype(F, 38)
labs = [("존잘", "편의점 알바 월 180"), ("평범", "대기업 월 500"), ("못생김", "의사 월 1500"), ("탈모 52세", "건물 3채")]
for i, (n, (a, b)) in enumerate(zip(["kkt_m1", "kkt_m2b", "kkt_m3b", "kkt_m4"], labs)):
    x = (i % 2)*(cw+g); y = TOP + (i//2)*(ch+g); c.paste(cover(find(n), cw, ch), (x, y))
    d.ellipse((x+16, y+16, x+90, y+90), fill="black"); d.text((x+53, y+54), str(i+1), font=nf, fill="white", anchor="mm")
    for j, t in enumerate((a, b)):
        tw = d.textlength(t, font=lf); bx = x+cw/2; by = y+ch-150+j*66
        d.rounded_rectangle((bx-tw/2-18, by, bx+tw/2+18, by+56), 14, fill="white", outline="black", width=3)
        d.text((bx, by+28), t, font=lf, fill="black", anchor="mm")
save("D_vote", c)
