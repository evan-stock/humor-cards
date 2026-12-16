# 이슈스낵 원본 영상 편집형 릴스: 아시아나 마지막 기내방송 (KBS 현장영상 원본 소리)
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
SRC='/home/claude/cardnews/media/20261216-asiana2/video/y1.mp4'
SNAP='/mnt/project-files/kk-issue/sfx/snap_D_medium.mp3'
OUT=sys.argv[1]; W,H=1080,1920; T='/tmp/oz/seg'; os.makedirs(T,exist_ok=True)
F='/home/claude/cardnews/assets/fonts/Pretendard-%s.otf'
fT=ImageFont.truetype(F%'ExtraBold',80); fC=ImageFont.truetype(F%'ExtraBold',58)
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png')
TITLE=['38년 만에 오늘 사라지는','아시아나 마지막 기내방송']
VY,VH=540,746
CABIN='crop=608:420:656:215'      # 세로 기내 영상만(KBS 자막·로고 제외)
ROLL='crop=1240:856:340:0'        # 공항 장면(KBS 자막·로고 제외)
segs=[ # (시작, 길이, 자르기, 우리 한마디, 앞에 딱 소리)
 (10.7,5.3,CABIN,['“마지막 비행이기에','더욱 특별하고 아쉬운 마음이 듭니다”'],False),
 (16.0,6.0,CABIN,['“오랜 시간 보내주신 사랑과','함께해 주신 소중한 순간들을”'],False),
 (22.0,4.0,CABIN,['“오래도록 기억하겠습니다” ㅠㅠ'],False),
 (26.0,3.8,CABIN,['“아시아나항공을 사랑해 주셔서','진심으로 감사드립니다”'],False),
 (58.0,4.0,ROLL,['1988년 첫 취항 이후 38년','오늘 밤 10시 30분 마지막 착륙'],True),
 (66.0,3.6,ROLL,['내일부터는 통합 대한항공','아시아나 이름은 역사 속으로'],False),
]
def overlay(lines,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(TITLE): d.text((W/2,300+i*104),l,font=fT,fill='white',anchor='mt')
    for i,l in enumerate(lines):
        assert d.textlength(l,font=fC)<=1020,l
        d.text((W/2,VY+VH+48+i*76),l,font=fC,fill='white',anchor='mt')
    im.alpha_composite(LOGO); im.save(path)
parts=[]
for i,(s,dur,crop,lines,snap) in enumerate(segs):
    last=i==len(segs)-1; ext=1.2 if last else 0; tot=dur+ext
    ov=f'{T}/o{i}.png'; overlay(lines,ov); p=f'{T}/s{i}.mp4'
    vf=f"[0:v]{crop},scale=1080:{VH},setsar=1,pad=1080:1920:0:{VY}:black"+(f",tpad=stop_mode=clone:stop_duration={ext}" if last else "")+"[b];[b][1:v]overlay=0:0,fps=30,format=yuv420p[v]"
    af=f"[0:a]aresample=48000,afade=t=in:d=0.08,afade=t=out:st={dur-0.25:.2f}:d=0.25"+(f",apad=pad_dur={ext}" if last else "")
    ins=['-ss',str(s),'-t',str(dur),'-i',SRC,'-loop','1','-t',str(tot),'-i',ov]
    if snap:
        ins+=['-i',SNAP]; af+="[m];[2:a]aresample=48000,volume=0.9[sn];[m][sn]amix=inputs=2:duration=first:normalize=0[a]"
    else: af+="[a]"
    subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t',str(tot),
        '-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','160k','-ar','48000','-ac','2',p],check=True)
    parts.append(p)
open(f'{T}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{T}/list.txt','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True)
