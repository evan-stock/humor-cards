# 호날두 릴스 9:16 커버 (cover_unify/cover916_unified.py 틀) + 왼쪽 위 안전요원(팬) 얼굴 동그라미
import sys, subprocess, io
sys.path.insert(0,'/mnt/project-files/kk-issue/1216/cover_unify')
import cover916_unified as cu
cu.F='/home/user/cardnews/assets/fonts/Pretendard-ExtraBold.otf'
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
def frame(src,t):
    b=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',src,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
G='/mnt/project-files/kk-issue/1217/ronaldo/gemini/'
# 호날두: 영상 4.95초 프레임을 크롬 Gemini(Nano Banana 3)로 화질 개선한 것(895x1120). 오른쪽 아래 Gemini 별 표시는 바로 위 천 무늬로 덮음
g=Image.open(G+'ronaldo_gemini.png').convert('RGB')
patch=g.crop((740,905,815,965)); m0=Image.new('L',patch.size,0); ImageDraw.Draw(m0).rounded_rectangle((6,6,69,54),12,fill=255); m0=m0.filter(ImageFilter.GaussianBlur(4))
g.paste(patch,(740,967),m0)
ph=g.resize((cu.W,cu.PH),Image.LANCZOS)
# 안전요원 얼굴: 1080x1900 원본(프랑스어 자막 위쪽) 9초, 얼굴 중심 (578,740)
# 안전요원: 영상 9초 얼굴(가운데 맞춘 600x600)을 크롬 Gemini로 화질 개선(1024x1024). 별 표시는 원 밖 모서리라 잘림
D=440; face=Image.open(G+'guard_gemini.png').convert('RGB').resize((D,D),Image.LANCZOS)
m=Image.new('L',(D*4,D*4),0); ImageDraw.Draw(m).ellipse((0,0,D*4-1,D*4-1),fill=255); m=m.resize((D,D),Image.LANCZOS)
X,Y=50,430; B=10
ring=Image.new('L',((D+2*B)*4,)*2,0); ImageDraw.Draw(ring).ellipse((0,0,(D+2*B)*4-1,(D+2*B)*4-1),fill=255); ring=ring.resize((D+2*B,)*2,Image.LANCZOS)
ph.paste(Image.new('RGB',ring.size,'white'),(X-B,Y-B),ring); ph.paste(face,(X,Y),m)
cu.make(ph,['악수한 안전요원한테','“작고 뚱뚱하다”고 한','호날두 인성 레전드'],sys.argv[1])
