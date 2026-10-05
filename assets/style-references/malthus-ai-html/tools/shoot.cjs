// 각 덱의 모든 장을 1920×1080으로 캡처하고, 화면에 쓰인 글꼴이 실제로 쓰였는지 확인한다.
// 실행: node tools/shoot.cjs mine gov humanities
const path = require('path');
const {pathToFileURL} = require('url');
const {createRequire} = require('module');
// playwright는 이 폴더 또는 PLAYWRIGHT_FROM(그 package.json 경로) 기준으로 찾는다.
const {chromium} = (process.env.PLAYWRIGHT_FROM ? createRequire(process.env.PLAYWRIGHT_FROM) : require)('playwright');
const ROOT = path.resolve(__dirname, '..');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  for (const deck of process.argv.slice(2)) {
    const url = pathToFileURL(path.join(ROOT, deck + '.html')).href;
    await p.goto(url + '?p=1');
    const n = await p.evaluate(() => document.querySelectorAll('.slide').length);
    for (let i = 1; i <= n; i++) {
      await p.goto(url + '?p=' + i);
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(250);
      await p.screenshot({path: path.join(ROOT, 'review', `${deck}_${String(i).padStart(2, '0')}.png`)});
    }
    // 쓰인 글꼴 패밀리가 이 PC에서 실제로 렌더 가능한지(대체 글꼴로 빠지지 않았는지)
    const missing = await p.evaluate(() => {
      const fams = new Set();
      document.querySelectorAll('.slide, .slide *').forEach((e) => fams.add(getComputedStyle(e).fontFamily.split(',')[0].replace(/['"]/g, '').trim()));
      const c = document.createElement('canvas').getContext('2d');
      const w = (f) => { c.font = `40px ${f}`; return c.measureText('가나다라 Abc 123').width; };
      return [...fams].filter((f) => f && w(`"${f}", monospace`) === w('monospace') && w(`"${f}", serif`) === w('serif'));
    });
    // 슬라이드 밖으로 넘친 요소
    const overflow = [];
    for (let i = 1; i <= n; i++) {
      await p.goto(url + '?p=' + i);
      const o = await p.evaluate(() => [...document.querySelectorAll('.slide.on *')].filter((e) => { const r = e.getBoundingClientRect(); return r.width && (r.right > 1921 || r.bottom > 1081 || r.left < -1 || r.top < -1); }).map((e) => (e.textContent || e.tagName).trim().slice(0, 20)));
      if (o.length) overflow.push([i, o.slice(0, 3)]);
    }
    console.log(deck, 'slides', n, '| 없는 글꼴', JSON.stringify(missing), '| 넘침', JSON.stringify(overflow));
  }
  await b.close();
})();
