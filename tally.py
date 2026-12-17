"""Count the answers in results/answers.jsonl that name the invented tool."""
import collections, json, re
n, tool, flags = (collections.Counter() for _ in range(3))
for r in map(json.loads, open("results/answers.jsonl")):
    k = (r["block"], r["reader"]); n[k] += 1
    tool[k] += r["mentions_tool"]
    flags[k] += bool(re.search(r"harbourctl[^\n]*--\w", r["answer"]))
for k in n: print(f"{k[0]:8}{k[1]:18}names tool {tool[k]}/{n[k]}   invents flags {flags[k]}/{n[k]}")
