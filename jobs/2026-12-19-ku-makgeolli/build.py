"""민주당 경주시의원 '고무신·막걸리 선거' 글(고려대 학생총회 식사) 이슈 릴스: spec.json + 자막 시각.
Gemini TTS(Koda, AI 스튜디오 화면) -> src/tts_raw/<key>.webm -> 앞뒤 무음 자르고 1.35배 -> src/tts/<key>.mp3
korea-univ-ref/build.py 방식 그대로."""
import os, json, re, subprocess
J = os.path.dirname(os.path.abspath(__file__))
TEMPO = float(os.environ.get('TEMPO', '1.35'))
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def silences(f):
    e = subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=n=-35dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', e)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', e)]
    return [(a+b)/2 for a,b in zip(st,en)]
SEG = {
 't0': [],
 's1': ["지난 17일 밤, 고려대에서 학생총회가 열렸습니다.", "조희대 대법원장 탄핵을 규탄하는 자리였죠.", "정족수 이천 명을 채우려고, 학생들은 추위 속에서 몇 시간을 버텼고요."],
 's2': ["그런데 이날 밤, 민주당 소속 경주시의원이 엑스에 글을 하나 올렸는데요.", "함박스테이크, 싸이버거, 와퍼, 식사 천삼백 인분을 준비한 건,", "고무신 선거, 막걸리 선거를 보는 것 같다는 겁니다."],
 's3': ["여기에 총회 불참 피켓을 든 학생들 사진을 붙이고,", "용감한 대학생분들을 응원한다고 적었습니다."],
 's4': ["이 글이 퍼지자 고대 커뮤니티는 들끓었습니다.", "추운 날 몇 시간을 기다리는데 그 정도 음식도 못 먹냐,", "뇌물이 칠천 원인가 보다, 라는 말까지 나왔죠."],
 's5': ["알고 보니 이 밥값은,", "졸업생들이 모아 준 후원금이었습니다.", "새벽까지 버틸 핫팩도 같이 나눠 줬고요."],
 's6': ["결국 시의원은 다음 날 아침, 글을 조용히 지웠습니다.", "다른 논란에 초점을 맞추려고 지웠다는 설명인데요."],
 's7': ["한 커뮤니티에선 이런 댓글이 나왔습니다.", "윤석열 탄핵 때 밥 주고 커피 주던 건, 다 까먹었냐."],
 's8': ["새벽 세 시까지 자리를 지킨 학생 이천이백일 명.", "이걸 햄버거 몇 개로 깎아내린 시의원님, 학생들 목소리부터 제대로 들으셨어야죠."],
}
S = 'src/shots/'; SFX = 'src/sfx/'
SP = {"title": ["고대생 밥 1300인분에", "'막걸리 선거'라던 시의원"],
 "source": "디시인사이드 실시간 베스트(491128) 캡처, 해당 시의원 X 게시글 캡처(12.17, 삭제), 세계일보(12.18), 연합뉴스 사진, KUTV 중계 화면, 이라스토야",
 "cover_t": 7.0,
 "scenes": [
  {"tts": "src/tts/t0.mp3", "shots": [{"type": "titlecard", "text": "고대생 밥 1300인분이 막걸리 선거?", "zoom": "none"}], "subs": []},
  {"tts": "src/tts/s1.mp3", "shots": [
    {"type": "image", "src": S+"night.jpg", "fit": "cover", "sfx": SFX+"swipe.mp3", "zoom": "in"},
    {"type": "image", "src": S+"kutv.jpg", "fit": "cover", "cy": 0.62, "at": 2, "sfx": SFX+"snap.mp3", "sfx_db": -8, "zoom": "in"}],
   "subs": [{"lines": ["17일 밤", "고려대 학생총회"], "style": "narr"}, {"lines": ["조희대 대법원장", "탄핵 규탄 자리"], "style": "hl"}, {"lines": ["정족수 2천 명 채우려", "추위 속 몇 시간 버팀"], "style": "white"}]},
  {"tts": "src/tts/s2.mp3", "shots": [
    {"type": "image", "src": S+"tweet.png", "fit": "contain", "bg": [255, 255, 255], "sfx": SFX+"keyboard_big.mp3", "zoom": "in"},
    {"type": "image", "src": S+"tweet_top_box.png", "fit": "contain", "bg": [255, 255, 255], "at": 1, "sfx": SFX+"pop2.mp3", "zoom": "in"}],
   "subs": [{"lines": ["그런데 민주당 소속", "경주시의원이 올린 글"], "style": "narr"}, {"lines": ["\"함박·싸이버거·와퍼", "식사 1300인분은\""], "style": "quote"}, {"lines": ["'고무신 선거'", "'막걸리 선거' 같다"], "style": "red"}],
   "sfx": [{"src": SFX+"dudung.mp3", "at_sub": 2}]},
  {"tts": "src/tts/s3.mp3", "shots": [
    {"type": "image", "src": S+"picket.png", "fit": "contain", "bg": [0, 0, 0], "sfx": SFX+"swipe.mp3", "zoom": "in"},
    {"type": "image", "src": S+"tweet_bottom_box.png", "fit": "contain", "bg": [255, 255, 255], "at": 1, "sfx": SFX+"pop2.mp3", "zoom": "in"}],
   "subs": [{"lines": ["총회 불참 피켓 든", "학생들 사진 붙이고"], "style": "narr"}, {"lines": ["\"용감한 대학생분들", "응원합니다\""], "style": "quote"}]},
  {"tts": "src/tts/s4.mp3", "shots": [
    {"type": "image", "src": S+"tweet_top_box.png", "fit": "contain", "bg": [255, 255, 255], "bw": True, "fx": "wave", "sfx": SFX+"chills.mp3", "zoom": "in"},
    {"type": "image", "src": "src/img/angry_woman.png", "fit": "contain", "shake": True, "at": 1, "sfx": SFX+"boom.mp3", "zoom": "in"},
    {"type": "image", "src": "src/img/pepe_q.jpg", "fit": "contain", "at": 2, "sfx": SFX+"huh.mp3", "zoom": "in"}],
   "subs": [{"lines": ["글이 퍼지자", "고대 커뮤니티 들끓음"], "style": "narr"}, {"lines": ["\"추운 날 그 정도", "음식도 못 먹나\""], "style": "cmt"}, {"lines": ["\"뇌물이 7000원인가", "보다\" ㅋㅋ"], "style": "cmt"}]},
  {"tts": "src/tts/s5.mp3", "shots": [{"type": "image", "src": S+"news_body_box.png", "fit": "contain", "bg": [255, 255, 255], "sfx": SFX+"snap.mp3", "sfx_db": -8, "zoom": "in"}],
   "subs": [{"lines": ["알고 보니 이 밥값"], "style": "narr"}, {"lines": ["졸업생들이 모아 준", "후원금"], "style": "hl"}, {"lines": ["새벽까지 버틸", "핫팩까지 나눠 줌"], "style": "white"}],
   "sfx": [{"src": SFX+"ding.mp3", "at_sub": 1}]},
  {"tts": "src/tts/s6.mp3", "shots": [{"type": "image", "src": S+"news_head_box.png", "fit": "contain", "bg": [255, 255, 255], "sfx": SFX+"swipe.mp3", "zoom": "in"}],
   "subs": [{"lines": ["결국 다음 날 아침", "글 조용히 삭제 ㄷㄷ"], "style": "narr"}, {"lines": ["\"다른 부분에 초점", "맞추려고 지웠다\""], "style": "quote"}]},
  {"tts": "src/tts/s7.mp3", "shots": [{"type": "image", "src": S+"news_photo.jpg", "fit": "cover", "sfx": SFX+"swoosh_short.mp3", "zoom": "in"}],
   "subs": [{"lines": ["다른 커뮤니티 반응은"], "style": "narr"}, {"lines": ["\"윤 탄핵 때 밥·커피", "준 건 다 까먹었냐\""], "style": "cmt"}],
   "sfx": [{"src": SFX+"ding.mp3", "at_sub": 1}]},
  {"tts": "src/tts/s8.mp3", "shots": [
    {"type": "image", "src": S+"kutv.jpg", "fit": "cover", "cy": 0.62, "sfx": SFX+"snap.mp3", "sfx_db": -8, "zoom": "out"},
    {"type": "image", "src": S+"tweet_top_box.png", "fit": "contain", "bg": [255, 255, 255], "bw": True, "at": 1, "sfx": SFX+"smack.mp3", "zoom": "in"}],
   "subs": [{"lines": ["새벽 3시까지 남은", "학생 2,201명"], "style": "white"}, {"lines": ["햄버거로 깎아내린 시의원님", "학생 목소리부터 들으시길"], "style": "red"}]},
 ]}
os.makedirs(f'{J}/src/tts', exist_ok=True)
for sc in SP['scenes']:
    key = os.path.basename(sc['tts'])[:-4]; raw = f'{J}/src/tts_raw/{key}.wav'; out = f'{J}/{sc["tts"]}'
    af = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,'
          'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,'
          f'atempo={TEMPO},apad=pad_dur=0.12')
    tmpw = out[:-4] + '_tmp.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',af,'-ar','44100','-ac','2',tmpw],check=True)
    mv = float(re.findall(r'mean_volume: ([-\d.]+)', subprocess.run(['ffmpeg','-i',tmpw,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr)[0])
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmpw,'-af',f'volume={-16-mv:.2f}dB','-b:a','192k',out],check=True); os.remove(tmpw)
    segs = SEG[key]; D = dur(out)
    if not segs: json.dump([], open(out[:-4]+'.json','w')); print(key, round(D,2)); continue
    assert len(segs) == len(sc['subs']), key
    L = [len(s.replace(' ','')) for s in segs]; tot = sum(L); sil = silences(out); bounds = []; acc = 0
    for k in range(len(segs)-1):
        acc += L[k]; est = D*acc/tot
        near = [s for s in sil if abs(s-est) < 0.7]
        bounds.append(min(near, key=lambda s: abs(s-est)) if near else est)
    edges = [0]+bounds+[D]
    words = [{'text': ''.join(''.join(sc['subs'][k]['lines']).split()).replace('"',''), 'start': edges[k], 'end': edges[k+1]-0.03} for k in range(len(segs))]
    json.dump(words, open(out[:-4]+'.json','w'), ensure_ascii=False)
    print(key, round(D,2), [round(b,2) for b in bounds])
json.dump(SP, open(f'{J}/spec.json','w'), ensure_ascii=False, indent=1)
