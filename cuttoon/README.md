# AI 컷툰 계정 (12/18)

메인 계정과 이어지는 AI 컷툰 계정입니다. 위 칸에는 여자친구가 보는 장면, 아래 칸에는 남자 속마음이나 남자들 단톡방을 그립니다.

## 캐릭터 (sheets/)
| 파일 | 이름 | 설정 | 색 |
|---|---|---|---|
| junho.jpg | 준호 | 29 · 영업직 · 말은 짧고 속은 길다 · "ㅇㅇ", "별거 아니야", "아무거나" | 네이비 |
| harin.jpg | 하린 | 28 · 디자이너 · 장문 카톡파 · "근데 진짜 괜찮아?" | 크림 · 코랄 |
| taesik.jpg | 태식 | 29 · 준호 대학 동기, 결혼 2년 차 · 현실 조언 · "그건 아니지" | 갈색 |
| minjae.jpg | 민재 | 28 · 헬스장 친구, 솔로 · 장난 · "ㅋㅋ 망함" | 회색 |

- 컷을 뽑을 때 해당 캐릭터 시트를 참조 이미지로 같이 넣어야 얼굴이 유지됩니다.
- 말풍선 글씨는 AI로 뽑지 않고 직접 얹습니다. 카톡 화면 컷은 `kt_cuts.py`로 만듭니다.
- 올릴 때 인스타그램 "AI 정보" 라벨을 켭니다.

## 카톡 컷 (kt_out/)
- ep1_cut1_phone.png — 1편 컷1 하린 휴대폰 화면 (그림 속 휴대폰에 넣거나 단독 컷)
- ep3_cut2.png · ep3_cut3.png · ep3_cut4.png — 3편 컷2~4 단톡방 (그대로 한 컷)
- ep3_cut5_phone.png — 3편 컷5 준호가 찾아낸 두 달 전 대화 (그림 속 휴대폰에 넣는 용)

`python3 kt_cuts.py && node ../carousel/photo_story/style_samples/render.js $PWD/kt_cuts.html $PWD/kt_out` (출력은 01~05.png → 위 이름으로 바꿈)

## 1편 완성본 (ep1/)
- `raw/c1~c6.png` AI 그림(캐릭터 시트 참조) → `compose.py`가 말풍선·자막을 얹어 `out/01~06.png` (1080×1350)
- `python3 ep1/compose.py && node carousel/photo_story/style_samples/render.js $PWD/ep1/ep1.html $PWD/ep1/out`
- 컷3은 신호 대기 중(차가 멈춘 상태)으로 그림

## 2편 · 3편 완성본

- 공용 CSS·헬퍼: `common.py` (1편 `ep1/compose.py`의 CSS를 그대로 가져다 씀)
- 2편 「"아무거나"를 고르는 남자」 6컷: `ep2/compose.py` → `ep2/out/01~06.png`
  - AI 그림 2장: `raw/c1.png`(거리 투샷 → 1·2·5컷 확대), `raw/c6.png`(칼국숫집 앞)
  - 3·4컷(머릿속 회의실, 화이트보드)은 HTML로 직접 그림. 3컷 얼굴 아바타만 c1을 잘라 씀
- 3편 「"별거 아니야"의 3시간」 7컷: `ep3/compose.py` → `ep3/out/01~07.png`
  - AI 그림 1장: `raw/key.png`(카페 선물 상자 → 1컷 전체, 6컷 하린, 7컷 장갑 확대)
  - 2~4컷은 `kt_out` 카톡 컷, 5컷은 새벽 휴대폰 화면(직접 그림)
- 「AI 생성 이미지」 표시는 AI 그림이 들어간 컷에만 넣음
- 렌더: `python3 compose.py && node ../../carousel/photo_story/style_samples/render.js $PWD/epN.html $PWD/out`
