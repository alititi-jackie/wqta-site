#!/usr/bin/env python3
"""Generate both language versions from one source, without runtime dependencies."""
import argparse
import json
from html import escape
from pathlib import Path
from shutil import copyfile
from urllib.parse import urlparse
from src.content import DOMAIN, EMAIL, PROJECTS, DIRECTIONS, COPY

ROOT = Path(__file__).resolve().parent
PATHS = {"zh": "", "en": "en/"}
ICONS = {
    "web": '<rect x="3" y="5" width="26" height="21" rx="3"/><path d="M3 11h26M13 16l-4 3 4 3m6-6 4 3-4 3"/>',
    "ai": '<path d="M16 3v6m0 14v6M3 16h6m14 0h6M7 7l4 4m10 10 4 4M25 7l-4 4M11 21l-4 4"/><rect x="10" y="10" width="12" height="12" rx="3"/>',
    "product": '<rect x="5" y="3" width="22" height="26" rx="4"/><path d="M10 9h12M10 15h12M10 21h7"/>',
    "brand": '<circle cx="16" cy="16" r="13"/><ellipse cx="16" cy="16" rx="6" ry="13"/><path d="M3 16h26M6 9h20M6 23h20"/>',
}
def e(value): return escape(value, quote=True)
def icon(name): return f'<svg aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
def url(lang, kind="home"):
    return DOMAIN + "/" + PATHS[lang] + ("privacy/" if kind == "privacy" else "")
def logo(): return 'WQTA<span class="dot" aria-hidden="true"></span>'
def render(lang, kind, preview=False):
    c = COPY[lang]
    other = "en" if lang == "zh" else "zh"
    privacy = kind == "privacy"
    missing = kind == "404"
    prefix = "../" * (int(lang == "en") + int(privacy))
    home = prefix + PATHS[lang] if privacy else "./"
    if missing:
        prefix, home = "/", "/"
    alt = prefix + PATHS[other] + ("privacy/" if privacy else "") + ("./" if other == "zh" and not privacy else "")
    # Normalize empty root path for language links, preserving subpath previews.
    if not alt: alt = "./"
    priv = prefix + PATHS[lang] + "privacy/"
    canonical = url(lang, kind)
    title = (c["privacy"] + " | WQTA.COM") if privacy else ((c["missing"] + " | WQTA.COM") if missing else c["title"])
    desc = c["privacydesc"] if privacy else c["desc"]
    indexing = '<meta name="robots" content="noindex, nofollow">' if preview or missing else '<meta name="robots" content="index, follow">'
    head = f"""<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{indexing}
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/style.css">
"""
    if not missing:
        head += f"""<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="zh-CN" href="{url('zh',kind)}">
<link rel="alternate" hreflang="en" href="{url('en',kind)}">
<link rel="alternate" hreflang="x-default" href="{url('zh',kind)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WQTA.COM">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{'zh_CN' if lang=='zh' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang=='zh' else 'zh_CN'}">
<meta property="og:image" content="{DOMAIN}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="WQTA — Work Quietly, Think Ahead.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{DOMAIN}/assets/share.png">
"""
        if not privacy:
            structured = {"@context":"https://schema.org","@type":"WebSite","name":"WQTA.COM","alternateName":"WQTA","url":canonical,"description":desc,"inLanguage":c["lang"]}
            head += '<script type="application/ld+json">' + json.dumps(structured,ensure_ascii=False).replace("<","\\u003c") + '</script>\n'
    nav = f"""<a class="skip" href="#main">{c['skip']}</a>
<header class="top"><div class="wrap top-inner">
<a class="logo" href="{home}" aria-label="WQTA.COM">{logo()}</a>
<nav aria-label="{'主导航' if lang == 'zh' else 'Main navigation'}">
<a href="{home if kind != 'home' else ''}#projects">{c['projectnav']}</a><a href="{home if kind != 'home' else ''}#about">{c['aboutnav']}</a><a href="{home if kind != 'home' else ''}#contact">{c['contact']}</a>
<a class="lang" href="{alt}" hreflang="{COPY[other]['lang']}" lang="{COPY[other]['lang']}" aria-label="{'English' if lang == 'zh' else '简体中文'}">{'EN' if lang == 'zh' else '中文'}</a>
</nav></div></header>"""
    footer = f"""<footer class="footer"><div class="wrap footer-inner"><span>© WQTA.COM</span><div class="links">
<a href="{home}#about">{c['aboutnav']}</a><a href="{home}#contact">{c['contact']}</a><a href="{priv}">{c['privacy']}</a>
</div></div></footer>"""
    if missing:
        main = f'<main id="main" class="wrap article"><p class="eyebrow">404</p><h1>{c["missing"]} / Page not found</h1><p>{c["missingbody"]} This page may have moved or no longer exist.</p><div class="actions"><a class="button primary" href="/">{c["home"]}</a><a class="button secondary" href="/en/">English home</a></div></main>'
    elif privacy:
        sections = ""
        for i,(heading, body) in enumerate(c["sections"]):
            sections += f'<h2>{e(heading)}</h2><p>{e(body)}</p>'
            if i == 1:
                sections += '<p><a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub General Privacy Statement</a></p>'
        main = f'<main id="main" class="wrap article"><h1>{c["privacy"]}</h1>{sections}<p><a href="mailto:{EMAIL}">{EMAIL}</a></p></main>'
    else:
        cards = ""
        for p in PROJECTS:
            host = urlparse(p["url"]).netloc
            sub = f'<span class="sub">{e(p["sub"])}</span>' if p.get("sub") else ""
            cards += f'<article class="project"><div class="project-top"><span class="mark {p["color"]}" aria-hidden="true">{e(p["mark"])}</span><h3>{e(p["name"])}{sub}</h3></div><p>{e(p[lang])}</p><a class="visit" href="{e(p["url"])}" aria-label="{c["visit"]}：{e(p["name"])}"><span>{c["visit"]} <span aria-hidden="true">↗</span></span><small>{e(host)}</small></a></article>\n'
        focus = "".join(f'<article class="focus">{icon(key)}<h3>{e(name)}</h3><p>{e(zh if lang=="zh" else en)}</p></article>' for key,name,zh,en in DIRECTIONS)
        translation = f'<p class="translation">{c["tagline"]}</p>' if c["tagline"] else ""
        main = f"""<main id="main">
<section class="wrap hero" aria-labelledby="hero-title"><div>
<p class="eyebrow">INDEPENDENT DIGITAL BUILDER</p><h1 class="wordmark" id="hero-title" aria-label="WQTA">{logo()}</h1>
<p class="hero-line" lang="en">Work Quietly, Think Ahead.</p>{translation}
<p class="intro">{c["intro"]}</p><div class="actions"><a class="button primary" href="#projects">{c["explore"]}</a><a class="button secondary" href="#about">{c["learn"]}</a></div>
</div><img class="hero-graphic" src="{prefix}assets/graphic.svg" width="440" height="350" alt="" aria-hidden="true"></section>
<section class="section soft" id="projects" aria-labelledby="project-title"><div class="wrap"><h2 id="project-title">{c["projects"]}</h2><div class="projects">{cards}</div></div></section>
<section class="section" aria-labelledby="focus-title"><div class="wrap"><h2 id="focus-title">{c["directions"]}</h2><div class="focus-grid">{focus}</div></div></section>
<section class="section" id="about"><div class="wrap about-grid"><h2>{c["about"]}</h2><p>{c["aboutbody"]}</p></div></section>
<section class="section soft" id="contact"><div class="wrap contact-box"><div><h2>{c["contact"]}</h2><p>{c["contactbody"]}</p></div><a class="button primary email" href="mailto:{EMAIL}">{EMAIL}</a></div></section>
</main>"""
    return head + '</head>\n<body>\n' + nav + '\n' + main + '\n' + footer + '\n</body>\n</html>\n'

def build(out, preview=False):
    out.mkdir(parents=True,exist_ok=True)
    for lang,path in PATHS.items():
        for kind,tail in [("home","index.html"),("privacy","privacy/index.html")]:
            target = out / path / tail
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(render(lang,kind,preview),encoding="utf-8")
    (out/"404.html").write_text(render("zh","404",preview),encoding="utf-8")
    assets = out/"assets"; assets.mkdir(exist_ok=True)
    for name in ["style.css","graphic.svg","favicon.svg","share.png"]:
        copyfile(ROOT/"src"/name,assets/name)
    (out/".nojekyll").write_text("")
    (out/"robots.txt").write_text("User-agent: *\nDisallow: /\n" if preview else f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for kind in ["home","privacy"]:
        for lang in PATHS:
            sitemap += f'  <url><loc>{url(lang,kind)}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{url(l,kind)}"/>' for code,l in [('zh-CN','zh'),('en','en'),('x-default','zh')]) + '</url>\n'
    (out/"sitemap.xml").write_text(sitemap+'</urlset>\n')
if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=ROOT/"docs")
    p.add_argument("--preview",action="store_true")
    a=p.parse_args();build(a.output,a.preview)
