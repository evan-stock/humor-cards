import sys, os, glob
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
F = "/home/claude/humor-cards/fonts/Pretendard-Black.otf"; W, H, TOP = 1080, 1350, 220
def quads(n):
    from PIL import ImageChops
    im = Image.open(glob.glob(f"{SRC}/{n}.*")[0]).convert("RGB"); w, h = im.size; out = []
    for y in (0, h//2):
        for x in (0, w//2):
            q = im.crop((x, y, x+w//2, y+h//2))
            bb = ImageChops.difference(q, Image.new("RGB", q.size, "white")).convert("L").point(lambda v: 255 if v > 30 else 0).getbbox()
            q = q.crop(bb); m = int(q.width*0.01); out.append(q.crop((m, m, q.width-m, q.height-m)))
    return out
def cover(im, w, h, fy=0.5):
    r = max(w/im.width, h/im.height); im = im.resize((round(im.width*r), round(im.height*r)), Image.LANCZOS)
    x = (im.width-w)//2; y = round((im.height-h)*fy); return im.crop((x, y, x+w, y+h))
def make(name, n, order, lines, labs, fy=0.5):
    q = quads(n); c = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(c)
    size = 80; f = ImageFont.truetype(F, size)
    for t in lines:
        while d.textlength(t, font=f) > W-50: size -= 2; f = ImageFont.truetype(F, size)
    lh = size*1.22; y0 = (TOP-lh*len(lines))/2
    for i, t in enumerate(lines): d.text((W/2, y0+i*lh+lh/2), t, font=f, fill="black", anchor="mm")
    g = 8; cw = (W-g)//2; ch = (H-TOP-g)//2; nf = ImageFont.truetype(F, 54); lf = ImageFont.truetype(F, 40)
    for i, (k, lab) in enumerate(zip(order, labs)):
        x = (i % 2)*(cw+g); y = TOP+(i//2)*(ch+g); c.paste(cover(q[k], cw, ch, fy), (x, y))
        d.ellipse((x+16, y+16, x+90, y+90), fill="black"); d.text((x+53, y+54), str(i+1), font=nf, fill="white", anchor="mm")
        tw = d.textlength(lab, font=lf); bx = x+cw/2; by = y+ch-90
        d.rounded_rectangle((bx-tw/2-18, by, bx+tw/2+18, by+60), 14, fill="white", outline="black", width=3)
        d.text((bx, by+30), lab, font=lf, fill="black", anchor="mm")
    c.save(f"{OUT}/{name}.jpg", quality=93)
make("H_lunch", "lunch", [0,1,2,3], ["연봉별 직장인 점심 특"], ["연봉 2400", "연봉 3500", "연봉 5000", "연봉 1억"], 0.3)
make("I_fashion", "fashion", [0,1,2,3], ["얼굴은 이상형", "패션은 몇 번까지 가능?"], ["등산복 풀세트", "크록스 흰양말", "금목걸이", "무스탕"], 0.45)
make("J_selfie", "selfie", [0,1,2,3], ["셀카 보정", "몇 단계까지 사기 아님?"], ["원본", "필터", "보정앱", "다른 사람"], 0.3)
