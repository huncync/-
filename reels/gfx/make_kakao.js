// 릴스 해결 장면에 얹는 카톡 말풍선 (투명 배경 PNG · 1080x1920 영상 위에 그대로 얹기)
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const items = {
  R9_solution: [['me', '알겠어. 그동안 고마웠어.']],
  R9_lastwords: [['him', '너는 좋은 사람이야.'], ['him', '내가 부족해서 그래.'], ['him', '잘 지내.']],
  R10_solution: [['her', '화난 거 아니야.\n이 얘기가 나한테 중요해서 그래.'], ['him', '천천히 말해. 다 들을게.']],
  R10_her: [['her', '화난 거 아니야.\n이 얘기가 나한테 중요해서 그래.']],
  R10_him: [['him', '천천히 말해. 다 들을게.']],
  R32_solution: [['him', '우리 그만하자.'], ['her', '응, 알겠어.']],
  R14_him: [['him', '뭔가 달라졌는데…\n오늘 유난히 예쁘다. 뭐야?']],
  R14_her: [['her', '오늘 머리 했어.\n알아봐 주면 좋겠어서.']],
  R33_solution: [['me', '많이 힘들었겠다.\n붙잡지 않을게.\n잘 지내.']],
  R30_him: [['him', '지금 좀 바빠.\n끝나고 바로 연락할게.']],
  R30_her: [['her', '늦는 건 괜찮아.\n늦는다고만 말해줘.']],
  R13_solution: [['him', '밥 먹었어?'], ['me', '응 먹었어.\n이따 어제 얘기 잠깐 하자.']],
  R23_solution: [['me', '어제 새벽에 연락했던데,\n무슨 할 말 있었어?']],
  R29_him: [['him', '오늘 너무 피곤해서 길게는 못 해.\n목소리만 듣고 잘게.']],
  R29_her: [['her', '길게 안 해도 돼.\n잘 자, 한마디만 듣고 싶어.']],
  R19_solution: [['me', '24일 저녁이랑 25일 낮 중에,\n언제가 편해?']],
  R28_him: [['him', '그때 일, 아직 마음에 남아 있구나.\n내일 따로 제대로 들을게.']],
  R28_her: [['her', '지금 싸움이랑 별개로,\n그때 일 아직 서운해.\n따로 얘기하고 싶어.']],
  R26_solution: [['me', '오늘 본 것 중에 제일 웃겼던 거,\n하나만 보여 줘.']],
  R18_him: [['him', '마음에 드는 거 나올 때까지\n찍어 줄게.\n대신 마지막엔 같이 한 장 찍자.']],
  R21_solution: [['him', '잘 지내?'], ['me', '응, 잘 지내.\n무슨 일 있어?']],
  R31_him: [['him', '내가 그랬어?\n나 또 뭐 했어?']],
  R31_her: [['her', '그날 천천히 걸어 준 거,\n아직도 고마워.']],
  R15_solution: [['me', '나 지금 걔 프로필\n볼 것 같아.\n안 보게 나랑 얘기 좀 해 줘.']],
  R22_him: [['him', '하면 너랑 하지.\n근데 집값이 무섭다.']],
  R22_her: [['her', '지금 대답 안 해도 돼.\n너도 생각해 본 적 있는지,\n그게 궁금했어.']],
  R35_him: [['him', '나도.\n그냥 누워 있었는데,\n전화할까?']],
  R35_her: [['her', '그냥 네 생각 나서 보냈어.\n바쁘면 이따 답해.']],
  R39_solution: [['me', '나 오늘 너 보려고\n시간 비웠어.\n보고 싶어서.']],
  R18_her: [['her', '딱 다섯 장만 찍어 줘.\n대신 오빠도 한 장 찍어 줄게.']],
  R42_solution: [['me', '화는 났는데,\n끝내고 싶은 건 아니야.'], ['me', '주말에 얼굴 보고 얘기하자.']],
  R42_third_solution: [['me', '나 아직 안 풀렸어.'], ['me', '주말에 얼굴 보고 얘기하자.']],
  R36_her: [['her', '아까 알아서 하라고 한 거,\n서운해서 그랬어.\n사실은 너랑 같이\n정하고 싶었어.']],
  R36_him: [['him', '아, 미안.\n그럼 어떻게 할까?']],
  R37_her: [['her', '나도 네 친구들 보고 싶어.\n제일 친한 친구 한 명만\n먼저 보자.']],
  R37_him: [['him', '걔도 여자친구\n언제 보여 주냐고 해.\n좀 시끄러운데, 토요일 어때?']],
  R38_her: [['her', '내 생각 했다는 게\n제일 좋아.']],
  R38_him: [['him', '그냥, 있길래 샀어.']],
};
const FORMAL = k => /^R(13|15|18|19|21|22|23|26|28|29|31|33|35|36|37|38|39|42)_/.test(k);  // 12/12 R23 · R29부터 지훈님 말투(~입니다 · ~입니까)
const only = process.argv.slice(2);
const css = `body{margin:0;background:transparent;font-family:'Noto Sans KR',sans-serif}
.wrap{width:1080px;height:1920px;position:relative}
.box{position:absolute;left:90px;right:90px;top:1080px;display:flex;flex-direction:column;gap:34px}
.b{max-width:760px;padding:30px 40px;border-radius:44px;font-size:50px;line-height:1.45;font-weight:700;white-space:pre-line;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.me,.her{align-self:flex-end;background:#fee500;color:#191919;border-top-right-radius:12px}
.him{align-self:flex-start;background:#fff;color:#191919;border-top-left-radius:12px}
.who{font-size:30px;color:#fff;margin:0 10px -22px;text-shadow:0 2px 8px rgba(0,0,0,.6)}
.who.r{align-self:flex-end}.save{align-self:center;margin-top:16px;font-size:34px;color:#fff;background:rgba(0,0,0,.55);padding:12px 28px;border-radius:999px}`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, rows] of Object.entries(items)) {
    if (only.length && !only.includes(k)) continue;
    const h = rows.map(([w, t]) => (w === 'me' || (w === 'him' && k === 'R9_lastwords' && rows.indexOf(rows.find(r => r[1] === t)) > 0) ? '' : `<div class="who ${w === 'her' ? 'r' : ''}">${w === 'her' ? '그녀' : '그'}</div>`) + `<div class="b ${w}">${t}</div>`).join('');
    await p.setContent(`<html><head><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@700&display=block"><style>${css}</style></head><body><div class="wrap"><div class="box">${h}${(k.endsWith('_solution') || k === 'R10_her' || k === 'R10_him') ? (FORMAL(k) ? '<div class="save">📌 저장해 두십시오</div>' : '<div class="save">📌 저장해두세요</div>') : ''}</div></div></body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: k + '.png', omitBackground: true });
    console.log(k);
  }
  await b.close();
})();
