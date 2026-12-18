# 고려대 '그 커뮤' 릴스 9:16 커버 (kk-issue/1216/cover_unify/cover916_unified.py 틀). 사진: KUTV 중계 화면(안건 1 가결) 
import sys
sys.path.insert(0,'/mnt/project-files/kk-issue/1216/cover_unify')
import cover916_unified as cu
cu.F='/home/user/humor-cards/fonts/Pretendard-ExtraBold.otf'
from PIL import Image, ImageFilter, ImageDraw
src=Image.open('src/shots/kutv.jpg').convert('RGB')   # 1024x515
bg=src.crop((300,0,724,515)).resize((cu.W,cu.PH)).filter(ImageFilter.GaussianBlur(30)); bg=Image.eval(bg,lambda v:v*0.45)
s=1.85; ph=src.resize((round(src.width*s),round(src.height*s)),Image.LANCZOS)   # 1894x953
x0=round(ph.width*0.42-cu.W/2); ph=ph.crop((x0,0,x0+cu.W,ph.height))
m=Image.new('L',ph.size,255); md=ImageDraw.Draw(m)
for i in range(90): md.line((0,ph.height-1-i,cu.W,ph.height-1-i),fill=round(255*i/90)); md.line((0,i,cu.W,i),fill=round(255*i/90))
bg.paste(ph,(0,150),m)
cu.make(bg,['새벽 3시 고려대 총회','찬성 98.4% 나오자','또 화난 그 커뮤 반응'],sys.argv[1] if len(sys.argv)>1 else 'out/cover_9x16.jpg')
