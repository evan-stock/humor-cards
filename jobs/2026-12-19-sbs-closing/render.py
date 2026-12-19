# 이슈스낵 원본 편집형 릴스: SBS 8뉴스 2026-12-18 클로징(고려대 학생총회 언급). 원본 소리 그대로, 컷 없이 14.2초.
# 원본: 인스타 amhaengeosa.kr 릴스 DhF5flexlAF(SBS 8뉴스 클로징 재게시) 720x1280, 방송 화면은 y468~907.
# 원본에 박힌 제목('방송사 GOAT SBS')·자막은 잘라내고 우리 제목·자막으로 다시 씀.
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
SRC='/tmp/sbs/src/src.mp4'; OUT=sys.argv[1]; W,H=1080,1920; T='/tmp/sbs/r'; os.makedirs(T,exist_ok=True)
F='/home/user/cardnews/assets/fonts/Pretendard-%s.otf'
fT=ImageFont.truetype(F%'ExtraBold',80); fC=ImageFont.truetype(F%'ExtraBold',58)
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png')
TITLE=['고대생 새벽 총회 다음 날','SBS 클로징 멘트 레전드']
VH=660; VY=600; total=14.2
CAP=[(0.0,['“오늘 대학생들이 던진 질문은','좌우의 문제가 아니라”']),
     (3.4,['“우리가 올바른 방향으로','가고 있느냐는 것이었습니다”']),
     (7.2,['“시험 기간 추위를 견디며','새벽까지 광장을 지킨”']),
     (10.85,['“학생들의 목소리가','많은 생각을 남깁니다”'])]
def run(*a): subprocess.run(['ffmpeg','-loglevel','error','-y',*a],check=True)
def overlay(lines,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(TITLE):
        assert d.textlength(l,font=fT)<=1020,l
        d.text((W/2,330+i*104),l,font=fT,fill='white',anchor='mt')
    for i,l in enumerate(lines):
        assert d.textlength(l,font=fC)<=1020,l
        d.text((W/2,VY+VH+56+i*76),l,font=fC,fill='white',anchor='mt')
    im.alpha_composite(LOGO); im.save(path)
ins=['-i',SRC]
fc=[f"color=black:s={W}x{H}:r=30:d={total:.3f}[bg];[0:v]crop=720:440:0:468,scale=1080:{VH}:flags=lanczos,setsar=1,fps=30[v];[bg][v]overlay=0:{VY}[c0]"]; cur='[c0]'
for i,(t0,lines) in enumerate(CAP):
    ov=f'{T}/o{i}.png'; overlay(lines,ov); ins+=['-loop','1','-t',f'{total:.3f}','-i',ov]
    t1=CAP[i+1][0] if i+1<len(CAP) else total+1
    fc.append(f"{cur}[{1+i}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1-0.001:.3f})'[c{i+1}]"); cur=f'[c{i+1}]'
fc.append("[0:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,afade=t=out:st=13.9:d=0.3[aout]")
run(*ins,'-filter_complex',';'.join(fc),'-map',cur,'-map','[aout]','-t',f'{total:.3f}',
    '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT)
