#!/usr/bin/env python3
"""Static site builder. Usage: python3 build.py https://USERNAME.github.io/REPO [outdir]"""
import json, sys, os, html, zlib, unicodedata, datetime
from urllib.parse import quote

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://USERNAME.github.io/mmd-creators").rstrip("/")
OUT = sys.argv[2] if len(sys.argv) > 2 else "."
rows = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "creators.json"), encoding="utf-8"))
N = len(rows)
TODAY = datetime.date.today().isoformat()
E = lambda s: html.escape(s, quote=True)

def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()

ICON = "data:image/svg+xml," + quote("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='9' fill='#141126'/><circle cx='16' cy='16' r='7' fill='#5ee0d3'/></svg>")

CSS = """*{box-sizing:border-box}html{color-scheme:light dark}
:root{--bg:#f6f4fb;--fg:#1b1633;--mut:#5a5475;--card:#fff;--line:#cfc7e6;--ac:#0b6e68}
@media(prefers-color-scheme:dark){:root{--bg:#141126;--fg:#f1eefc;--mut:#b4acd0;--card:#1e1a36;--line:#3a3361;--ac:#5ee0d3}}
body{margin:0;background:var(--bg);color:var(--fg);font:1rem/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
a{color:var(--ac);text-underline-offset:.2em}
a:focus-visible,input:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
[hidden]{display:none!important}
.skip{position:absolute;left:.5rem;top:-4rem;background:var(--card);color:var(--fg);padding:.75rem 1rem;border-radius:.5rem;z-index:9}.skip:focus{top:.5rem}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.w{max-width:64rem;margin:0 auto;padding:0 1.25rem}
header .w{display:flex;flex-wrap:wrap;gap:.25rem 1.5rem;align-items:center;justify-content:space-between;padding-top:.75rem;padding-bottom:.75rem}
.logo{display:inline-block;padding:.75rem 0;font-weight:800;font-size:1.125rem;letter-spacing:-.02em;color:var(--fg);text-decoration:none}
nav ul{display:flex;flex-wrap:wrap;gap:.25rem;list-style:none;margin:0;padding:0}
nav a{display:inline-block;padding:.75rem 1rem;border-radius:.5rem;color:var(--fg);font-weight:600;text-decoration:none}
nav a:hover,nav a[aria-current]{background:var(--card);box-shadow:inset 0 0 0 1px var(--line)}
main{padding-bottom:3rem}
h1{font:800 clamp(2.25rem,8vw,4.5rem)/1 "Avenir Next","Segoe UI Variable Display",system-ui,sans-serif;letter-spacing:-.045em;margin:1.75rem 0 1rem;max-width:12ch}
.lead{color:var(--mut);font-size:1.125rem;max-width:38rem;margin:0 0 1.75rem}
input{display:block;width:100%;min-height:3.5rem;padding:.75rem 1.1rem;font:inherit;font-size:1.125rem;color:var(--fg);background:var(--card);border:2px solid var(--line);border-radius:1rem}
input:focus{border-color:var(--ac)}
#status{margin:.75rem 0 1.25rem;color:var(--mut)}
.grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(15.5rem,1fr));gap:.5rem}
.grid a{display:flex;align-items:center;gap:.75rem;min-height:3.5rem;padding:.5rem .75rem;border:1px solid var(--line);border-radius:.75rem;background:var(--card);color:var(--fg);font-weight:600;text-decoration:none;overflow-wrap:anywhere}
.grid a:hover{border-color:var(--ac)}
.b{flex:none;display:grid;place-items:center;width:2.25rem;height:2.25rem;border-radius:50%;background:hsl(var(--h) 55% 26%);color:#fff;font-weight:800}
.prose{max-width:40rem}.prose h1{max-width:none;font-size:clamp(2rem,6vw,3rem)}
.prose h2{font-size:1.5rem;letter-spacing:-.02em;line-height:1.2;margin:2rem 0 .5rem}
.prose li{margin:.25rem 0}
footer{border-top:1px solid var(--line);padding:1rem 0 5rem;color:var(--mut);font-size:.9375rem}
footer p{margin:.75rem 0 0;max-width:40rem}
.jump{position:fixed;right:1rem;bottom:1rem;z-index:5;display:flex;flex-direction:column;gap:.5rem}
.jump button{display:grid;place-items:center;width:3rem;height:3rem;padding:0;border:1px solid var(--line);border-radius:50%;background:var(--card);color:var(--fg);box-shadow:0 2px 8px rgb(0 0 0/.18);cursor:pointer}
.jump button:hover{border-color:var(--ac);color:var(--ac)}
.jump button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
.jump svg{width:1.5rem;height:1.5rem;fill:none;stroke:currentColor;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
"""

JS = r"""(function(){var f=document.getElementById('f'),q=document.getElementById('q'),L=[].slice.call(document.querySelectorAll('#list li')),s=document.getElementById('status'),e=document.getElementById('empty'),T=L.length;
function n(x){return x.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase()}
function run(){var r=q.value.trim(),v=n(r),c=0;L.forEach(function(li){var m=!v||li.dataset.n.indexOf(v)>-1;li.hidden=!m;if(m)c++});
s.textContent=v?c+' of '+T+' channels match':T+' channels';e.hidden=c>0;
var u=new URL(location.href);if(r)u.searchParams.set('q',r);else u.searchParams.delete('q');history.replaceState(null,'',u)}
f.addEventListener('submit',function(x){x.preventDefault()});q.addEventListener('input',run);
var p=new URLSearchParams(location.search).get('q');if(p){q.value=p;run()}
document.addEventListener('keydown',function(x){if(x.key==='/'&&document.activeElement!==q){x.preventDefault();q.focus()}})})();"""

JUMP_HTML = '<div class="jump" id="jump" hidden><button type="button" id="up" aria-label="Scroll to top"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 15l6-6 6 6"/></svg></button><button type="button" id="down" aria-label="Scroll to bottom"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 9l6 6 6-6"/></svg></button></div>'
JUMP_JS = r"""(function(){var j=document.getElementById('jump'),d=document.documentElement;
function chk(){j.hidden=d.scrollHeight<=innerHeight+80}
function go(b){scrollTo({top:b?d.scrollHeight:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
document.getElementById('up').onclick=function(){go(0)};document.getElementById('down').onclick=function(){go(1)};
if(window.ResizeObserver)new ResizeObserver(chk).observe(document.body);else chk()})();"""

NAV = [("", "Home"), ("about.html", "About"), ("sitemap.html", "Sitemap")]

def nav(cur):
    items = "".join(f'<li><a href="{p or "./"}"{" aria-current=\"page\"" if p == cur else ""}>{t}</a></li>' for p, t in NAV)
    return f'<nav aria-label="Main"><ul>{items}</ul></nav>'

def page(path, title, desc, main, noindex=False, ld="", script=""):
    url = f"{BASE}/{path}"
    robots = "noindex" if noindex else "index,follow,max-image-preview:large"
    canon = "" if noindex else f'<link rel="canonical" href="{url}">'
    img = f"{BASE}/og-image.png"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="robots" content="{robots}">
<meta name="theme-color" content="#f6f4fb" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#141126" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{ICON}">{canon}
<meta property="og:type" content="website"><meta property="og:site_name" content="MMD Creators"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="MMD Creators: a searchable directory of MikuMikuDance YouTube channels">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{img}">
{ld}<style>{CSS}</style></head>
<body><a class="skip" href="#main">Skip to content</a>
<header><div class="w"><a class="logo" href="./">MMD Creators</a>{nav(path)}</div></header>
<main id="main" tabindex="-1"><div class="w">{main}</div></main>
<footer><div class="w">{nav(path).replace('aria-label="Main"','aria-label="Footer"').replace(' aria-current="page"','')}<p>Channel names and links belong to their owners. This directory is not affiliated with YouTube or any creator.</p></div></footer>{JUMP_HTML}{script}<script>{JUMP_JS}</script></body></html>
"""

def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
        fh.write(text)

# --- index
li = []
for r in rows:
    ch = next((c for c in r["name"] if c.isalnum()), r["name"][0]).upper()
    h = zlib.crc32(r["id"].encode()) % 360
    li.append(f'<li data-n="{E(norm(r["name"]))}"><a href="{r["url"]}" rel="noopener"><span class="b" style="--h:{h}" aria-hidden="true">{E(ch)}</span>{E(r["name"])}</a></li>')
ld = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "WebSite", "name": "MMD Creators", "url": BASE + "/", "inLanguage": "en",
    "potentialAction": {"@type": "SearchAction", "target": BASE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}
}, separators=(",", ":")) + "</script>"
main = f"""<h1>Find an MMD creator</h1>
<p class="lead">{N} MikuMikuDance channels on YouTube. Type part of a name and the list narrows as you type.</p>
<form id="f" role="search" method="get" action="./"><label class="sr" for="q">Search creators by name</label>
<input id="q" name="q" type="search" placeholder="Search creators" autocomplete="off" enterkeyhint="search"></form>
<p id="status" role="status">{N} channels</p>
<ul class="grid" id="list">
{chr(10).join(li)}
</ul>
<p id="empty" hidden>No channel matches that search. Try a shorter part of the name.</p>"""
write("index.html", page("", f"MMD Creators: Search {N} MikuMikuDance Channels",
    f"A searchable directory of {N} MikuMikuDance (MMD) creators on YouTube. Type a name to filter the list, then open the channel.",
    main, ld=ld, script=f"<script>{JS}</script>"))

# --- about
about = f"""<div class="prose"><h1>About this list</h1>
<p class="lead">MMD Creators is a plain, fast directory of YouTube channels that publish MikuMikuDance animation.</p>
<h2>How the list is made</h2><p>It started as an export of channel subscriptions. Official game, anime, and news channels were removed, and broken channel names were cleaned up. What remains is {N} creator channels, sorted A to Z.</p>
<h2>How to search</h2><ul><li>Type any part of a name. Japanese, Korean, and Cyrillic names work too.</li><li>Press <kbd>/</kbd> anywhere on the home page to jump to the search box.</li><li>Share a search by copying the address. The text after <code>?q=</code> is restored when the page opens.</li></ul>
<h2>Add or fix a channel</h2><p>Open an issue or pull request in this site's repository with the channel name and link. The data lives in <code>creators.json</code>, and <code>build.py</code> regenerates every page from it.</p></div>"""
write("about.html", page("about.html", "About MMD Creators: how the MMD channel list is made",
    "How the MMD Creators directory is compiled, how search works, and how to suggest a missing MikuMikuDance channel.", about))

# --- html sitemap
smap = """<div class="prose"><h1>Sitemap</h1><ul>
<li><a href="./">Home</a>: search all creators</li><li><a href="about.html">About</a>: how the list is made</li>
<li><a href="sitemap.xml">sitemap.xml</a>: the same pages for search engines</li><li><a href="robots.txt">robots.txt</a>: crawler rules</li></ul></div>"""
write("sitemap.html", page("sitemap.html", "Sitemap | MMD Creators", "Every page on MMD Creators in one list, plus links to the XML sitemap and robots.txt.", smap))

# --- 404
nf = f'<div class="prose"><h1>Page not found</h1><p class="lead">That address does not exist. Go back to the <a href="{BASE}/">creator search</a>.</p></div>'
write("404.html", page("404.html", "Page not found | MMD Creators", "This page does not exist.", nf, noindex=True))

# --- sitemap.xml / robots.txt
urls = "".join(f"<url><loc>{BASE}/{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in ["", "about.html", "sitemap.html"])
write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

# --- Open Graph image (1200x630)
try:
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (1200, 630), "#141126"); d = ImageDraw.Draw(im)
    fp = next((p for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"] if os.path.exists(p)), None)
    F = lambda s: ImageFont.truetype(fp, s) if fp else ImageFont.load_default()
    import colorsys
    for i in range(12):
        r, g, b = colorsys.hls_to_rgb(((i * 30) % 360) / 360, .26, .55)
        x = 80 + i * 92
        d.ellipse((x, 90, x + 72, 162), fill=(int(r * 255), int(g * 255), int(b * 255)))
    d.text((80, 250), "MMD Creators", font=F(120), fill="#f1eefc")
    d.text((80, 410), f"Search {N} MikuMikuDance YouTube channels", font=F(46), fill="#5ee0d3")
    d.text((80, 520), "Type a name. Open the channel.", font=F(36), fill="#b4acd0")
    im.save(os.path.join(OUT, "og-image.png"), optimize=True)
except Exception as ex:
    print("og-image.png skipped:", ex)
print("built", N, "channels for", BASE)
