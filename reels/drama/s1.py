# AI 드라마 시리즈 「그 남자의 속마음」 시즌 1 (12/6) — 힉스필드 AI 인플루언서 2명 · 8화 · 매 화 끝은 궁금증 · 다음 화 첫 3초에 지훈님 내레이션으로 답
# 실제 상담 사연은 쓰지 않아요(일반 상황만) · 화면 속 글자(카톡 · 알림 이름)는 AI가 못 쓰니까 편집에서 자막 · 그래픽으로 얹어요
import sys
sys.path.insert(0, '/home/user/-/carousel/plan90')
from hashtags import tags

TITLE = '그 남자의 속마음'
ONE = '여자 시점으로 갈등을 보여 주고, 마지막에 남자의 속마음 한 줄만 남기고 끊어요. 답은 다음 화 첫 3초, 지훈님 목소리로.'

STYLE = 'Vertical 9:16, photorealistic, same two characters as the reference images, natural candid smartphone look, real skin texture, no makeup look, soft realistic lighting, subtle handheld movement, 24fps, no text on screen'

CHARS = [
 ('그 · 서준 (28)', 'Photorealistic Korean man, 28 years old, natural short black hair, slight stubble, calm but tired eyes, wearing a dark navy knit sweater, average build, real skin texture with pores, no makeup, candid smartphone photo look, soft natural window light, neutral expression, front view and 3/4 view, plain light gray background'),
 ('그녀 · 하윤 (26)', 'Photorealistic Korean woman, 26 years old, shoulder-length dark brown hair slightly messy, minimal makeup, expressive eyes, wearing an oversized cream hoodie, real skin texture, candid smartphone photo look, soft natural window light, neutral expression, front view and 3/4 view, plain light gray background'),
]
PLACES = ['그녀의 방 (침대 · 스탠드 조명) — 기다리는 장면은 늘 여기', '그의 자리 (퇴근길 버스 · 친구들과 술집) — 그의 속마음 장면', '둘의 거실 (소파 · 낮은 조명) — 마주하는 장면']

# (화, 제목, 갈등 한 줄, 첫 3초 내레이션(지난 화의 답 · EP.1은 훅), [(시간, 장면, 자막, 프롬프트)], 끝 자막(궁금증), 고정 댓글, 캡션 핵심 2줄, 태그)
EPS = [
 ('EP.1', '읽고, 답이 없다', '그가 메시지를 읽고 답하지 않는다',
  '(훅) 읽고 답 안 하는 남자. 그날 밤 그는 뭘 하고 있었을까요.',
  [('0~2초', '그녀가 어두운 방에서 휴대폰 화면만 보고 있다 · 빠른 줌인', '"읽음" 뜬 지 3시간',
    'Close-up of the woman sitting on her bed at night, lit only by her phone screen, staring at it without blinking. Fast push-in zoom toward her eyes in the first second, then hold'),
   ('2~6초', '휩팬 → 술집, 그가 울리는 휴대폰을 보다가 엎어 둔다', '같은 시간, 그는',
    'Whip pan transition into a dim bar, the man sitting with friends blurred in the background, his phone buzzes on the table, he looks at it for a second, then turns it face down. Medium shot, shallow depth of field, warm bar light'),
   ('6~11초', '그녀가 길게 쓰다 다 지우고 짧게 보낸다', '할 말은 많았는데, 결국 "자?"',
    'Over-the-shoulder shot of the woman typing a long message on her phone, pausing, deleting it, then typing something very short and sending it. Phone screen blurred and unreadable, quiet tense mood'),
   ('11~15초', '그의 엄지가 답장을 쓰다가 천천히 지운다 · 검은 화면', '',
    "Extreme close-up of the man's thumb typing a long reply on a phone in a dark street, then pausing, then slowly deleting it until the box is empty. Screen glow on his fingers, slow push-in, screen text blurred, ends on the empty box, hard cut to black")],
  '그는 왜, 보내지 않았을까', '그가 쓰다 지운 말, 뭐였을 것 같아요? 한 줄로 남겨주세요 👇',
  '읽고 답 안 하는 남자.\n그날 밤, 그는 답장을 쓰고 있었어요.', ['#연락', '#남자속마음']),
 ('EP.2', '아무 일 없던 듯, "밥 먹었어?"', '다음 날 그가 아무렇지 않게 연락한다',
  '남자가 쓰다 지우는 건, 할 말이 없어서가 아니라 맞는 말을 못 찾아서예요.',
  [('0~2초', '아침, 그녀의 휴대폰이 켜진다 · 그녀가 미간을 찌푸린다 · 줌인', '"밥 먹었어?"',
    'Morning light in her room, the woman picks up her buzzing phone, reads it, and frowns slightly. Snap zoom in on her face'),
   ('2~6초', '사무실, 그가 휴대폰을 보며 답을 기다린다', '그는 이걸로 끝났다고 생각했다',
    'The man at an office desk, glancing at his phone every few seconds while pretending to work, tapping the desk with his finger, natural office light'),
   ('6~11초', '그녀가 "응"을 쓰다 멈춘다', '어젯밤 일은, 없던 일이 됐다',
    "Close-up of the woman's thumb hovering over the keyboard, she types one short word, stops, and stares out the window, soft morning light"),
   ('11~15초', '그녀가 답 대신 휴대폰을 엎어 둔다 · 그의 굳은 턱', '',
    "The woman places her phone face down on the bed and walks out of frame. Match cut to the man's face as he sees no reply, his jaw tightens, slow push-in, cut to black")],
  '이 한마디, 남자에겐 사과일까 회피일까', "그의 \"밥 먹었어?\", 사과 같아요 회피 같아요? '사과' 또는 '회피'만 남겨주세요 👇",
  '싸운 다음 날, 아무 일 없던 듯 "밥 먹었어?"\n남자에게 이 말은 무엇일까요.', ['#연락', '#연애고민']),
 ('EP.3', '친구들이랑 한잔할게', '친구 술자리 문제로 다툰다',
  '남자의 "밥 먹었어?"는 사과예요. 말로 미안하다고 못 하는 남자가 고를 수 있는 가장 쉬운 화해.',
  [('0~2초', '그녀의 휴대폰에 메시지 · 표정이 굳는다 · 줌인', '"오늘 애들이랑 한잔할게"',
    "The woman's phone lights up in her hand, she reads it, her expression hardens. Fast push-in on her eyes"),
   ('2~6초', '그녀가 빠르게 답장을 친다 · 손끝에 힘', '"또?"',
    'Close-up of her fingers typing fast and hard on the phone, she sends and tosses the phone onto the bed, frustrated'),
   ('6~11초', '술집, 그가 단톡에 뭔가 길게 쓴다 · 친구들은 흐리게', '그는 친구들에게 뭔가 보냈다',
    'In a bar, the man types a long message in a group chat, friends blurred laughing around him, he looks tired, phone screen blurred and unreadable'),
   ('11~15초', '친구들이 웃는데 그만 씁쓸하게 웃는다 · 검은 화면', '',
    'The friends burst into laughter at something on their phones, the man smiles bitterly and looks down at his glass, slow push-in on his face, cut to black')],
  '그가 친구들에게 보낸 말은?', '그가 단톡에 보낸 말, 뭐였을 것 같아요? 한 줄로 남겨주세요 👇',
  '친구들이랑 한잔한다는 남자.\n그가 친구들에게 보낸 말은 뭐였을까요.', ['#연애고민', '#남자속마음']),
 ('EP.4', '"우리 얘기 좀 해"', '그녀가 진지한 대화를 요청한다',
  '그가 보낸 말은 이거였어요. "나 요즘 뭘 해도 혼나는 것 같아." 남자는 욕을 하려는 게 아니라, 어디에도 못 한 말을 친구에게 해요.',
  [('0~2초', '그녀가 보내기를 누른다 · 숨을 내쉰다', '"우리 얘기 좀 해"',
    'Close-up of the woman pressing send on her phone, then exhaling slowly, her room dim, tense quiet mood'),
   ('2~6초', '퇴근길 버스, 그가 화면을 보고 굳는다', '그에게 이 말은',
    'The man in a night bus seat, city lights passing outside, he looks at his phone and freezes, the light flickers across his face'),
   ('6~11초', '그녀가 화면을 보다가 눈이 커진다 · 화면은 안 보임', '입력 중…',
    'The woman in bed watches her phone screen, her eyes widen slightly with hope, phone screen not visible to the camera'),
   ('11~15초', '그녀의 표정이 내려앉는다 · 정지 · 검은 화면', '',
    'The same shot, her expression slowly falls, the camera snap zooms into her eyes and freezes for a second, cut to black')],
  '남자가 "얘기 좀 해"를 무서워하는 이유', "\"얘기 좀 해\" 듣고 답 못 한 적 있어요? '있음' 또는 '없음'만 남겨주세요 👇",
  '"우리 얘기 좀 해"\n입력 중이 떴다가, 사라졌다.', ['#연애고민', '#남자속마음']),
 ('EP.5', '갑자기, 다정해진 남자', '다음 날 그가 갑자기 잘해 준다',
  '남자에게 "얘기 좀 해"는 "너 잘못한 거 말할게"로 들려요. 그래서 맞는 답을 고르다가, 멈춰요.',
  [('0~2초', '현관문이 열리고 그가 그녀가 좋아하는 간식을 들고 서 있다', '연락도 없이, 그가 왔다',
    'The woman opens her front door, the man is standing there holding a paper bag of her favorite snacks, a small awkward smile, warm hallway light'),
   ('2~6초', '식탁, 그가 그녀 말에 계속 고개를 끄덕인다', '오늘따라, 너무 다정했다',
    'At a small dining table, the man listens attentively, nodding, refilling her glass, the woman talking and slowly relaxing'),
   ('6~11초', '그녀가 웃는다 · 따뜻한 조명', '다 풀린 줄 알았다',
    'The woman laughs genuinely, warm lamp light, the camera slowly circles the table'),
   ('11~15초', '그녀가 웃는 사이, 그는 창밖을 멍하니 본다 · 검은 화면', '',
    'While she is still laughing, the camera racks focus to the man who is staring blankly out the window, his smile gone, slow push-in, cut to black')],
  '갑자기 잘해 주는 남자, 다시 좋아진 걸까', "갑자기 잘해 주는 남자, 좋은 신호 같아요? '좋은 신호' 또는 '불안한 신호'만 남겨주세요 👇",
  '싸운 다음, 갑자기 다정해진 남자.\n그런데 그는 창밖만 보고 있었어요.', ['#남자속마음', '#연애고민']),
 ('EP.6', '"요즘 좀 바빠"', '그가 바쁘다며 거리를 두고, 모르는 이름의 연락이 온다',
  '갑자기 잘해 주는 건, 미안함이에요. 그리고 미안함은, 결정을 미루는 남자의 방식이기도 해요.',
  [('0~2초', '통화 중인 그녀 · 표정이 식는다', '"요즘 좀 바빠"',
    'The woman on a phone call in her room, listening, her expression slowly cools, snap zoom in on her face'),
   ('2~6초', '카페, 마주 앉은 둘 · 대화가 없다', '만나도, 말이 없었다',
    'A quiet cafe, the man and woman sitting across from each other, both stirring their drinks, long silence, soft daylight'),
   ('6~11초', '테이블 위 그의 휴대폰에 알림 · 그가 급히 뒤집는다', '모르는 이름',
    "Top-down shot of the man's phone on the cafe table lighting up with a notification, the name blurred, his hand quickly flips the phone over"),
   ('11~15초', '틸트 업 → 그걸 본 그녀의 얼굴 · 검은 화면', '',
    'The camera tilts up from the table to the woman, who saw it, her face unreadable, hold for one second, hard cut to black')],
  '그 이름은, 누구일까', '그 이름, 누구일 것 같아요? 한 줄로 남겨주세요 👇',
  '"요즘 좀 바빠"\n그리고 그가 뒤집어 놓은 휴대폰.', ['#남자속마음', '#연애고민']),
 ('EP.7', '보낼까, 말까', '그의 비밀이 드러나는데, 그녀는 이별 문자를 쓰고 있다',
  '그 이름은, 다음 장면에 있어요.',
  [('0~3초', '작은 공방, 그의 손이 은반지를 다듬는다', '그 이름은, 반지 공방',
    "A small jewelry workshop, close-up of the man's hands carefully filing a simple silver ring, warm desk lamp, focused and nervous"),
   ('3~7초', '공방 선생님에게 고개 숙여 인사하는 그 · 반지 상자', '1주년, 그는 몰래 준비하고 있었다',
    'The man bows slightly to a workshop instructor (back to camera, face not shown), holding a small ring box, a shy smile'),
   ('7~11초', '같은 시간, 그녀가 방에서 긴 문자를 쓴다 · 눈물', '같은 시간, 그녀는',
    'Parallel cut: the woman in her dark room typing a long message on her phone, eyes wet, the screen blurred'),
   ('11~15초', '전송 버튼 위에서 멈춘 손가락 · 정지 · 검은 화면', '',
    "Close-up of the woman's finger hovering over the send button, her breathing visible, very slow push-in, the frame freezes just before the finger touches the screen, cut to black")],
  '보낼까, 말까', "당신이라면 보낼까요? '보낸다' 또는 '안 보낸다'만 남겨주세요 👇",
  '그는 몰래 반지를 만들고 있었고,\n그녀는 이별 문자를 쓰고 있었어요.', ['#연애고민', '#남자속마음']),
 ('EP.8', '그 남자의 속마음 (시즌 1 끝)', '그녀는 보내지 않고, 처음으로 제대로 대화한다',
  '그녀는, 보내지 않았어요.',
  [('0~3초', '그녀가 문자를 지우고, 전화를 건다', '"지금 볼 수 있어?"',
    'The woman deletes the long message, takes a breath, and presses call, holding the phone to her ear, nervous'),
   ('3~7초', '밤거리, 그가 뛰어온다 · 숨이 차다', '그는, 바로 왔다',
    'A quiet night street, the man runs toward the camera and stops in front of the woman, out of breath, streetlight glow'),
   ('7~12초', '벤치, 그가 처음으로 길게 말한다 · 그녀가 듣는다', '그가 그동안 못 한 말',
    'On a park bench at night, the man talks slowly and honestly, looking at his hands, the woman listens quietly and her shoulders relax, slow dolly in'),
   ('12~16초', '두 휴대폰이 엎어진 채 벤치에 · 둘이 기대 앉은 뒷모습 · 위쪽 여백', '',
    'Wide shot from behind, the two sitting close on the bench, both phones lying face down beside them, city lights ahead, empty space at the top of the frame for text, slow fade')],
  '시즌 1 끝 · 시즌 2: 그녀의 속마음', '1화부터 8화까지, 당신이 가장 공감한 장면은 몇 화였어요? 숫자만 남겨주세요 👇',
  '읽고 답 안 하던 남자의 속마음.\n8화에서 전부 말해 드릴게요.', ['#남자속마음', '#연애고민']),
]

# EP.8 첫 장면 뒤 지훈님 긴 내레이션 (화면 위 자막과 함께)
FINALE = ('남자는 답장을 안 한 게 아니라, 못 했어요. 맞는 말을 못 찾아서요.\n'
          '"밥 먹었어?"는 사과였고, 친구들에겐 어디에도 못 한 말을 했고,\n'
          '"얘기 좀 해" 앞에서는 혼날까 봐 멈췄고, 갑자기 다정했던 건 미안해서였어요.\n'
          '그리고 바빴던 건, 당신과의 다음을 준비하느라.\n'
          '남자의 침묵이 다 이런 건 아니에요. 하지만 말을 못 하는 남자에게 필요한 건, 몰아붙이는 질문이 아니라 "천천히 말해도 돼" 한마디예요.')

RULES = [
 ('AI 표시', '사람처럼 보이는 AI 영상이라, 올릴 때 인스타 "AI 정보" 라벨을 켜고 캡션 끝에 "AI로 재현한 장면이에요"를 넣어요.'),
 ('인물 고정', '두 사람 캐릭터 이미지를 먼저 만들고 시드를 고정 · 모든 컷에서 같은 이미지를 참조해요.'),
 ('컷 길이', '컷당 2~4초. 길게 뽑을수록 손 · 얼굴이 무너져요. 화마다 4컷 · 15초 안팎.'),
 ('글자', '카톡 · 알림 · 이름은 AI가 정확히 못 써요. 화면은 흐리게 뽑고, 글자는 편집에서 자막 · 그래픽으로 얹어요.'),
 ('목소리', '대사 립싱크는 쓰지 않아요. 자막 + 지훈님 내레이션. 다음 화 첫 3초 = 지난 화의 답 (시리즈의 고정 장치).'),
 ('끝', '마지막 장면 뒤 0.5초 검은 화면 + 끝 자막(궁금증 한 줄). 다음 화 날짜 · 요일은 말하지 않아요.'),
 ('표지', '첫 프레임 왼쪽 위 작은 글씨 "그 남자의 속마음 · EP.N" (매 화 같은 위치 · 같은 디자인).'),
 ('하지 않을 것', '실제 상담 사연 재현 · 연예인 이름 · "댓글 남기면 다음 화 알려드려요" · 3권 · 상담 홍보.'),
]
SCHEDULE = '주 2편 · 화 · 금 21시 제안 (EP.1이 완성되는 주부터). 8화 = 4주. 반응이 좋으면 시즌 2 「그녀의 속마음」(같은 이야기를 여자 시점 해설로).'

def caption(ep):
    n, t, conf, narr, cuts, end, pin, cap, tg = ep
    return f'{cap}\n\n{end}\n\n{TITLE} · {n}\n1화부터 보기 → 프로필 고정 릴스\n\nAI로 재현한 장면이에요. 실제 사연이 아니에요.\n\n{tags(tg)}'
