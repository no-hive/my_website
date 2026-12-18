"""Generate the static related-article footer from Blog's existing card markup."""
from datetime import datetime
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
BLOG = ROOT / "blog"
START = "<!-- related-articles:start -->"
END = "<!-- related-articles:end -->"
MARKED = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
CARD_CSS = '<link rel="stylesheet" href="../../components/content-card/style.css">'
FOOTER_CSS = '<link rel="stylesheet" href="../../components/article-related/style.css">'


def sort_key(card):
    label = re.search(r'<span class="project-year">\s*(.*?)\s*</span>', card, re.S)
    try:
        return datetime.strptime(label.group(1), "%d-%m-%Y")
    except (AttributeError, ValueError):
        return datetime.min  # Drafts last; stable ordering for ties.


def slug(card):
    href = re.search(r'<a\b[^>]*\bhref="([^"]+)"', card).group(1)
    path = urlsplit(href).path
    return path.removeprefix("blog/").removesuffix("/").removesuffix("/index.html")


def relative_card(card):
    # Blog uses <base href="../">; article pages live one level deeper.
    # Keep all local URLs relative to the IPFS/site root.
    return re.sub(r'\b(href|src)="((?:blog|images)/[^"]+)"',
                  lambda m: f'{m[1]}="../../{m[2]}"', card)


def footer(cards, current):
    others = [relative_card(card) for card in cards if slug(card) != current]
    if not others:
        return START + "\n" + END
    markup = "\n      ".join(others)
    return f'''{START}
<footer class="related-articles" aria-labelledby="related-articles-title">
  <div class="related-articles-inner">
    <h2 id="related-articles-title">More articles</h2>
    <div class="projects">
      {markup}
    </div>
    <a class="related-articles-all" href="../">&lt; Blog</a>
  </div>
</footer>
{END}'''


def with_styles(html):
    typography = '<link rel="stylesheet" href="../../components/typography/style.css">'
    if CARD_CSS not in html:
        if typography not in html:
            raise ValueError("Missing shared typography stylesheet")
        html = html.replace(typography, CARD_CSS + "\n" + typography, 1)
    if FOOTER_CSS not in html:
        html = html.replace("</head>", FOOTER_CSS + "\n</head>", 1)
    return html


def sync():
    listing = (BLOG / "index.html").read_text(encoding="utf-8")
    section = re.search(r'<section\b[^>]*id="page-articles"[^>]*>(.*?)</section>', listing, re.S)
    if section is None:
        raise ValueError("Blog card section not found")
    cards = re.findall(r'<a\b[^>]*class="project-card"[^>]*>.*?</a>', section[1], re.S)
    cards.sort(key=sort_key, reverse=True)
    if not cards or len({slug(card) for card in cards}) != len(cards):
        raise ValueError("Missing or duplicate Blog cards")
    for card in cards:
        current = slug(card)
        if not (BLOG / current / "index.html").is_file():
            raise ValueError(f"Card points to a missing article: {current}")
    for page in sorted(BLOG.glob("*/index.html")):
        html = page.read_text(encoding="utf-8")
        if 'class="article-page"' not in html:
            continue  # Redirects and unrelated pages.
        updated = with_styles(html)
        block = footer(cards, page.parent.name)
        if MARKED.search(updated):
            updated = MARKED.sub(lambda _: block, updated, count=1)
        elif "</article></main>" in updated:
            updated = updated.replace("</article></main>", "</article></main>\n" + block + "\n", 1)
        else:
            raise ValueError(f"Missing article footer insertion point: {page}")
        if updated != html:
            page.write_text(updated, encoding="utf-8")
            print(f"Updated {page.relative_to(ROOT)}")


if __name__ == "__main__":
    sync()
