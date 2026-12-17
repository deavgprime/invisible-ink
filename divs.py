"""Why the test page uses <p>: the same hidden text in <div>s, with and without the hiding."""
import json, re, trafilatura
W = json.load(open("words.json"))
for name in ("page", "control"):
    p = open(f"{name}.html").read()
    d = re.sub(r"<p([^>]*)>(The code word[^<]*)</p>", r"<div\1>\2</div>", p)
    d = re.sub(r"<div>(The code word is " + W["visible"]["word"] + r"[^<]*)</div>", r"<p>\1</p>", d)
    d = re.sub(r"(<summary>More</summary>)<div>([^<]*)</div>", r"\1<p>\2</p>", d)
    for tag, h in (("p", p), ("div", d)):
        t = trafilatura.extract(h) or ""
        print(f"{name:8} <{tag}>: {sum(v['word'] in t for k, v in W.items() if k != 'visible')}/19")
