"""고려대 학생총회 '그 커뮤' 반응 릴스: spec.json + 자막 시각(json) 만들기.
Gemini TTS(Koda) wav -> 앞뒤 무음 자르고 1.35배·+3.5dB -> src/tts/<key>.mp3
자막 경계 = 대본 조각 글자 수 비율로 잡고, 가까운 숨 쉬는 곳(무음)에 맞춤."""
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
 's1': ["어제 저녁, 고려대 학생총회가 열렸습니다.", "안건은 조희대 대법원장 탄핵소추 규탄이었죠."],
 's2': ["기말고사 기간에, 추위 속에서도 학생들이 몰려와", "새벽 한 시에 정족수 이천 명을 채웠고요."],
 's3': ["새벽 세 시,", "이천이백일 명 중 이천백육십육 명이 찬성.", "찬성률 98.4퍼센트였습니다."],
 's4': ["그러자 그 커뮤가 또 발끈했습니다.", "새벽 세 시에 의결이라니, 특정 세력만 모인 거라는데요.", "이천 명이 특정 세력이면, 그 세력 꽤 크네요."],
 's5': ["계엄 해제까지도 세 시간이 안 걸렸다며,", "갑자기 계엄 얘기까지 꺼냈습니다. 대법원장 탄핵 얘기에", "왜 계엄이 나오는지는, 아무도 모릅니다."],
 's6': ["댓글엔, 저 시간에 삼권분립 공부나 하라는 말까지.", "학생들이 반대한 게 바로,", "사법부를 흔드는 탄핵인데 말이죠."],
 's7': ["역시 이명박 학교,", "계엄이 성공했어야 되냐는 글까지 올라왔습니다.", "결과가 마음에 안 들면 학교째로 낙인찍는, 늘 보던 그 패턴이죠."],
 's8': ["이 글들을 본 다른 커뮤니티는 어이없다는 반응입니다.", "고대생한테 공부하라고 훈수 둔다며 웃었고,", "계엄은 계엄이고 못하는 건 못하는 거라는 댓글은 추천 삼백 개를 넘겼죠."],
 's9': ["추위 속에 새벽까지 남은 학생 이천 명.", "그 커뮤 반응, 여러분은 어떻게 보시나요?"],
}
q = lambda *l: list(l)
SP = {"title": ["고려대 탄핵 규탄 의결에", "또 화난 '그 커뮤' 반응"],
 "source": "뽐뿌 자유게시판 글·댓글 캡처(12.17~18, 에펨코리아 '고려대 총회에 또 화난 커뮤' 글 경유), 에펨코리아 댓글, 경향신문·연합뉴스 사진, KUTV 중계 화면, 신아일보 기사(12.18), 이라스토야",
 "cover_t": 9.0,
 "scenes": [
  {"tts": "src/tts/t0.mp3", "shots": [{"type": "titlecard", "text": "새벽 3시 고려대 학생총회", "zoom": "none"}], "subs": []},
  {"tts": "src/tts/s1.mp3", "shots": [{"type": "image", "src": "src/shots/night.jpg", "fit": "cover", "sfx": "src/sfx/swipe.mp3", "zoom": "in"}],
   "subs": [{"lines": ["어제 저녁", "고려대 학생총회"], "style": "narr"}, {"lines": ["안건은 조희대 대법원장", "탄핵소추 규탄"], "style": "hl"}]},
  {"tts": "src/tts/s2.mp3", "shots": [{"type": "image", "src": "src/shots/kutv.jpg", "fit": "cover", "cy": 0.62, "sfx": "src/sfx/snap.mp3", "sfx_db": -8, "zoom": "in"}],
   "subs": [{"lines": ["기말고사 기간, 추위에도", "학생들이 몰려"], "style": "narr"}, {"lines": ["새벽 1시", "정족수 2천 명 채움"], "style": "hl"}]},
  {"tts": "src/tts/s3.mp3", "shots": [{"type": "image", "src": "src/shots/kutv.jpg", "fit": "contain", "bg": [0, 0, 0], "sfx": "src/sfx/dudung.mp3", "zoom": "in"}],
   "subs": [{"lines": ["새벽 3시 표결 결과"], "style": "white"}, {"lines": ["2,201명 중", "2,166명 찬성"], "style": "hl"}, {"lines": ["찬성률 98.4%"], "style": "red"}],
   "sfx": [{"src": "src/sfx/boom.mp3", "at_sub": 2}]},
  {"tts": "src/tts/s4.mp3", "shots": [
    {"type": "image", "src": "src/img/angry_woman.png", "fit": "contain", "shake": True, "sfx": "src/sfx/boom.mp3", "zoom": "in"},
    {"type": "image", "src": "src/shots/post1.png", "fit": "contain", "bg": [255, 255, 255], "at": 1, "sfx": "src/sfx/keyboard_big.mp3", "zoom": "in"},
    {"type": "image", "src": "src/img/pepe_q.jpg", "fit": "contain", "at": 2, "sfx": "src/sfx/huh.mp3", "zoom": "in"}],
   "subs": [{"lines": ["그러자 '그 커뮤'가", "또 발끈했습니다"], "style": "narr"}, {"lines": ["\"새벽 3시에 의결이라..", "특정세력만 모인거잖아\""], "style": "quote"}, {"lines": ["2천 명이 특정 세력이면", "그 세력 꽤 크네요 ㅋㅋ"], "style": "hl"}]},
  {"tts": "src/tts/s5.mp3", "shots": [{"type": "image", "src": "src/shots/post1b.png", "fit": "contain", "bg": [255, 255, 255], "bw": True, "fx": "wave", "sfx": "src/sfx/chills.mp3", "zoom": "in"}],
   "subs": [{"lines": ["\"계엄 해제까지도", "3시간도 안 걸렸는데...\""], "style": "quote"}, {"lines": ["대법원장 탄핵 얘기에", "갑자기 계엄?"], "style": "narr"}, {"lines": ["왜 나오는지는", "아무도 모릅니다"], "style": "hl"}]},
  {"tts": "src/tts/s6.mp3", "shots": [{"type": "comments", "items": [["저 시간에 삼권분립 공부나 하지 ㅋㅋ", 6], ["날치기 수준", 1]], "hl": "삼권분립 공부나 하지", "fx": "whip", "sfx": "src/sfx/swipe.mp3", "zoom": "none"}],
   "subs": [{"lines": ["\"저 시간에 삼권분립", "공부나 하지 ㅋㅋ\""], "style": "cmt"}, {"lines": ["학생들이 반대한 게 바로"], "style": "narr"}, {"lines": ["사법부 흔드는 탄핵", "인데 말이죠"], "style": "red"}],
   "sfx": [{"src": "src/sfx/smack.mp3", "at_sub": 2}]},
  {"tts": "src/tts/s7.mp3", "shots": [
    {"type": "image", "src": "src/shots/post_mb.png", "fit": "contain", "bg": [255, 255, 255], "sfx": "src/sfx/snap.mp3", "sfx_db": -8, "zoom": "in"},
    {"type": "image", "src": "src/shots/post_gyeom.png", "fit": "contain", "bg": [255, 255, 255], "at": 1, "sfx": "src/sfx/keyboard_big.mp3", "zoom": "in"}],
   "subs": [{"lines": ["\"역시 이명박 학교\""], "style": "quote"}, {"lines": ["\"계엄이 성공했어야", "되나?\""], "style": "quote"}, {"lines": ["마음에 안 들면 학교째 낙인", "늘 보던 그 패턴"], "style": "hl"}],
   "sfx": [{"src": "src/sfx/dudung.mp3", "at_sub": 2}]},
  {"tts": "src/tts/s8.mp3", "shots": [{"type": "comments", "items": [["계엄 잘못한거 처벌받고 있는거랑 민주당 못하니까 욕하는거랑 왜 동일시하는거냐;;; 계엄은 계엄이고 국정운영 못하는건 못하는건데", 319]], "hl": "계엄은 계엄이고", "fx": "whip", "sfx": "src/sfx/swipe.mp3", "zoom": "none"}],
   "subs": [{"lines": ["다른 커뮤니티는", "어이없다는 반응"], "style": "narr"}, {"lines": ["\"고대생한테", "공부하라 시전중 ㅋㅋ\""], "style": "cmt"}, {"lines": ["\"계엄은 계엄이고", "못하는 건 못하는 건데\""], "style": "cmt"}],
   "sfx": [{"src": "src/sfx/ding.mp3", "at_sub": 2}]},
  {"tts": "src/tts/s9.mp3", "shots": [
    {"type": "image", "src": "src/shots/night.jpg", "fit": "cover", "sfx": "src/sfx/snap.mp3", "sfx_db": -8, "zoom": "out"},
    {"type": "image", "src": "src/img/clap_girl.png", "fit": "contain", "at": 1, "sfx": "src/sfx/tada.mp3", "zoom": "in"}],
   "subs": [{"lines": ["추위 속 새벽까지 남은", "학생 2천 명"], "style": "white"}, {"lines": ["'그 커뮤' 반응", "어떻게 보시나요?"], "style": "hl"}]},
 ]}

os.makedirs(f'{J}/src/tts', exist_ok=True)
for sc in SP['scenes']:
    key = os.path.basename(sc['tts'])[:-4]; raw = f'{J}/src/tts_raw/{key}.wav'; out = f'{J}/{sc["tts"]}'
    af = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,'
          'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,'
          f'atempo={TEMPO},volume=3.5dB,apad=pad_dur=0.12')
    tmpw = out[:-4] + '_tmp.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',af,'-ar','44100','-ac','2',tmpw],check=True)
    mv = float(re.findall(r'mean_volume: ([-\d.]+)', subprocess.run(['ffmpeg','-i',tmpw,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr)[0])
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmpw,'-af',f'volume={-16-mv:.2f}dB','-b:a','192k',out],check=True); os.remove(tmpw)
    segs = SEG[key]; D = dur(out)
    if not segs: json.dump([], open(out[:-4]+'.json','w')); continue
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
