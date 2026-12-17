# 이슈스낵 원본 편집형 릴스: 돌싱N모솔 2기 어깨, 방송 스태프에게 반함 (원본 소리)
# 원본: 유튜브 MBC every1 sJgoVieKeIw (EP.7 클립) 1:49~3:25. 방송 자막은 원본 그대로 두고, 우리 한마디는 영상 아래.
# 전환: smoothleft 0.3초 밀기 유지, 확대(줌) 효과는 뺌(12/17 엽 지시), 딱 소리는 일부 전환에만. ronaldo/render.py 틀.
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
SRC='/tmp/yp/src/y1.mp4'
SNAP='/mnt/project-files/kk-issue/sfx/snap_D_medium.mp3'
OUT=sys.argv[1]; W,H=1080,1920; T='/tmp/yp/seg'; os.makedirs(T,exist_ok=True)
F='/home/user/cardnews/assets/fonts/Pretendard-%s.otf'
fT=ImageFont.truetype(F%'ExtraBold',80); fC=ImageFont.truetype(F%'ExtraBold',58)
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png')
TITLE=['연프 촬영 중에','스태프한테 반한 출연자']
VH=608; VY=620; XF=0.3
scenes=[ # (시작, 끝, 한마디, 이 장면으로 넘어올 때 딱)
 (109.0,112.9,['숙소에서 갑자기 털어놓은 속마음'],False),
 (144.8,148.9,['일단 목소리는 작게…'],True),
 (152.0,160.0,['담당 작가한테 대신','물어봐 달라고 할 계획 ㅋㅋ'],False),
 (161.0,169.7,['스태프랑은 안 될 텐데…','“그러라는 법은 없어요”'],True),
 (170.0,176.0,['벌써 결혼까지 생각함'],False),
 (176.0,180.7,['MC들도 못 참음 ㅋㅋㅋ'],True),
 (181.0,192.0,['작게 말했지만','마이크는 차고 있었음 ㄷㄷ'],False),
 (192.0,196.6,['그리고 전국에 방송됨 ㅋㅋㅋ'],True),
 (200.6,205.0,['그리고 전국에 방송됨 ㅋㅋㅋ'],False),
]
def run(*a): subprocess.run(['ffmpeg','-loglevel','error','-y',*a],check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def overlay(lines,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(TITLE):
        assert d.textlength(l,font=fT)<=1020,l
        d.text((W/2,330+i*104),l,font=fT,fill='white',anchor='mt')
    for i,l in enumerate(lines):
        assert d.textlength(l,font=fC)<=1020,l
        d.text((W/2,VY+VH+56+i*76),l,font=fC,fill='white',anchor='mt')
    im.alpha_composite(LOGO); im.save(path)
sfiles=[]
for si,(s,e,_,_) in enumerate(scenes):
    d=e-s; p=f'{T}/s{si}.mp4'
    run('-ss',str(s),'-t',str(d),'-i',SRC,'-vf',f'scale=1080:{VH},setsar=1,fps=30,format=yuv420p',
        '-af',f'aresample=48000,afade=t=in:d=0.05,afade=t=out:st={d-0.08:.2f}:d=0.08',
        '-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','16','-c:a','aac','-b:a','192k','-ac','2',p)
    sfiles.append(p)
ds=[dur(f) for f in sfiles]; ins=[]; [ins.extend(['-i',f]) for f in sfiles]
fc=[]; v='[0:v]'; a='[0:a]'; off=0; starts=[0]
for i in range(1,len(sfiles)):
    off+=ds[i-1]-XF; starts.append(off)
    fc.append(f"{v}[{i}:v]xfade=transition=smoothleft:duration={XF}:offset={off:.3f}[v{i}]")
    fc.append(f"{a}[{i}:a]acrossfade=d={XF}:c1=tri:c2=tri[a{i}]"); v=f'[v{i}]'; a=f'[a{i}]'
n=len(sfiles)
total=off+ds[-1]
for i,(_,_,lines,_) in enumerate(scenes):
    ov=f'{T}/o{i}.png'; overlay(lines,ov); ins+=['-loop','1','-t',f'{total:.3f}','-i',ov]
fc.append(f"color=black:s={W}x{H}:r=30:d={total:.3f}[bg];[bg]{v}overlay=0:{VY}[c0]")
cur='[c0]'
for i in range(len(scenes)):
    t0=0 if i==0 else starts[i]+XF/2; t1=total if i==len(scenes)-1 else starts[i+1]+XF/2
    fc.append(f"{cur}[{n+i}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})'[c{i+1}]"); cur=f'[c{i+1}]'
snaps=[starts[i] for i,(_,_,_,sn) in enumerate(scenes) if sn and i>0]
ai=n+len(scenes); mix=[a]
for j,t in enumerate(snaps):
    ins+=['-i',SNAP]; ms=max(0,int((t-0.05)*1000))
    fc.append(f"[{ai+j}:a]aresample=48000,volume=0.9,adelay={ms}|{ms}[s{j}]"); mix.append(f'[s{j}]')
fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0[aout]")
run(*ins,'-filter_complex',';'.join(fc),'-map',cur,'-map','[aout]','-t',f'{total:.3f}',
    '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT)
print('total',round(total,2),'starts',[round(s,2) for s in starts],'snaps',[round(s,2) for s in snaps])
