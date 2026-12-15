"""마지막 장 '누리꾼 반응' (2026-12-15 확정, 엽: 박스 크기 통일 + 최대 5개)
검정 바탕 1080x1350. 모든 박스는 같은 크기(가로 920 x 세로 150, 두 줄까지 들어감), 남는 칸은 비워 둔다.
흰 박스 + 빨간 테두리(#C8102E, 5px), 검정 Pretendard Bold 44px, 글자는 박스 가운데. 댓글 4~5개(최대 5).
사용: python3 reaction_slide.py 출력.jpg "댓글1 첫줄/둘째줄" "댓글2" ...   ('/'는 줄바꿈, 한 줄이 길면 자동 줄바꿈)"""
import sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350; FONT='/home/claude/humor-cards/fonts/Pretendard-Bold.otf'
RED=(200,16,46); BW,BH,GAP,BORDER,SIZE,LINE=920,150,34,5,44,58
def wrap(d,f,text,maxw):
    out=[]
    for part in text.split('/'):
        cur=''
        for word in part.split(' '):
            t=(cur+' '+word).strip()
            if d.textlength(t,font=f)<=maxw or not cur: cur=t
            else: out.append(cur); cur=word
        out.append(cur)
    return out[:2]
def build(out, comments):
    comments=comments[:5]
    im=Image.new('RGB',(W,H),'black'); d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,SIZE)
    total=BH*len(comments)+GAP*(len(comments)-1); y=(H-total)//2; x=(W-BW)//2
    for c in comments:
        d.rectangle((x,y,x+BW,y+BH),fill='white',outline=RED,width=BORDER)
        lines=wrap(d,f,c,BW-80); y0=y+BH/2-LINE*(len(lines)-1)/2
        for i,l in enumerate(lines): d.text((W/2,y0+LINE*i),l,font=f,fill='black',anchor='mm')
        y+=BH+GAP
    im.save(out,quality=92)
if __name__=='__main__': build(sys.argv[1], sys.argv[2:])
