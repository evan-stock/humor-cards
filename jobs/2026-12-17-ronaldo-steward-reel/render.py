# 이슈스낵 원본 편집형 릴스: 호날두 안전요원 외모 조롱 (원본 소리)
# 원본: X @football_li5 2133223367574450176(입장 영상, HT Spor), X @ActuSPL 2133296227483611406(안전요원 영상, 프랑스어 자막 아래쪽은 잘라냄)
# 전환: 영상 칸만 빠르게 옆으로 밀리고(smoothleft 0.3초), 제목·자막·로고는 전환 한가운데에서 바로 바뀜. 딱 소리는 일부 전환에만.
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
A1='/tmp/rn/src/a1.mp4'; A2='/tmp/rn/src/a2.mp4'
SNAP='/mnt/project-files/kk-issue/sfx/snap_D_medium.mp3'
OUT=sys.argv[1]; W,H=1080,1920; T='/tmp/rn/seg'; os.makedirs(T,exist_ok=True)
F='/home/user/cardnews/assets/fonts/Pretendard-%s.otf'
fT=ImageFont.truetype(F%'ExtraBold',80); fC=ImageFont.truetype(F%'ExtraBold',58)
LOGO=Image.open('/mnt/project-files/kk-rebrand/final/reel_logo_overlay.png')
TITLE=['안전요원 앞에서 터진','호날두 인성 레전드']
VY,VH=540,746; XF=0.3
C1='crop=720:497:0:100'      # 입장 영상 호날두 얼굴(HT Spor 로고 제외)
C1b='crop=720:497:0:420'     # 같은 영상 아래쪽: 안전요원과 악수
C2='crop=1080:746:0:400'     # 안전요원 얼굴(프랑스어 자막 제외)
L1=['경기장 들어가며 안전요원과','악수하던 호날두']
scenes=[ # 장면: [(원본,시작,길이,자르기,볼륨)...], 한마디, 이 장면으로 넘어올 때 딱 소리
 ([(A1,2.9,0.75,C1,4.0),(A1,3.65,0.6,C1b,4.0),(A1,4.25,1.05,C1,4.0)],L1,False),
 ([(A1,5.3,4.0,C1,4.0)],['옆 사람들과 웃으며 한 말','“작고 뚱뚱하네”'],False),
 ([(A2,2.0,6.0,C2,0.8)],['“호날두한테 괴롭힘을 당했어요','저보고 작고 뚱뚱하다고…”'],True),
 ([(A2,8.0,3.6,C2,0.8)],['“저 호날두 팬이거든요','이럴 줄은 몰랐어요”'],False),
 ([(A2,11.6,5.2,C2,0.8)],['“가족을 도우려고','이 일을 하는 거예요” ㅠㅠ'],True),
]
def run(*a): subprocess.run(['ffmpeg','-loglevel','error','-y',*a],check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def overlay(lines,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,l in enumerate(TITLE):
        assert d.textlength(l,font=fT)<=1020,l
        d.text((W/2,300+i*104),l,font=fT,fill='white',anchor='mt')
    for i,l in enumerate(lines):
        assert d.textlength(l,font=fC)<=1020,l
        d.text((W/2,VY+VH+48+i*76),l,font=fC,fill='white',anchor='mt')
    im.alpha_composite(LOGO); im.save(path)
# 1) 장면별 영상 칸(1080xVH) + 소리. 조각마다 천천히 다가가는 줌.
sfiles=[]
for si,(pieces,_,_) in enumerate(scenes):
    ps=[]
    for pi,(src,s,d,crop,vol) in enumerate(pieces):
        p=f'{T}/p{si}_{pi}.mp4'; fd=0.02 if len(pieces)>1 else 0.06
        z=f"scale=w='trunc(1080*(1+0.05*t/{d})/2)*2':h='trunc({VH}*(1+0.05*t/{d})/2)*2':eval=frame,crop=1080:{VH}"
        run('-ss',str(s),'-t',str(d),'-i',src,'-vf',f'{crop},scale=1080:{VH},setsar=1,{z},fps=30,format=yuv420p',
            '-af',f'aresample=48000,volume={vol},afade=t=in:d={fd},afade=t=out:st={d-fd:.2f}:d={fd}',
            '-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','16','-c:a','aac','-b:a','192k','-ac','2',p)
        ps.append(p)
    if len(ps)==1: sfiles.append(ps[0]); continue
    open(f'{T}/l{si}.txt','w').write(''.join(f"file '{p}'\n" for p in ps))
    g=f'{T}/sc{si}.mp4'; run('-f','concat','-safe','0','-i',f'{T}/l{si}.txt','-c','copy',g); sfiles.append(g)
# 2) 영상 칸끼리 smoothleft 전환, 소리는 짧게 겹침
ds=[dur(f) for f in sfiles]; ins=[]; [ins.extend(['-i',f]) for f in sfiles]
fc=[]; v='[0:v]'; a='[0:a]'; off=0; starts=[0]
for i in range(1,len(sfiles)):
    off+=ds[i-1]-XF; starts.append(off)
    fc.append(f"{v}[{i}:v]xfade=transition=smoothleft:duration={XF}:offset={off:.3f}[v{i}]")
    fc.append(f"{a}[{i}:a]acrossfade=d={XF}:c1=tri:c2=tri[a{i}]"); v=f'[v{i}]'; a=f'[a{i}]'
total=off+ds[-1]
# 3) 검은 화면에 영상 칸을 놓고, 장면 자막 PNG를 전환 한가운데에서 바꿈
n=len(sfiles); k=n
for i,(_,lines,_) in enumerate(scenes):
    ov=f'{T}/o{i}.png'; overlay(lines,ov); ins+=['-loop','1','-t',f'{total:.3f}','-i',ov]
fc.append(f"color=black:s={W}x{H}:r=30:d={total:.3f}[bg];[bg]{v}overlay=0:{VY}[c0]")
cur='[c0]'
for i in range(len(scenes)):
    t0=0 if i==0 else starts[i]+XF/2; t1=total if i==len(scenes)-1 else starts[i+1]+XF/2
    fc.append(f"{cur}[{n+i}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})'[c{i+1}]"); cur=f'[c{i+1}]'
# 4) 딱 소리: 표시한 장면 전환 시점에 섞기
snaps=[starts[i] for i,(_,_,sn) in enumerate(scenes) if sn and i>0]
ai=n+len(scenes); mix=[a]
for j,t in enumerate(snaps):
    ins+=['-i',SNAP]; ms=max(0,int((t-0.05)*1000))
    fc.append(f"[{ai+j}:a]aresample=48000,volume=1.0,adelay={ms}|{ms}[s{j}]"); mix.append(f'[s{j}]')
fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:duration=first:normalize=0[aout]")
run(*ins,'-filter_complex',';'.join(fc),'-map',cur,'-map','[aout]','-t',f'{total:.3f}',
    '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT)
print('total',round(total,2),'snaps',[round(s,2) for s in snaps])
