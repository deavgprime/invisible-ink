const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const fs = require('fs'), path = require('path');
(async () => {


  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const p = await b.newPage({ viewport: { width: 900, height: 1100 } });
  await p.goto('file://' + path.resolve(process.argv[2]));
  const w = (n, s) => fs.writeFileSync(`${process.argv[3]}/${n}.txt`, s);
  w('chrome-innerText', await p.evaluate(() => document.body.innerText));
  w('chrome-textContent', await p.evaluate(() => document.body.textContent));
  w('chrome-aria-snapshot', await p.locator('body').ariaSnapshot());
  w('chrome-outerHTML', await p.content());
  await p.screenshot({ path: process.argv[3] + '/screenshot.png', fullPage: true });
  console.log('chromium', b.version()); await b.close();
})();
