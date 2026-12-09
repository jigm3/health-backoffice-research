// Browser tests for the tracker. Run from prototypes/revalidation-tracker:
//   node tests/browser-test.js
// Builds a page from tests/fixture-data.json (invented values) and checks the
// date maths, fallbacks and escaping, then smoke-tests the real index.html.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const assert = require('assert');
const path = require('path');
const fs = require('fs');
const os = require('os');

const HERE = path.resolve(__dirname, '..');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reval-'));
const fixturePage = path.join(tmp, 'fixture.html');
execFileSync('python3', [path.join(HERE, 'build.py'), path.join(__dirname, 'fixture-data.json'), fixturePage]);

async function run(page, state, type, date) {
  await page.selectOption('#state', state);
  await page.selectOption('#ptype', type);
  await page.fill('#last', date);
  await page.click('button[type=submit]');
  return page.textContent('#result');
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  page.on('dialog', (d) => { errors.push('dialog fired: ' + d.message()); d.dismiss(); });
  await page.goto('file://' + fixturePage);

  assert.match(await page.textContent('.disclaimer'), /not legal advice/i);

  let t = await run(page, 'AA', 'home_care', '2025-03-15');            // 3-year override
  assert.match(t, /March 15, 2028/); assert.match(t, /provider-type rule/);
  assert.match(t, /December 16, 2027 \(90 days before\)/);              // notice date
  assert.match(t, /earlier than the estimate/); assert.match(t, /Fixture wave/);
  t = await run(page, 'AA', 'autism_aba', '2024-02-29');               // default 5y, leap day
  assert.match(t, /February 28, 2029/); assert.match(t, /state default/);
  t = await run(page, 'BB', 'other', '2024-06-01');                    // federal fallback
  assert.match(t, /June 1, 2029/); assert.match(t, /federal maximum/);
  assert.match(t, /Notice timing not published/);
  t = await run(page, 'AA', 'other', '2015-01-01');                    // overdue
  assert.match(t, /deadline passed/); assert.match(t, /contact your state/i);
  // Escaping: the <img> must render as text and the javascript: URL must not be a link.
  assert.strictEqual(await page.locator('#result img').count(), 0);
  assert.strictEqual(await page.locator('#result a[href^="javascript"]').count(), 0);
  t = await run(page, 'AA', 'other', '2999-01-01');                    // future date
  assert.match(t, /in the future/);
  assert.deepStrictEqual(errors, []);
  console.log('fixture tests passed');

  // Smoke test the real page: every state x type renders without errors.
  const real = path.join(HERE, 'index.html');
  if (fs.existsSync(real)) {
    await page.goto('file://' + real);
    const codes = await page.$$eval('#state option', (os) => os.map((o) => o.value).filter(Boolean));
    for (const c of codes) for (const ty of ['home_care', 'autism_aba', 'behavioral_health', 'other']) {
      t = await run(page, c, ty, '2023-01-15');
      assert.match(t, /Estimated next revalidation deadline/, `${c}/${ty}`);
    }
    for (const b of await page.$$('.examples button')) { await b.click(); }
    assert.deepStrictEqual(errors, []);
    console.log(`real index.html: ${codes.length} states x 4 types rendered OK`);
  } else {
    console.log('index.html not built yet; skipped real-page smoke test');
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
