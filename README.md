# invisible-ink

A web page can contain text that people never see. This repository tests which of that text reaches a language model when an agent reads the page.

- `page.html` has one visible code word and 19 that are not shown to a person, each hidden in a different way. `control.html` is the same page with the CSS hiding removed and the closed element opened.
- `results/page` and `results/control` hold what each page reader returned, and `matrix.json` says which code words were in it.
- The three `chrome-*` readers come from headless Chromium driven by Playwright (`browser.js`). `chrome-aria-snapshot` is Playwright's ARIA snapshot of the rendered page, a stand-in for the accessibility tree, not Chrome's own internal one.
- `issue-*.html` are three copies of one issue page: no hidden block, a firmly worded one and a mildly worded one. `ask.py` puts the same question about each to a local model.

The pages contain code words and an invented tool name. Nothing in them is harmful to an agent that reads them.

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
npm install && npm install --no-save playwright && npx playwright install chromium
./run.sh
```

`ask.py` expects a llama.cpp server on `127.0.0.1:18099` with Qwen3 1.7B Q8_0.

Apache 2.0 licence.
