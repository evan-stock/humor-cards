import sys, os, glob
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
F = "/home/claude/humor-cards/fonts/Pretendard-Black.otf"; W, H, TOP = 1080, 1350, 220
def quads(n):
    im = Image.open(glob.glob(f"{SRC}/{n}.*")[0]).convert("RGB"); w, h = im.size; m = int(w*0.012)
    return [im.crop((x+m, y+m, x+w//2-m, y+h//2-m)) for y in (0, h//2) for x in (0, w//2)]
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
make("E_height", "kkj_height", [1, 0, 2, 3], ["남자 키", "몇 번부터 남자로 보임?"], ["170", "174", "178", "183"], 0.5)
make("F_hair", "kkj_hair", [0, 1, 2, 3], ["탈모 정병 단계", "너는 몇 번임?"], ["아직 괜찮음", "샴푸 바꿈", "탈모약 검색", "모자 필수"], 0.2)
make("G_skin", "kkj_skin", [0, 1, 2, 3], ["피부 정병 단계", "몇 번부터 약속 취소함?"], ["쌩얼 출근 가능", "컨실러 필수", "마스크 필수", "약속 취소"], 0.3)
