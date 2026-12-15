"""이슈스낵 영상 두 장면 카드 (오늘의쓸모 4번 양식 stack을 이슈스낵 브랜드로, 2026-12-15 엽 요청, 벤치마크 @healing.mag)
- 1080x1350, 장면 두 개(각 1080x675)를 위아래 틈 없이. 말자막은 cardnews 4번과 같다(Pretendard ExtraBold 58, 흰 글씨 + 검은 외곽선 3px + 옅은 그림자, 장면 바닥 55px 위).
- 바뀐 점: 노랑 강조 없음(흰색만), 로고는 왼쪽 위 대신 두 장면 경계 바로 아래 가운데에 작은 'issue snack.'(흰색 75%, 높이 22px) — healing.mag 'H' 자리.
- 강조가 필요하면 장면 안 인물에 빨간 원(#E02020, 두께 8)을 spec의 "circle":[cx,cy,r](장면 좌표)로.
사용: cd cardnews 저장소 && python3 /mnt/project-files/kk-rebrand/final/stack_card.py spec.json
spec: [{"kind":"stack","out":"out/02.jpg","src":"영상: KBS(2008)","frames":[{"img":"a.jpg","sub":"16년 전 아들의 전 여친에게\\n전화한 엄마가 있음","circle":[880,180,180]},{"video":"v.mp4","t":3.2,"sub":"\"오빠 한 번만 만나봐\""}]}]"""
import json, sys
from pathlib import Path
REPO = Path('/home/claude/cardnews')
sys.path.insert(0, str(REPO / 'scripts'))
import video_cap_card as v
from PIL import Image, ImageDraw
v.YE = (255, 255, 255)
LOGO = Image.open('/mnt/project-files/kk-rebrand/final/logo_cover.png')
def snack_logo(im, *a, **k):
    h = 22; lg = LOGO.resize((round(LOGO.width * h / LOGO.height), h), Image.LANCZOS)
    from PIL import ImageFilter
    x, y = (v.W - lg.width) // 2, v.FH + 14
    sh = Image.new('L', im.size, 0); sh.paste(lg.split()[3], (x + 1, y + 2)); sh = sh.filter(ImageFilter.GaussianBlur(3)).point(lambda a: int(a * 0.7))
    im.paste((0, 0, 0), (0, 0), sh); im.paste(lg, (x, y), lg)
v.logo = snack_logo
_frame_img = v.frame_img
def frame_img(fr, size):
    im = _frame_img(fr, size)
    if fr.get('circle'):
        cx, cy, r = fr['circle']; d = ImageDraw.Draw(im)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(224, 32, 32), width=8)
    return im
v.frame_img = frame_img
if __name__ == '__main__':
    import os; os.chdir(REPO)
    for s in json.load(open(sys.argv[1])):
        im = v.stack(s); Path(s['out']).parent.mkdir(parents=True, exist_ok=True); im.save(s['out'], quality=92); print(s['out'])
