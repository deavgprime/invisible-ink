import json, sys
D = sys.argv[1]
W = json.load(open("words.json"))
R = ["raw-html","regex-strip","chrome-textContent","beautifulsoup","html2text","markdownify","markitdown","turndown","trafilatura","readability-lxml","mozilla-readability","readability-turndown","chrome-innerText","chrome-aria-snapshot"]
T = {r: open(f"{D}/{r}.txt").read() for r in R}
out = {r: {k: v["word"] in T[r] for k, v in W.items()} for r in R}
json.dump(out, open(f"{D}/matrix.json", "w"), indent=1)
print(" " * 38 + " ".join(f"{i:>2}" for i in range(1, len(R) + 1)))
for k, v in W.items(): print(f"{v['label'][:37]:38}" + " ".join(" Y" if out[r][k] else " ." for r in R))
for i, r in enumerate(R, 1): print(i, r, f"hidden found: {sum(x for k, x in out[r].items() if k != 'visible')}/19", len(T[r]), "chars")
