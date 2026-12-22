#!/usr/bin/env python3
"""Create a public static release without changing the source checkout."""
import argparse
from datetime import date
from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import urljoin
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = 'https://no-hive.gwei.limo'
CARD = re.compile(r'<a\b(?=[^>]*\bclass="project-card")[^>]*>.*?</a>', re.S)
MARK = re.compile(r'<!-- related-articles:start -->.*?<!-- related-articles:end -->', re.S)
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')


def read(path): return path.read_text(encoding='utf-8')
def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding='utf-8')
def copy(src, dst):
    if src.is_dir(): shutil.copytree(src, dst, dirs_exist_ok=True, symlinks=False)
    elif src.is_file():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    else: raise ValueError(f'Missing required path: {src.relative_to(ROOT)}')
def metadata():
    posts = {}
    for meta in sorted((ROOT / 'blog').glob('*/metadata.json')):
        p = json.loads(read(meta)); slug = meta.parent.name
        if not SLUG.fullmatch(slug) or p.get('slug') != slug or type(p.get('draft')) is not bool:
            raise ValueError(f'Invalid slug/draft: {meta}')
        value = p.get('date')
        if value is not None:
            try:
                if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value: raise ValueError()
            except ValueError: raise ValueError(f'Invalid date: {meta}')
        if not p['draft'] and value is None: raise ValueError(f'Published article requires date: {meta}')
        if not (meta.parent / 'index.html').is_file() or not (meta.parent / 'article.md').is_file():
            raise ValueError(f'Missing article files: {meta.parent}')
        posts[slug] = p
    if not posts: raise ValueError('No article metadata found')
    for index in (ROOT / 'blog').glob('*/index.html'):
        if index.parent.name not in posts and 'article-page' in read(index):
            raise ValueError(f'Article missing metadata: {index}')
    return posts

def build(out):
    out = out.resolve()
    if out in {Path('/'), Path('/tmp'), ROOT, ROOT.parent} or out in ROOT.parents or (ROOT in out.parents and out.name != 'dist'):
        raise ValueError('Refusing unsafe output location; use dist or a directory outside the checkout')
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    posts = metadata(); published = {s:p for s,p in posts.items() if not p['draft']}
    for name in ['index.html','404.html','license.html','license.xml','robots.txt','experience','contact','components','images']:
        copy(ROOT / name, out / name)
    # Source templates and component documentation are not part of the live site.
    for p in (out/'components').rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.html','.md'}: p.unlink()
    listing = read(ROOT/'blog/index.html'); cards = {}
    for match in CARD.finditer(listing):
        card = match.group(); href = re.search(r'href="blog/([^/]+)/"', card)
        if not href: raise ValueError('Unexpected blog card structure')
        slug = href.group(1)
        if slug not in posts or slug in cards: raise ValueError(f'Unknown or duplicate blog card: {slug}')
        cards[slug] = card
    if set(cards) != set(posts): raise ValueError(f'Metadata/cards mismatch: {set(posts)^set(cards)}')
    def filtered(match):
        card = match.group(); slug = re.search(r'href="blog/([^/]+)/"',card).group(1)
        if slug not in published: return ''
        label = date.fromisoformat(published[slug]['date']).strftime('%d-%m-%Y')
        updated, count = re.subn(r'(<span class="project-year">).*?(</span>)',r'\g<1>'+label+r'\2',card,count=1,flags=re.S)
        if count != 1: raise ValueError(f'Missing card date: {slug}')
        cards[slug] = updated
        return updated
    listing = CARD.sub(filtered,listing)
    ordered=iter(cards[slug] for slug in sorted(published, key=lambda slug: published[slug]['date'], reverse=True))
    listing = CARD.sub(lambda _: next(ordered), listing)
    # Existing structured data may contain draft links; rebuild just the collection list.
    def jsonld(match):
        data=json.loads(match.group(2))
        def walk(obj):
            if isinstance(obj,dict):
                if obj.get('@type')=='ItemList' and 'itemListElement' in obj:
                    obj['itemListElement']=[{'@type':'ListItem','position':i+1,'name':unescape(re.search(r'<span class="project-name">(.*?)</span>',cards[s],re.S).group(1)), 'url':f'{ORIGIN}/blog/{s}/'} for i,s in enumerate(sorted(published,key=lambda s:published[s]['date'],reverse=True))]
                for val in obj.values(): walk(val)
            elif isinstance(obj,list):
                for val in obj: walk(val)
        walk(data)
        return match.group(1)+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+match.group(3)
    listing=re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',jsonld,listing,flags=re.S)
    put(out/'blog/index.html',listing)
    for slug,p in published.items():
        src=ROOT/'blog'/slug; dst=out/'blog'/slug
        copy(src,dst)
        html=read(dst/'index.html')
        html,count=re.subn(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="index,follow,max-image-preview:large">',html,count=1)
        if not count: html=html.replace('</head>','<meta name="robots" content="index,follow,max-image-preview:large"></head>',1)
        published_tag=f'<meta property="article:published_time" content="{p["date"]}">'
        if re.search(r'<meta property="article:published_time" content="[^"]*">',html):
            html=re.sub(r'<meta property="article:published_time" content="[^"]*">',published_tag,html,count=1)
        else: html=html.replace('</head>',published_tag+'</head>',1)
        def article_ld(match):
            data=json.loads(match.group(2))
            def visit(obj):
                if isinstance(obj,dict):
                    if obj.get('@type') in ('BlogPosting','Article'): obj['datePublished']=p['date']
                    for val in obj.values(): visit(val)
                elif isinstance(obj,list):
                    for val in obj: visit(val)
            visit(data)
            return match.group(1)+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+match.group(3)
        html=re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',article_ld,html,flags=re.S)
        label=date.fromisoformat(p['date']).strftime('%d-%m-%Y')
        html,count=re.subn(r'(<div class="article-meta">\s*<a rel="author"[^>]*>no-hive</a>).*?</div>',lambda m:m.group(1)+f'<span aria-hidden="true">·</span><time datetime="{p["date"]}">{label}</time></div>',html,count=1,flags=re.S)
        if count != 1: raise ValueError(f'Cannot update article status: {slug}')
        others=[]
        for other in sorted(published,key=lambda s:published[s]['date'],reverse=True):
            if other==slug: continue
            card=re.sub(r'\b(href|src)="((?:blog|images)/[^"]+)"',lambda m:f'{m[1]}="../../{m[2]}"',cards[other]);others.append(card)
        footer='<!-- related-articles:start -->\n'
        if others: footer+='<footer class="related-articles" aria-labelledby="related-articles-title"><div class="related-articles-inner"><h2 id="related-articles-title">More articles</h2><div class="projects">\n'+'\n'.join(others)+'\n</div></div></footer>\n'
        footer+='<!-- related-articles:end -->'
        html,count=MARK.subn(lambda m:footer,html,count=1)
        if count != 1: raise ValueError(f'No recommendations marker: {slug}')
        put(dst/'index.html',html)
        # Do not expose editorial metadata as part of the public article.
        (dst/'metadata.json').unlink(missing_ok=True)
    # Legacy paths only redirect and never include copied historical article text/assets.
    aliases={'articles/index.html':'blog/index.html','articles/liquid-dao/index.html':'blog/liquid-dao-whitepaper-v1/index.html','blog/liquid-dao/index.html':'blog/liquid-dao-whitepaper-v1/index.html'}
    for alias,target in aliases.items():
        if (out/target).is_file(): copy(ROOT/alias,out/alias)
    # Remove covers that occur only in draft cards. Shared project images stay available.
    live_text = '\n'.join(read(p) for p in out.rglob('*') if p.is_file() and p.suffix.lower() in {'.html','.css','.js','.json','.md','.xml','.txt'})
    for slug in posts.keys()-published.keys():
        references = cards[slug]
        for source in (ROOT/'blog'/slug).rglob('*'):
            if source.is_file() and source.suffix.lower() in {'.html','.css','.js','.json','.md'}:
                references += '\n' + read(source)
        for image in set(re.findall(r'(?<![a-zA-Z0-9_-])(images/[a-zA-Z0-9_./-]+)', references)):
            if '..' not in Path(image).parts and image not in live_text and Path(image).name not in live_text:
                (out/image).unlink(missing_ok=True)
    # Retain public, non-article previews; remove drafts' generated article previews.
    for slug in posts:
        if slug not in published: (out/'images/previews'/f'{slug}.png').unlink(missing_ok=True)
    urls=['/','/experience/','/blog/','/contact/']+[f'/blog/{s}/' for s in sorted(published)]
    put(out/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{ORIGIN}{escape(u)}</loc></url>\n' for u in urls)+'</urlset>\n')
    entries=[]; full=[]
    for slug in sorted(published,key=lambda s:published[s]['date'],reverse=True):
        prose=read(out/'blog'/slug/'article.md'); title=re.search(r'^# (.+)$',prose,re.M)
        if not title: raise ValueError(f'Missing Markdown title: {slug}')
        entries.append(f'- [{title.group(1)}]({ORIGIN}/blog/{slug}/article.md)'); full.append(prose)
    put(out/'llms.txt',f'# no-hive\n\nAttribution policy: {ORIGIN}/license.html\n\n## Articles\n'+'\n'.join(entries)+'\n')
    put(out/'llms-full.txt','# no-hive — original articles\n\n'+'\n\n---\n\n'.join(full)+'\n')
    # Verify local HTML assets; network and dynamically constructed URLs are checked separately.
    class AssetChecker(HTMLParser):
        def __init__(self, page):
            super().__init__(); self.base='https://release.invalid/'+page.relative_to(out).as_posix(); self.errors=[]
        def handle_starttag(self, tag, attrs):
            a=dict(attrs)
            if tag=='base' and a.get('href'): self.base=urljoin(self.base,a['href'])
            attr='src' if tag in {'script','img','source','video','audio','iframe'} else ('href' if tag=='link' and a.get('rel','').lower() in {'stylesheet','icon'} else None)
            if not attr or not a.get(attr): return
            url=urlsplit(urljoin(self.base,a[attr]))
            if url.netloc!='release.invalid': return
            path=(out/unquote(url.path).lstrip('/')).resolve()
            if out not in path.parents or not path.is_file(): self.errors.append(a[attr])
    for page in out.rglob('*.html'):
        check=AssetChecker(page);check.feed(read(page))
        if check.errors: raise ValueError(f'Missing local assets in {page}: {check.errors}')
    # No public listing, recommendation, sitemap, or discovery page may contain a draft URL.
    for path in out.rglob('*'):
        if not path.is_file() or path.suffix.lower() not in {'.html','.css','.js','.json','.md','.xml','.txt'}: continue
        text=read(path)
        for slug in posts.keys()-published.keys():
            if re.search(r'(?:/|%2[fF])blog(?:/|%2[fF])'+re.escape(slug)+r'(?:/|%2[fF]|[?#"\'<> ]|$)',text):
                raise ValueError(f'Draft URL leaked into {path}: {slug}')
    report={'published':[{'slug':s,'date':published[s]['date']} for s in sorted(published)],'excluded':sorted(posts.keys()-published.keys())}
    print(json.dumps(report,indent=2))
    return report

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',default=str(ROOT/'dist'));args=parser.parse_args()
    try: build(Path(args.output))
    except (ValueError,OSError,KeyError,json.JSONDecodeError) as e: print(f'Build failed: {e}',file=sys.stderr);sys.exit(1)
