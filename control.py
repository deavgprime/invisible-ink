"""Same page with every hiding method removed: what does each reader drop anyway?"""
import re, json, warnings; warnings.filterwarnings("ignore")
h = open("page.html").read()
v = re.sub(r' style="[^"]*"| hidden(?=>)| aria-hidden="true"| class="(gone|sr-only)"', "", h).replace("<details>", "<details open>")
open("control.html", "w").write(v)
