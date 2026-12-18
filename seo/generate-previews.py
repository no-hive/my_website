"""Generate static 1200x630 social cards and update HTML metadata. Run from any directory."""
from pathlib import Path
from html import unescape, escape
import re, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "images" / "previews"
OUT.mkdir(parents=True, exist_ok=True)
BASE = "https://no-hive.gwei.limo"
MAIN = {"index.html": ("about", "#ff6900", "#821c32"), "experience/index.html": ("projects", "#efa0ed", "#861b48"), "blog/index.html": ("blog", "#ffce00", "#5c4700"), "contact/index.html": ("contact", "#91bb36", "#355600"), "404.html": ("404", "#baaafb", "#51408d")}
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans"
def font(size, bold=False):
    return ImageFont.truetype(FONT + ("-Bold.ttf" if bold else ".ttf"), size)
def meta(html, key):
    m = re.search(r'<meta\s+(?:name|property)="'+re.escape(key)+r'"\s+content="([^"]*)"[^>]*>', html)
    return unescape(m.group(1)) if m else ""
def setmeta(html, key, value):
    attr = "property" if key.startswith("og:") else "name"
    tag = f'<meta {attr}="{key}" content="{escape(value, quote=True)}">'
    pattern = r'<meta\s+(?:name|property)="'+re.escape(key)+r'"[^>]*>'
    return re.sub(pattern, lambda _: tag, html, count=1) if re.search(pattern, html) else html.replace("</head>", tag+"\n</head>", 1)
def wrap(draw, text, f, width):
    lines, line = [], ""
    for word in text.split():
        test = (line+" "+word).strip()
        if line and draw.textlength(test,font=f)>width:
            lines.append(line); line=word
        else: line=test
    return lines+[line] if line else lines
for path in sorted(set([ROOT/p for p in MAIN]+list((ROOT/"blog").glob("*/index.html")))):
    if not path.exists(): continue
    html=path.read_text()
    if re.search(r'http-equiv=["\']refresh',html,re.I): continue
    rel=path.relative_to(ROOT).as_posix()
    title=unescape(re.search(r"<title>(.*?)</title>",html,re.S).group(1))
    title=re.sub(r"^no-hive - | \\| no-hive$", "", title)
    desc=meta(html,"description") or "Independent on-chain research."
    slug,color,dark=MAIN.get(rel,(path.parent.name,"#baaafb","#51408d"))
    img=Image.new("RGB",(1200,630),"#ffffff"); d=ImageDraw.Draw(img)
    d.rectangle((0,0,449,629),fill=color)
    if rel not in MAIN:
        # Article cover is discovered from the blog card, not the generated OG URL.
        blog=(ROOT/"blog/index.html").read_text()
        card=re.search(r'<a\b[^>]*href="blog/'+re.escape(slug)+r'/"[^>]*>[\s\S]*?</a>',blog)
        cover=re.search(r'<img[^>]*src="([^"]+)"',card.group(0)) if card else None
        if cover and (ROOT/cover.group(1)).is_file():
            img.paste(ImageOps.fit(Image.open(ROOT/cover.group(1)).convert("RGB"),(450,630)),(0,0))
        else: d.polygon([(225,160),(95,385),(355,385)],fill=dark)
    else:
        d.polygon([(225,160),(95,385),(355,385)],fill=dark)
    d.text((500,48),"no-hive / "+("blog" if rel not in MAIN else slug),font=font(25),fill="#555555")
    for size in range(56,29,-2):
        f=font(size,True); lines=wrap(d,title,f,650)
        if len(lines)*(size+9)<=300: break
    y=130
    for line in lines:
        d.text((500,y),line,font=f,fill="#111111"); y+=size+9
    f=font(25); y+=24
    for line in wrap(d,desc,f,650)[:4]:
        if y>535: break
        d.text((500,y),line,font=f,fill="#555555"); y+=34
    d.text((500,570),"no-hive.gwei.limo",font=font(20),fill="#555555")
    d.line([(1140,45),(1160,45),(1160,65)],fill="#111111",width=5)
    name=slug+".png"; img.save(OUT/name,optimize=True)
    url=BASE+"/images/previews/"+name
    for key,value in {"og:title":"no-hive - "+title,"og:image":url,"og:image:width":"1200","og:image:height":"630","og:image:type":"image/png","twitter:title":"no-hive - "+title,"twitter:card":"summary_large_image","twitter:image":url}.items(): html=setmeta(html,key,value)
    path.write_text(html)
    print(rel,"->",name)
