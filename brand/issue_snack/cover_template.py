"""흐르즈(@healing.zip) 표지 틀 재현 (2026-12-15 원본 1440x1800 픽셀 측정값을 1080x1350으로 환산)
- 사진: 위 70%(0~945px)에 cover 크롭
- 그라데이션: 높이 34%(460px)부터 68%(918px)까지 검정 0→100% 직선, 그 아래는 완전 검정(#000)
- 제목: Pretendard ExtraBold 100px, 자간 0px (12/15 엽 '얇다' 피드백, 폰 캡처 획 두께 비교로 우짜그램·흐르즈에 맞춤), 흰색(그림자 없음), 왼쪽 50px, 3줄, 첫 줄 위 810px(60%), 줄 간격 131px
- 로고: 아래 가운데 한 줄 'issue snack.' 흰색 75%(final/logo_cover.png) 높이 26px, 중심 y=1262 (12/15 엽 결정). 2장 이후 워터마크 없음"""
import sys
from PIL import Image, ImageDraw, ImageFont
import numpy as np
W,H=1080,1350
LOGO='/mnt/project-files/kk-rebrand/final/logo_cover.png'
WEIGHT='ExtraBold'; TRACK=0
def build(photo, lines, out, logo=LOGO, logo_font=None, logo_h=26, weight=None, track=None):
    weight=weight or WEIGHT; track=TRACK if track is None else track
    src=Image.open(photo).convert('RGB'); ph=int(H*0.70)
    s=max(W/src.width, ph/src.height); src=src.resize((round(src.width*s),round(src.height*s)))
    x0=(src.width-W)//2; y0=(src.height-ph)//2
    canvas=Image.new('RGB',(W,H),'black'); canvas.paste(src.crop((x0,y0,x0+W,y0+ph)),(0,0))
    a=np.clip((np.arange(H)-0.34*H)/(0.34*H),0,1)
    arr=np.asarray(canvas).astype(np.uint16)*(1-a)[:,None,None]
    im=Image.fromarray(arr.astype(np.uint8)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/home/claude/humor-cards/fonts/Pretendard-%s.otf'%weight,100)
    top=810-(3-len(lines))*0  # 3줄 기준
    for i,l in enumerate(lines):
        x=50; y=top+i*131
        for ch in l:
            d.text((x,y),ch,font=f,fill='white',anchor='lt'); x+=d.textlength(ch,font=f)+track
    if logo:
        if logo_font:
            lf=ImageFont.truetype(logo_font,60); d.text((W/2,1262),logo,font=lf,fill=(232,232,232),anchor='mm')
        else:
            lg=Image.open(logo); lg=lg.resize((round(lg.width*logo_h/lg.height),logo_h),Image.LANCZOS)
            im.paste(lg,((W-lg.width)//2,1262-logo_h//2),lg)
    im.save(out,quality=92)
if __name__=='__main__':
    build(sys.argv[1], sys.argv[3].split('|'), sys.argv[2])
