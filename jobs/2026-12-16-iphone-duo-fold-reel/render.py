# 이슈스낵 원본 영상 편집형 릴스: 폴더블 아이폰 접었다 폈더니 화면에 줄
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
SRC=sys.argv[1]; OUT=sys.argv[2]; W,H=1080,1920; T='/home/claude/work/seg'; os.makedirs(T,exist_ok=True)
F='/home/claude/humor-cards/fonts/Pretendard-ExtraBold.otf'
fT=ImageFont.truetype(F,80); fC=ImageFont.truetype(F,58)
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png')
SNAP='/mnt/project-files/kk-issue/sfx/snap_D_medium.mp3'
TITLE=['애플 직원도 피해 갈 수 없었던','아이폰 듀오 화면 결함']
VY,VH=640,608
segs=[ # (시작, 길이, 한마디, 멈춤, 딱소리)
 (10.5,1.6,['직원이 펴자마자 하얀 줄 ㄷㄷ'],False,False),
 (3.6,3.0,['폰이 끝까지 안 펴져서','애플 매장에 가져갔더니'],False,True),
 (7.0,3.4,['직원이 직접 펴 보는데'],False,False),
 (10.4,2.6,['펴지는 순간 하얀 줄이 쫙'],False,True),
 (10.9,1.3,['접히는 선 따라 그대로'],True,False),
 (18.0,2.2,['다시 접었다 펴도 그대로'],False,False),
 (19.6,1.8,['이래도 사?','징하다 징해 ㅋㅋ'],True,True),
]
def overlay(lines,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(TITLE): d.text((W/2,330+i*104),l,font=fT,fill='white',anchor='mt')
    for i,l in enumerate(lines): d.text((W/2,VY+VH+62+i*76),l,font=fC,fill='white',anchor='mt')
    im.alpha_composite(LOGO); im.save(path)
parts=[]
for n,(s,dur,lines,frz,snap) in enumerate(segs):
    ov=f'{T}/o{n}.png'; overlay(lines,ov); p=f'{T}/s{n}.mp4'
    vf=f"[0:v]scale=1080:608,setsar=1,pad=1080:1920:0:{VY}:black"+(f",trim=end_frame=1,loop=loop=-1:size=1:start=0,trim=duration={dur},setpts=PTS-STARTPTS" if frz else "")+"[b];[b][1:v]overlay=0:0,fps=30,format=yuv420p[v]"
    if frz: a="anullsrc=r=48000:cl=stereo"; cmd=['ffmpeg','-loglevel','error','-y','-ss',str(s),'-t','0.2','-i',SRC,'-loop','1','-t',str(dur),'-i',ov,'-f','lavfi','-t',str(dur),'-i',a]; base='[2:a]'
    else: cmd=['ffmpeg','-loglevel','error','-y','-ss',str(s),'-t',str(dur),'-i',SRC,'-loop','1','-t',str(dur),'-i',ov]; base='[0:a]'
    k=len([x for x in cmd if x=='-i'])
    af=f"{base}aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st={dur-0.08:.2f}:d=0.08[m]"
    if snap: cmd+=['-i',SNAP]; af+=f";[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.8[s];[m][s]amix=inputs=2:duration=first:normalize=0[a]"
    else: af+=";[m]anull[a]"
    cmd+=['-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','17','-c:a','aac','-b:a','160k','-ar','48000','-ac','2',p]
    subprocess.run(cmd,check=True); parts.append(p)
open(f'{T}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{T}/list.txt','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True)
