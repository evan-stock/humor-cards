# 9:16 커버: cover_unify/cover916_unified.py 와 같은 틀
import sys, subprocess, io
sys.path.insert(0,'/mnt/project-files/kk-issue/1216/cover_unify')
from cover916_unified import make, W, PH
from PIL import Image, ImageFilter
b=subprocess.run(['ffmpeg','-loglevel','error','-ss','10.9','-i',sys.argv[1],'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
src=Image.open(io.BytesIO(b)).convert('RGB')   # 854x480
crop=src.crop((0,0,560,480))                       # 폰·하얀 줄 부분
ph=crop.resize((W,round(480*W/560)),Image.LANCZOS)  # 1080x926
bg=crop.resize((W,PH)).filter(ImageFilter.GaussianBlur(30)); bg=Image.eval(bg,lambda v:v*0.45)
bg.paste(ph,(0,150)); make(bg,['애플 매장 직원도','피해 갈 수 없었던','아이폰 듀오 화면 결함'],sys.argv[2])
