"""안쪽 장 자막 틀 (2026-12-15 엽 지정, 참고: traiangle_club 언론사 1면 게시물)
- 검정 바탕 1080x1350, 원본 사진/캡처를 가로 꽉 채워 위쪽 공간 가운데에 놓는다
- 자막: 사진 아래 가운데 정렬, 흰색 Pretendard ExtraBold 48px, 자간 -1, 줄 간격 70px, 1~2줄
- 자막 마지막 줄 아래 여백 약 95px, 사진과 자막 사이 약 70px. 로고·워터마크 없음
사용: python3 caption_slide.py 원본.jpg 출력.jpg "1줄|2줄" [crop x0,y0,x1,y1]"""
import sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; FS=48; PITCH=70; TR=-1; BOTTOM=95; GAP=70
FONT='/home/claude/humor-cards/fonts/Pretendard-ExtraBold.otf'
def tw(d,t,f): return sum(d.textlength(c,font=f)+TR for c in t)-TR
def build(photo,out,lines,crop=None):
    src=Image.open(photo).convert('RGB')
    if crop: src=src.crop(crop)
    im=Image.new('RGB',(W,H),'black'); d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,FS)
    n=len(lines); text_top=H-BOTTOM-(n-1)*PITCH-FS  # 첫 줄 위끝
    room=text_top-GAP
    s=min(W/src.width, room/src.height); p=src.resize((round(src.width*s),round(src.height*s)),Image.LANCZOS)
    im.paste(p,((W-p.width)//2,(room-p.height)//2))
    for i,l in enumerate(lines):
        x=(W-tw(d,l,f))/2; y=text_top+i*PITCH
        for c in l: d.text((x,y),c,font=f,fill='white',anchor='lt'); x+=d.textlength(c,font=f)+TR
    im.save(out,quality=93)
if __name__=='__main__':
    crop=tuple(int(v) for v in sys.argv[4].split(',')) if len(sys.argv)>4 else None
    build(sys.argv[1],sys.argv[2],sys.argv[3].split('|'),crop)
