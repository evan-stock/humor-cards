# 아시아나 릴스 9:16 커버 (cover_unify/cover916_unified.py 틀)
import sys, subprocess, io
sys.path.insert(0,'/mnt/project-files/kk-issue/1216/cover_unify')
from cover916_unified import make, W, PH
from PIL import Image, ImageDraw, ImageFilter
b=subprocess.run(['ffmpeg','-loglevel','error','-ss','61','-i','/home/claude/cardnews/media/20261216-asiana2/video/y1.mp4',
   '-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
src=Image.open(io.BytesIO(b)).convert('RGB').crop((300,90,1580,856))   # KBS 로고·자막 제외
ph=src.resize((W,round(766*W/1280)),Image.LANCZOS)
bg=src.resize((W,PH)).filter(ImageFilter.GaussianBlur(30)); bg=Image.eval(bg,lambda v:v*0.45)
m=Image.new('L',ph.size,255); md=ImageDraw.Draw(m)
for i in range(90): md.line((0,ph.height-1-i,W,ph.height-1-i),fill=round(255*i/90)); md.line((0,i,W,i),fill=round(255*i/90))
bg.paste(ph,(0,300),m)
make(bg,['38년 만에 오늘','사라지는 아시아나의','마지막 기내방송이..울컥'],sys.argv[1])
