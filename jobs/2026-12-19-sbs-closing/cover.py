# 릴스 9:16 커버: SBS 8뉴스 클로징 두 앵커 화면(원본 12.5초). cover916_unified 틀.
import sys, subprocess, io
sys.path.insert(0,'/mnt/project-files/kk-issue/1216/cover_unify')
import cover916_unified as cu
cu.F='/home/user/cardnews/assets/fonts/Pretendard-ExtraBold.otf'
from PIL import Image, ImageFilter, ImageDraw
b=subprocess.run(['ffmpeg','-loglevel','error','-ss','6.5','-i','/tmp/sbs/src/src.mp4','-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
src=Image.open(io.BytesIO(b)).convert('RGB').crop((0,468,720,908))
ph=src.crop((10,0,710,440)).resize((1080,679),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,40,2))
bg=src.resize((cu.W,cu.PH)).filter(ImageFilter.GaussianBlur(30)); bg=Image.eval(bg,lambda v:v*0.45)
m=Image.new('L',ph.size,255); md=ImageDraw.Draw(m)
for i in range(90): md.line((0,ph.height-1-i,cu.W,ph.height-1-i),fill=round(255*i/90)); (i<25 and md.line((0,i,cu.W,i),fill=round(255*i/25)))
bg.paste(ph,(0,1130-ph.height),m)
cu.make(bg,['새벽까지 광장 지킨','고대생 2천 명 두고','SBS 클로징 레전드'],sys.argv[1])
