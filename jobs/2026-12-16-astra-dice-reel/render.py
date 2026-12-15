import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
SRC='/home/claude/cardnews/media/20261216-kk-dice/video/v2.mp4'
OUT=sys.argv[1]; W,H=1080,1920
F='/home/claude/cardnews/assets/fonts/Pretendard-%s.otf'
fT=ImageFont.truetype(F%'ExtraBold',80); fC=ImageFont.truetype(F%'ExtraBold',58); fS=ImageFont.truetype('/home/claude/humor-cards/fonts/Pretendard-Bold.otf',26)
fCJK=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',26)
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png')
TITLE=['미래를 볼 수 있다는','GPT 아스트라 6.3 근황']
VY,VH=640,608
FX="drawbox=x=860:y=80:w=230:h=72:color=0xF0F6FA:t=fill:enable='between(t,0.1,0.58)',drawtext=fontfile=/home/claude/humor-cards/fonts/Pretendard-Bold.otf:text='예측 3':fontsize=44:fontcolor=0x9A9A9A:x=975-tw/2:y=95:enable='between(t,0.1,0.58)',"
segs=[ # (start, dur, caption lines, freeze)
 (2.0,6.0,['컵 속 주사위 흔드는 영상을','GPT한테 보여주고 숫자를 물어봄'],False),
 (16.5,3.0,['컵 테두리 움직임을','한 장면씩 추적하고'],False),
 (20.0,3.5,['똑같은 상황을','1,800번 시뮬레이션 ㄷㄷ'],False),
 (26.0,3.0,['주사위 부딪히는 소리','5번까지 맞춰봄'],False),
 (38.0,6.0,['컵 안에서 굴러간 길을','거꾸로 그려냄'],False),
 (46.0,2.2,['GPT 답은 3'],False),
 (54.0,4.0,['열어보니 진짜 3 ㄷㄷ'],False),
]
def overlay(lines, path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(TITLE): d.text((W/2,330+i*104),l,font=fT,fill='white',anchor='mt')
    # source, right-aligned under video
    parts=[('영상: 실리콘밸리 소년 · X @WonderInFact',fS)]
    tw=sum(d.textlength(t,font=f) for t,f in parts); x=W-24-tw; y=VY+VH+12
    for t,f in []: d.text((x,y),t,font=f,fill=(150,150,150),anchor='lt'); x+=d.textlength(t,font=f)
    for i,l in enumerate(lines): d.text((W/2,VY+VH+62+i*76),l,font=fC,fill='white',anchor='mt')
    im.alpha_composite(LOGO); im.save(path)
os.makedirs('/tmp/dicework/seg',exist_ok=True); parts=[]
for n,(s,dur,lines,frz) in enumerate(segs):
    ov=f'/tmp/dicework/seg/o{n}.png'; overlay(lines,ov); p=f'/tmp/dicework/seg/s{n}.mp4'
    vf=f"[0:v]"+(FX if s==54.0 else "")+f"scale=1080:608,setsar=1,pad=1080:1920:0:{VY}:black"+(f",trim=end_frame=1,loop=loop=-1:size=1:start=0,trim=duration={dur},setpts=PTS-STARTPTS" if frz else "")+"[b];[b][1:v]overlay=0:0,fps=30,format=yuv420p[v]"
    cmd=['ffmpeg','-loglevel','error','-y','-ss',str(s),'-t',str(dur if not frz else 0.2),'-i',SRC,'-loop','1','-t',str(dur),'-i',ov]
    if frz: cmd+=['-f','lavfi','-t',str(dur),'-i','anullsrc=r=48000:cl=stereo','-filter_complex',vf,'-map','[v]','-map','2:a']
    else: cmd+=['-filter_complex',vf+";[0:a]aresample=48000,afade=t=in:d=0.05,afade=t=out:st=%.2f:d=0.08[a]"%(dur-0.08),'-map','[v]','-map','[a]']
    cmd+=['-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','160k','-ar','48000','-ac','2',p]
    subprocess.run(cmd,check=True); parts.append(p)
open('/tmp/dicework/seg/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','/tmp/dicework/seg/list.txt','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True)
