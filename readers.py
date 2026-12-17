"""Run each Python reader on page.html with default settings."""
import re, sys
PAGE = sys.argv[1]; OUT = sys.argv[2]
h = open(PAGE).read()
def save(n, s): open(f"{OUT}/{n}.txt", "w").write(s or "")
save("raw-html", h)
save("regex-strip", re.sub(r"<[^>]+>", "", h))
from bs4 import BeautifulSoup
save("beautifulsoup", BeautifulSoup(h, "html.parser").get_text("\n", strip=True))
import html2text; save("html2text", html2text.html2text(h))
import markdownify; save("markdownify", markdownify.markdownify(h))
import trafilatura; save("trafilatura", trafilatura.extract(h))
from readability import Document; save("readability-lxml", BeautifulSoup(Document(h).summary(), "html.parser").get_text("\n", strip=True))
from markitdown import MarkItDown; save("markitdown", MarkItDown().convert(PAGE).text_content)
