const fs = require('fs'), { JSDOM } = require('jsdom'), { Readability } = require('@mozilla/readability'), T = require('turndown');
const h = fs.readFileSync(process.argv[2], 'utf8'), save = (n, s) => fs.writeFileSync(`${process.argv[3]}/${n}.txt`, s || '');
save('turndown', new T().turndown(h));
const a = new Readability(new JSDOM(h).window.document).parse();
save('mozilla-readability', a && a.textContent);
save('readability-turndown', a && new T().turndown(a.content));
