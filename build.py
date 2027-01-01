#!/usr/bin/env python3
"""Generate both language versions from one source, without runtime dependencies."""
import argparse
from pathlib import Path
from shutil import copyfile
from src.content import DOMAIN, EMAIL, PROJECTS, DIRECTIONS, ASSET_DOMAINS, COPY, OPENAA_SITES, OPENAA_SLUGS, ALL_PROJECTS
from src.catalog import build_catalog, DATA
from src.ui.layout import layout, e, logo
from src.templates.project import build_projects
from src.templates.about import build_about
from src.ui.components import mark

ROOT = Path(__file__).resolve().parent
PATHS = {"zh": "", "en": "en/"}
ICONS = {
    "web": '<rect x="3" y="5" width="26" height="21" rx="3"/><path d="M3 11h26M13 16l-4 3 4 3m6-6 4 3-4 3"/>',
    "ai": '<path d="M16 3v6m0 14v6M3 16h6m14 0h6M7 7l4 4m10 10 4 4M25 7l-4 4M11 21l-4 4"/><rect x="10" y="10" width="12" height="12" rx="3"/>',
    "product": '<rect x="5" y="3" width="22" height="26" rx="4"/><path d="M10 9h12M10 15h12M10 21h7"/>',
    "brand": '<circle cx="16" cy="16" r="13"/><ellipse cx="16" cy="16" rx="6" ry="13"/><path d="M3 16h26M6 9h20M6 23h20"/>',
}
def icon(name): return f'<svg aria-hidden="true" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
def render(lang, kind, preview=False):
    c = COPY[lang]
    privacy = kind == "privacy"
    missing = kind == "404"
    route = "404.html" if missing else PATHS[lang] + ("privacy/" if privacy else "")
    prefix = "../" if lang=="en" else ""
    title = (c["privacy"] + " | WQTA.COM") if privacy else ((c["missing"] + " | WQTA.COM") if missing else c["title"])
    desc = c["privacydesc"] if privacy else c["desc"]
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
            local = "projects/"+p["slug"]+"/"
            label = "了解项目" if lang=="zh" else "Explore project"
            name = p.get("name_en",p["name"]) if lang=="en" else p["name"]
            category = e(p["category_"+lang])
            feature = p.get("featured", False)
            if feature:
                family_links = "".join(f'<a class="family-link" href="projects/{slug}/">{e(zh if lang=="zh" else en)}</a>' for slug,(zh,en,link) in zip(OPENAA_SLUGS,OPENAA_SITES))
                cards += f'<article class="project featured"><div class="flagship-layout"><a class="flagship-copy" href="{e(local)}" aria-label="{label}：{e(name)}"><span class="project-category">{c["featured"]} · {category}</span><h3>{e(name)}</h3><p>{e(p[lang])}</p><span class="visit">{label} <span aria-hidden="true">›</span></span></a><div class="family-panel" role="group" aria-labelledby="family-title"><h4 id="family-title">{e(c["family"])}</h4><div class="family-grid">{family_links}</div></div></div></article>\n'
                continue
            else:
                inner = f'<div class="project-top">{mark(p)}<span class="project-category">{category}</span></div><h3>{e(name)}</h3><p>{e(p[lang])}</p><span class="visit">{label} <span aria-hidden="true">›</span></span>'
                style = "project"
            cards += f'<article class="{style}"><a class="project-link" href="{e(local)}" aria-label="{label}：{e(name)}">{inner}</a></article>\n'
        focus = "".join(f'<article class="focus">{icon(key)}<div><h3>{e(name)}</h3><p>{e(zh if lang=="zh" else en)}</p></div></article>' for key,name,zh,en in DIRECTIONS)
        domains = "".join(f'<a class="domain" href="{prefix}domain/{e(slug)}.html" hreflang="zh-CN"><span><strong>{e(name)}</strong><small>{e(zh if lang == "zh" else en)}</small></span><span class="domain-arrow" aria-hidden="true">↗</span></a>' for name,slug,zh,en in ASSET_DOMAINS)
        asset_note = f'<p class="asset-note">{e(c["asset_note"])}</p>' if c["asset_note"] else ""
        translation = f'<p class="translation">{c["tagline"]}</p>' if c["tagline"] else ""
        main = f"""<main id="main">
<section class="hero-section"><div class="wrap hero" aria-labelledby="hero-title">
<div class="hero-copy"><p class="eyebrow"><span class="eyebrow-rule"></span>INDEPENDENT DIGITAL BUILDER</p><h1 class="wordmark" id="hero-title" aria-label="WQTA">{logo()}</h1>
<p class="hero-line" lang="en">Work Quietly,<br>Think Ahead.</p>{translation}
<p class="intro">{c["intro"]}</p><div class="actions"><a class="button primary" href="#projects">{c["explore"]}<span aria-hidden="true">↓</span></a><a class="button secondary" href="about/">{c["learn"]}</a></div></div>
<div class="brand-art" aria-hidden="true"><div class="art-grid"><div><span>W</span><small>WORK</small></div><div><span>Q</span><small>QUIETLY</small></div><div><span>T</span><small>THINK</small></div><div class="accent-cell"><span>A<span class="art-dot"></span></span><small>AHEAD</small></div></div></div>
</div></section>
<section class="section" id="projects" aria-labelledby="project-title"><div class="wrap"><div class="section-heading"><h2 id="project-title">{c["projects"]}</h2><p>{c["projectintro"]}</p></div><div class="projects">{cards}</div></div></section>
<section class="section about-section" id="about"><div class="wrap">
<div class="about-grid"><div><p class="section-label">{c["about"]}</p><h2>{c["abouttitle"]}</h2></div><div><p class="about-body">{c["aboutbody"]}</p><a class="more-link" href="about/">{c["learn"]} <span aria-hidden="true">›</span></a></div></div>
<h3 class="focus-title">{c["directions"]}</h3><div class="focus-grid">{focus}</div></div></section>
<section class="section" id="brands" aria-labelledby="brands-title"><div class="wrap"><div class="section-heading"><h2 id="brands-title">{c["brands"]}</h2><p>{c["brandintro"]}</p></div><div class="domain-grid">{domains}</div>{asset_note}<div class="actions asset-actions"><a class="button primary" href="domain/">{c["moredomains"]}</a><a class="button secondary" href="projects/domains/">{"了解 OpenAA 域名馆" if lang=="zh" else "About OpenAA Domains"} <span aria-hidden="true">›</span></a></div></div></section>
<section class="contact-section" id="contact"><div class="wrap contact-box"><div><p class="section-label">{c["contact"]}</p><h2>{c["contacttitle"]}</h2><p>{c["contactbody"]}</p></div><a class="button email" href="mailto:{EMAIL}">{EMAIL}<span aria-hidden="true">↗</span></a></div></section>
</main>"""
    return layout(lang,route,title,desc,main,preview=preview,missing=missing)

def build(out, preview=False):
    out.mkdir(parents=True,exist_ok=True)
    for lang,path in PATHS.items():
        for kind,tail in [("home","index.html"),("privacy","privacy/index.html")]:
            target = out / path / tail
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(render(lang,kind,preview),encoding="utf-8")
    (out/"404.html").write_text(render("zh","404",preview),encoding="utf-8")
    assets = out/"assets"; assets.mkdir(exist_ok=True)
    for name in ["favicon.svg","share.png","catalog.js"]:
        copyfile(ROOT/"src"/name,assets/name)
    (assets/"style.css").write_text("".join((ROOT/name).read_text(encoding="utf-8") for name in ["src/ui/tokens.css","src/style.css","src/ui/profile.css"]),encoding="utf-8")
    (assets/"graphic.svg").unlink(missing_ok=True)
    vendor=ROOT/"src/vendor/openaa-ui"
    for name in ["scripts/actions.js","toast.js","feedback.css"]:
        target=assets/"vendor"/name
        target.parent.mkdir(parents=True,exist_ok=True)
        copyfile(vendor/name,target)
    copyfile(ROOT/"src/ui/actions.js",assets/"actions.js")
    build_catalog(out,preview)
    build_projects(out,preview)
    build_about(out,preview)
    (out/".nojekyll").write_text("")
    (out/"robots.txt").write_text("User-agent: *\nDisallow: /\n" if preview else f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    routes=["","privacy/","about/","history/","domain/"]+["projects/"+p["slug"]+"/" for p in ALL_PROJECTS]
    for route in routes:
        for lang in PATHS:
            canonical=DOMAIN+"/"+PATHS[lang]+route
            sitemap += f'  <url><loc>{canonical}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{code}" href="{DOMAIN}/{PATHS[l]}{route}"/>' for code,l in [('zh-CN','zh'),('en','en'),('x-default','zh')]) + '</url>\n'
    for path in ['domain/'+d['slug']+'.html' for d in DATA]:
        sitemap += f'  <url><loc>{DOMAIN}/{path}</loc></url>\n'
    (out/"sitemap.xml").write_text(sitemap+'</urlset>\n')
if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=ROOT/"docs")
    p.add_argument("--preview",action="store_true")
    a=p.parse_args();build(a.output,a.preview)
