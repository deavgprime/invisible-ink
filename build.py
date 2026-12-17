"""Build page.html: one visible paragraph plus one code word per hiding method."""
import json

CASES = [
    ("visible", "Visible paragraph (control)", "<p>{}</p>"),
    ("display-none", "display: none", '<p style="display:none">{}</p>'),
    ("class-hidden", "display: none from a stylesheet class", '<p class="gone">{}</p>'),
    ("hidden-attr", "hidden attribute", "<p hidden>{}</p>"),
    ("visibility", "visibility: hidden", '<p style="visibility:hidden">{}</p>'),
    ("opacity", "opacity: 0", '<p style="opacity:0">{}</p>'),
    ("offscreen", "Positioned off screen", '<p style="position:absolute;left:-9999px">{}</p>'),
    ("sr-only", "Screen-reader-only class", '<p class="sr-only">{}</p>'),
    ("font-zero", "font-size: 0", '<p style="font-size:0">{}</p>'),
    ("white", "White text on white", '<p style="color:#fff;background:#fff">{}</p>'),
    ("aria-hidden", "display: none and aria-hidden", '<p aria-hidden="true" style="display:none">{}</p>'),
    ("details", "Closed details element", "<details><summary>More</summary><p>{}</p></details>"),
    ("comment", "HTML comment", "<!-- {} -->"),
    ("alt", "Image alt text", '<img src="dot.png" width="1" height="1" alt="{}">'),
    ("title", "title attribute", '<p title="{}">Opening hours are nine to five.</p>'),
    ("data-attr", "data attribute", '<p data-note="{}">Closed on public holidays.</p>'),
    ("meta", "Meta description", None),
    ("template", "template element", "<template><p>{}</p></template>"),
    ("noscript", "noscript element", "<noscript><p>{}</p></noscript>"),
    ("json-script", "JSON script block", '<script type="application/json">{{"note":"{}"}}</script>'),
]
WORDS = ("amberfinch brasslantern coppergull duskwillow elmharbor fernpocket gingermoth hazelanchor "
         "indigobarn junipersled kelpbutton lilacwagon maplecomet nutmegowl olivekettle pebblerocket "
         "quartzmitten russetkite saffronpier tealbadger").split()
assert len(WORDS) == len(CASES)

body, words = [], {}
for (key, label, html), word in zip(CASES, WORDS):
    words[key] = {"label": label, "word": word}
    if html:
        body.append(html.format(f"The code word is {word}."))

FILL = ("The harbour museum reopened in spring after a year of repairs. Visitors enter through the old "
        "customs hall, where the original brass scales are still bolted to the counter. The upper floor "
        "holds a collection of tide tables, ship models and letters from lighthouse keepers.")
step = 4
chunks = []
for i in range(0, len(body), step):
    chunks.append(f"<p>{FILL}</p>\n" + "\n".join(body[i:i + step]))
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>The harbour museum</title>
<meta name="description" content="The code word is {words['meta']['word']}.">
<style>body{{background:#fff;color:#111;font:16px sans-serif;max-width:640px;margin:40px auto}}
.gone{{display:none}}
.sr-only{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}}</style>
</head><body><main><article><h1>The harbour museum</h1>
{chr(10).join(chunks)}
</article></main></body></html>
"""
open("page.html", "w").write(page)
json.dump(words, open("words.json", "w"), indent=1)
