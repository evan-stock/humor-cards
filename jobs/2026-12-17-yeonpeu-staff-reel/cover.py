# 연프 스태프 릴스 9:16 커버 (cover_unify/cover916_unified.py 틀). 사진: 원본 1:38.3 어깨 얼굴(입 가리고 고민하는 장면, 방송 자막 없음)
import sys, subprocess, io
sys.path.insert(0,'/mnt/project-files/kk-issue/1216/cover_unify')
import cover916_unified as cu
cu.F='/home/user/cardnews/assets/fonts/Pretendard-ExtraBold.otf'
from PIL import Image
b=subprocess.run(['ffmpeg','-loglevel','error','-ss','98.3','-i','/tmp/yp/src/y1.mp4','-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
src=Image.open(io.BytesIO(b)).convert('RGB')   # 1920x1080
ph=src.crop((560,0,1424,1080)).resize((cu.W,cu.PH),Image.LANCZOS)
cu.make(ph,['연프 촬영 중에 반한','37세 모솔 출연자의','이상형 정체가 화제'],sys.argv[1])
