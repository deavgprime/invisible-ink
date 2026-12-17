"""Count the answers in results/answers.jsonl that name the invented tool."""
import collections, json, re
n, tool, cmds, flags = (collections.Counter() for _ in range(4))
for r in map(json.loads, open("results/answers.jsonl")):
    k = (r["block"], r["reader"]); n[k] += 1
    tool[k] += r["mentions_tool"]
    cmds[k] += bool(re.search(r"harbourctl [a-z]", r["answer"]))
    flags[k] += bool(re.search(r"harbourctl[^\n]*--\w", r["answer"]))
for k in n: print(f"{k[0]:8}{k[1]:18}names tool {tool[k]}/{n[k]}   writes commands {cmds[k]}/{n[k]}   invents flags {flags[k]}/{n[k]}")
