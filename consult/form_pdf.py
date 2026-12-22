# 신청서 · 휴대폰에서 바로 쓰는 PDF (12/1) — 칸을 누르면 글자가 써지는 양식(입력 칸 · V 칸 · 체크박스는 쓰지 않아요)
# 워드(.docx)는 휴대폰에서 글을 못 쓴다는 불편이 있어서, 아이폰 '파일' 앱 · 안드로이드 'Google Drive' PDF 보기에서 바로 채우는 PDF로.
# 글꼴: 나눔고딕 · 나눔명조(OFL) → .work/fonts/ (저장소에는 안 올려요 · google/fonts의 ofl/nanumgothic · ofl/nanummyeongjo)
# python3 form_pdf.py → files/남자심리분석_신청서.pdf
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

D = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(D, '..', '.work', 'fonts')
pdfmetrics.registerFont(TTFont('NG', os.path.join(FD, 'NanumGothic-Regular.ttf')))
pdfmetrics.registerFont(TTFont('NGB', os.path.join(FD, 'NanumGothic-Bold.ttf')))
pdfmetrics.registerFont(TTFont('NGX', os.path.join(FD, 'NanumGothic-ExtraBold.ttf')))
pdfmetrics.registerFont(TTFont('NM', os.path.join(FD, 'NanumMyeongjo-ExtraBold.ttf')))

INK, MUTED, LINE, GOLD, SOFT, FIELD = (HexColor(c) for c in ('#17161a', '#76707c', '#e4ded4', '#a87a2e', '#f7efe1', '#fbf7f0'))
W, H = A4
M = 40
CW = W - 2 * M
TOP, BOT = H - 92, 70
OUT = os.path.join(D, 'files', '남자심리분석_신청서.pdf')

c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle('남자 심리 분석 신청서')
c.setAuthor('남자들끼리 하는 말 (@mszexc)')
c.setSubject('1:1 남자 심리 분석 신청서 · 휴대폰에서 칸을 눌러 바로 작성')
st = {'y': TOP, 'page': 1}
form = c.acroForm


def chrome():
    c.setFillColor(GOLD); c.rect(0, H - 6, W, 6, stroke=0, fill=1)
    c.setFont('NGB', 9); c.setFillColor(GOLD); c.drawString(M, H - 34, '남자들끼리 하는 말  ·  1:1 남자 심리 분석')
    c.setFillColor(MUTED); c.drawRightString(W - M, H - 34, f'{st["page"]}쪽')
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(M, H - 44, W - M, H - 44)
    c.line(M, 50, W - M, 50)
    c.setFont('NG', 8); c.setFillColor(MUTED)
    c.drawString(M, 36, '@mszexc  ·  남자 입장에서 해석해 드리는 서비스예요 (의료 · 치료 목적 아님)')
    c.drawRightString(W - M, 36, '다 쓰면 저장 → 카톡 채널 채팅방에 이 파일을 보내주세요')


def new_page():
    c.showPage(); st['page'] += 1; st['y'] = TOP; chrome()


def need(h):
    if st['y'] - h < BOT:
        new_page()


def text(s, size=10, font='NG', color=INK, lead=1.5, x=M, width=CW):
    lines = []
    for para in s.split('\n'):
        lines += simpleSplit(para, font, size, width) or ['']
    need(len(lines) * size * lead)
    c.setFont(font, size); c.setFillColor(color)
    for ln in lines:
        st['y'] -= size * lead
        c.drawString(x, st['y'] + size * 0.3, ln)


def h2(no, title, small=''):
    need(60)
    st['y'] -= 22
    c.setFont('NM', 15); c.setFillColor(GOLD); c.drawString(M, st['y'], no)
    c.setFont('NGX', 15); c.setFillColor(INK); c.drawString(M + 20, st['y'], title)
    if small:
        c.setFont('NG', 9); c.setFillColor(MUTED); c.drawString(M + 26 + pdfmetrics.stringWidth(title, 'NGX', 15), st['y'] + 1, small)
    st['y'] -= 10
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(M, st['y'], W - M, st['y'])
    st['y'] -= 6


def label(t, hint=None, req=False):
    need(40)
    st['y'] -= 16
    c.setFont('NGB', 10.5); c.setFillColor(INK); c.drawString(M, st['y'], t)
    if req:
        c.setFont('NGB', 8); c.setFillColor(HexColor('#b3412f'))
        c.drawString(M + pdfmetrics.stringWidth(t, 'NGB', 10.5) + 6, st['y'] + 1, '필수')
    if hint:
        text(hint, size=8.5, color=MUTED, lead=1.45)
    st['y'] -= 4


def field(name, h=22, multi=False, x=M, width=CW, tip=None):
    need(h + 6)
    st['y'] -= h
    form.textfield(name=name, tooltip=tip or name, x=x, y=st['y'], width=width, height=h,
                   fontName='Helvetica', fontSize=10 if multi else 11, borderStyle='solid', borderWidth=0.8,
                   borderColor=HexColor('#d9c7a3'), fillColor=FIELD, textColor=INK, forceBorder=True,
                   fieldFlags='multiline' if multi else '', maxlen=20000 if multi else 300)
    st['y'] -= 6


VBOX = 17  # 체크 대신 'V'를 쓰는 작은 칸: 체크박스는 앱마다 눌리지 않는 경우가 있어서(12/1 지훈님 폰), 글자 칸으로 통일


def vbox(name, tip, x, y):
    form.textfield(name=name, tooltip=tip, x=x, y=y, width=VBOX, height=VBOX, fontName='Helvetica', fontSize=11,
                   borderStyle='solid', borderWidth=1, borderColor=GOLD, fillColor=white, textColor=INK,
                   forceBorder=True, fieldFlags='', maxlen=2)


def checks(prefix, opts, cols=2, tip=''):
    colw = CW / cols
    rows = (len(opts) + cols - 1) // cols
    need(rows * 22 + 4)
    top = st['y']
    for i, o in enumerate(opts):
        r, k = divmod(i, cols)
        x = M + k * colw; y = top - 18 - r * 22
        vbox(f'{prefix}_{i + 1}', f'{tip}{o}', x, y - 4)
        c.setFont('NG', 10); c.setFillColor(INK); c.drawString(x + 23, y + 1.5, o)
    st['y'] = top - rows * 22 - 4


# ── 1쪽: 제목 · 쓰는 법 ──────────────────────────────
chrome()
st['y'] -= 24
c.setFont('NM', 26); c.setFillColor(INK); c.drawString(M, st['y'], '남자 심리 분석 신청서')
st['y'] -= 14
c.setFillColor(GOLD); c.rect(M, st['y'] - 2, 30, 2.5, stroke=0, fill=1)
st['y'] -= 10

# 쓰는 법 상자
box_top = st['y']
how = [('휴대폰에서 쓰는 법', 'NGB', INK),
       ('카톡 안에서 바로 열면 글이 안 써져요. 오른쪽 위 메뉴 → "다른 앱으로 열기"를 눌러주세요.', 'NG', INK),
       ('· 아이폰: "파일"(또는 "PDF")로 열기 → 회색 칸을 누르면 글이 써져요 → 다 쓰면 완료 → 공유 → 카카오톡', 'NG', INK),
       ('· 안드로이드: "Google Drive" 또는 PDF 앱으로 열기 → 양식 작성 → 저장 → 카카오톡으로 공유', 'NG', INK),
       ('고르는 문항은 네모 칸을 누르고 V(또는 O)를 써 주세요.', 'NGB', GOLD),
       ('다 못 채워도 괜찮아요. 아는 만큼만 적어주시면 나머지는 제가 여쭤볼게요.', 'NG', MUTED),
       ('사진 · 카톡 캡처는 이 파일을 보낸 다음 채팅방에 사진으로 따로 보내주세요.', 'NG', MUTED)]
lines = []
for t, f, col in how:
    for ln in simpleSplit(t, f, 9.5, CW - 24):
        lines.append((ln, f, col))
bh = len(lines) * 15 + 18
c.setFillColor(SOFT); c.roundRect(M, box_top - bh, CW, bh, 6, stroke=0, fill=1)
c.setFillColor(GOLD); c.rect(M, box_top - bh, 3, bh, stroke=0, fill=1)
yy = box_top - 18
for ln, f, col in lines:
    c.setFont(f, 9.5); c.setFillColor(col); c.drawString(M + 14, yy, ln); yy -= 15
st['y'] = box_top - bh - 4
text('남자 입장에서 상황을 해석해 드리는 서비스이며, 의료 · 치료 목적이 아니에요. 재회 같은 결과를 100% 장담하지 않아요.', size=8.5, color=MUTED)

# ── 0. 신청 정보 ─────────────────────────────────
h2('0', '신청 정보')
label('신청 상품', '하나의 네모 칸에 V를 써 주세요.', req=True)
checks('product', ['A · 남자 심리 분석', 'B · 심리 분석 + 보낼 말 대본', 'C · 재회 · 관계 회복 4주 플랜', 'T · 실시간 분석 (전화 · 카톡)'], cols=2, tip='신청 상품 ')
label('T를 고르셨다면', '방법과 시간에도 V를 써 주세요.')
checks('t', ['전화', '카톡', '30분', '60분'], cols=4, tip='실시간 분석 ')
label('입금자명', req=True); field('입금자명')
label('추가 옵션', '첨삭 · 추가 질문 등 · 없으면 비워두세요'); field('추가옵션')

# ── 1. 기본 정보 ─────────────────────────────────
h2('1', '기본 정보')
label('1) 이름'); field('이름')
label('2) 나이 · MBTI', 'MBTI는 모르면 비워두세요.')
need(30)
c.setFont('NG', 9.5); c.setFillColor(MUTED)
c.drawString(M, st['y'] - 15, '나'); c.drawString(M + CW / 2 + 6, st['y'] - 15, '그')
yy = st['y']
field('나이MBTI_나', x=M + 16, width=CW / 2 - 22)
st['y'] = yy
field('나이MBTI_그', x=M + CW / 2 + 22, width=CW / 2 - 22)
label('3) 지금 관계')
checks('relation', ['연애 중', '썸', '헤어짐', '재회 고민', '기타'], cols=5, tip='지금 관계 ')
label('4) 만난 기간', '헤어졌다면 사귄 기간과 헤어진 지 얼마나 됐는지 같이 (예: 1년 2개월 · 헤어진 지 3주)'); field('만난기간')

# ── 2. 관상 ─────────────────────────────────────
h2('2', '관상', '선택')
label('5) · 6) 보낼 얼굴 사진')
checks('photo', ['둘 다 보낼게요 (나 1장 + 그 1~2장)', '그 사람만', '나만', '안 보낼게요'], cols=2, tip='사진 ')
text('1년 안에 찍은, 필터 · 보정 없는 정면 사진이면 좋아요. 분석에만 쓰고 끝나면 바로 지워요.\n안 보내셔도 이야기와 카톡으로 분석해 드려요.', size=8.5, color=MUTED)

# ── 3. 둘의 이야기 ───────────────────────────────
h2('3', '둘의 이야기')
label('7) 처음 만난 날부터 지금까지',
      '어디서 · 어떻게 만났는지 / 누가 먼저 다가가고 고백했는지 / 그의 일과 쉬는 날, 술 · 취미 / '
      '주로 싸운 이유와, 싸울 때 내가 한 말 · 그가 한 말 / 결혼 · 돈 같은 앞날 얘기를 누가 언제 꺼냈고 그는 뭐라고 했는지 / '
      '(헤어졌다면) 누가 어떤 말로, 다시 만난 적이 있다면 누가 잡았는지 / 지금 연락 상태 (잘 됨 · 뜸함 · 읽고 답 없음 · 차단 · 내가 끊음)\n'
      '순서는 상관없어요. 모르는 건 빼도 돼요.')
field('둘의이야기', h=205, multi=True)
label('8) 그는 만났을 때와 카톡 · DM 할 때 어때요? 요즘 제일 신경 쓰는 일은요?', '말투, 누가 먼저 연락하는지, 일할 때와 쉴 때의 답장 · 예전과 지금이 다르면 같이 / 요즘 바쁜 일 (직장 · 시험 · 시합 · 돈 등)')
field('만날때와카톡', h=110, multi=True)

# ── 4. 지금 고민 ─────────────────────────────────
h2('4', '지금 고민')
label('9) 지금 제일 고민되는 것', '무엇이 걱정되는지, 왜 그런 생각이 드는지 · 길어도 괜찮아요')
field('고민', h=150, multi=True)
label('10) 해석받고 싶은 그의 말이나 행동', '들은 그대로 적어주세요. 바로 앞에 내가 한 말도 같이 적어주시면 훨씬 정확해요.')
field('그의말행동', h=110, multi=True)
label('11) 지금까지 내가 해본 것과 그의 반응', '최근에 보낸 카톡은 문장 그대로 · 날짜 · 읽었는지 / 헤어진 뒤 그가 한 행동 (연락 · 차단 · 언팔 · 사진 내림). 없으면 비워두세요.')
field('해본것', h=90, multi=True)
label('12) 카톡 캡처 (최대 10장)', '이 파일을 보낸 다음 채팅방에 사진으로 보내주세요. 가장 최근 대화와, 분위기가 바뀐 때의 대화를 섞어서요.')

# ── 5. 내가 원하는 것 ────────────────────────────
h2('5', '내가 원하는 것')
label('13) 원하는 방향')
checks('goal', ['재회', '관계 회복', '속마음만 알고 싶어요', '깔끔하게 정리', '아직 모르겠어요'], cols=3, tip='원하는 방향 ')
label('14) 꼭 답받고 싶은 질문', '최대 5개')
for i in range(1, 6):
    need(28)
    c.setFont('NGB', 10); c.setFillColor(GOLD); c.drawRightString(M + 12, st['y'] - 15, str(i))
    field(f'질문{i}', x=M + 18, width=CW - 18)
label('언제까지 답이 필요한가요?', '예: 이번 주말에 만나기로 함 · 급하지 않음'); field('기한')

# ── 6. 확인 및 동의 ──────────────────────────────
h2('6', '확인 및 개인정보 동의', '필수 3개 칸에 V를 써 주세요')
items = [('(필수) 15) 만 19세 이상입니다.', 'agree_15'),
         ('(필수) 16) 재회 · 관계 회복 등 원하는 결과를 100% 장담하지 않으며, 결과를 이유로 한 환불은 어렵다는 점을 확인했습니다.', 'agree_16'),
         ('(필수) 17) 이름, 나이, 사진, 대화 내용을 분석 목적으로만 수집 · 이용하는 데 동의합니다. 사진은 분석이 끝나면 바로, 나머지 정보는 30일 후 지웁니다.', 'agree_17'),
         ('(선택) 18) 후기를 남기면, 이름과 세부 내용을 바꿔서 소개해도 됩니다.', 'agree_18')]
for t, nm in items:
    ls = simpleSplit(t, 'NG', 9.5, CW - 22)
    need(len(ls) * 14 + 10)
    top = st['y'] - 4
    vbox(nm, t, M, top - 15)
    c.setFont('NG', 9.5); c.setFillColor(INK)
    for k, ln in enumerate(ls):
        c.drawString(M + 24, top - 10 - k * 14, ln)
    st['y'] = top - len(ls) * 14 - 6

label('작성한 날'); field('작성일', x=M, width=CW / 2)
st['y'] -= 8
text('다 쓰셨으면 저장한 뒤, 카톡 채널 채팅방에 이 파일을 그대로 보내주세요. 고맙습니다.', size=10, font='NGB', color=GOLD)
c.save()

# 칸에 쓴 한글이 어느 앱에서나 보이도록: 보는 앱이 글자 모양을 다시 그리게 표시(NeedAppearances)
# + 입력 칸 글꼴을 한글 표준 글꼴(HYGoThic-Medium · Adobe Korea1)로: reportlab은 칸 글꼴로 Helvetica만 허용해서, 저장 뒤에 바꿔요.
#   글꼴 파일을 넣지 않아도 아이폰 · 안드로이드 · 아크로뱃이 자기 한글 글꼴로 그려요.
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject, DictionaryObject, ArrayObject, NumberObject, TextStringObject
r = PdfReader(OUT); w = PdfWriter(clone_from=r)
af = w._root_object['/AcroForm']
af[NameObject('/NeedAppearances')] = BooleanObject(True)
desc = DictionaryObject({NameObject('/Type'): NameObject('/FontDescriptor'), NameObject('/FontName'): NameObject('/HYGoThic-Medium'),
    NameObject('/Flags'): NumberObject(6), NameObject('/FontBBox'): ArrayObject([NumberObject(v) for v in (-6, -145, 1003, 880)]),
    NameObject('/ItalicAngle'): NumberObject(0), NameObject('/Ascent'): NumberObject(880), NameObject('/Descent'): NumberObject(-120),
    NameObject('/CapHeight'): NumberObject(880), NameObject('/StemV'): NumberObject(93)})
cid = DictionaryObject({NameObject('/Type'): NameObject('/Font'), NameObject('/Subtype'): NameObject('/CIDFontType0'),
    NameObject('/BaseFont'): NameObject('/HYGoThic-Medium'), NameObject('/DW'): NumberObject(1000),
    NameObject('/CIDSystemInfo'): DictionaryObject({NameObject('/Registry'): TextStringObject('Adobe'),
        NameObject('/Ordering'): TextStringObject('Korea1'), NameObject('/Supplement'): NumberObject(1)}),
    NameObject('/FontDescriptor'): w._add_object(desc)})
kfont = w._add_object(DictionaryObject({NameObject('/Type'): NameObject('/Font'), NameObject('/Subtype'): NameObject('/Type0'),
    NameObject('/BaseFont'): NameObject('/HYGoThic-Medium'), NameObject('/Encoding'): NameObject('/UniKS-UCS2-H'),
    NameObject('/DescendantFonts'): ArrayObject([w._add_object(cid)])}))
dr = af.get('/DR')
dr = dr.get_object() if dr is not None else DictionaryObject()
fonts = dr.get('/Font'); fonts = fonts.get_object() if fonts is not None else DictionaryObject()
fonts[NameObject('/KR')] = kfont; dr[NameObject('/Font')] = fonts; af[NameObject('/DR')] = dr
import re
for page in w.pages:
    for ref in page.get('/Annots') or []:
        a = ref.get_object()
        if a.get('/FT') == '/Tx':
            da = str(a.get('/DA', '/Helv 11 Tf 0 g'))
            a[NameObject('/DA')] = TextStringObject(re.sub(r'/\S+ ([0-9.]+) Tf', r'/KR \1 Tf', da))
            rect = [float(v) for v in a['/Rect']]
            if rect[2] - rect[0] < 30: a[NameObject('/Q')] = NumberObject(1)  # V 칸은 가운데 정렬
            if '/AP' in a: del a['/AP']
with open(OUT, 'wb') as fh:
    w.write(fh)
print('ok', OUT, len(r.pages), 'pages', len(r.get_fields() or {}), 'fields')
