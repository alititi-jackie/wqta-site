"""Shared WQTA document shell. All output is static; URLs support subpath previews."""
import json
import posixpath
from html import escape
from src.content import COPY, COPYRIGHT, DOMAIN

def e(value):
    return escape(str(value), quote=True)

def logo():
    return 'WQTA<span class="dot" aria-hidden="true"></span>'

def relative(route, target):
    # route and target are site-root paths without a leading slash.
    # A directory URL must retain its trailing slash.
    if "#" in target:
        path,fragment=target.split("#",1)
        return relative(route,path)+"#"+fragment
    if route=="404.html":
        return "/" + target
    directory=route if route.endswith("/") or not route else posixpath.dirname(route)
    value=posixpath.relpath(target or ".",directory or ".")
    if not target or target.endswith("/"):
        value += "/"
    return value

def prefix(route):
    return relative(route,"")

def layout(lang,route,title,desc,main,*,preview=False,alternate=None,missing=False,scripts=False):
    c=COPY[lang]; en=lang=="en"; other="zh" if en else "en"
    home="en/" if en else ""
    root=prefix(route)
    href=lambda target: e(relative(route,target))
    nav_home="" if route==home else href(home)
    other_route=alternate if alternate is not None else (route.removeprefix("en/") if en else "en/"+route)
    # Legacy Chinese domain detail pages have no translated counterpart.
    has_alternate=other_route is not False and not missing
    lang_target=other_route if has_alternate else ("en/domain/" if route.startswith("domain/") else "en/")
    raw_title=title; title=e(title); desc=e(desc); canonical=DOMAIN+"/"+route
    head=f"""<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{'noindex, nofollow' if preview or missing else 'index, follow'}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/style.css">
"""
    if not missing:
        head+=f'<link rel="canonical" href="{e(canonical)}">\n'
        if has_alternate:
            zh=route if not en else other_route; english=route if en else other_route
            for language,path in [('zh-CN',zh),('en',english),('x-default',zh)]:
                head+=f'<link rel="alternate" hreflang="{language}" href="{DOMAIN}/{e(path)}">\n'
        head+=f"""<meta property="og:type" content="website">
<meta property="og:site_name" content="WQTA.COM">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:locale" content="{'en_US' if en else 'zh_CN'}">
<meta property="og:image" content="{DOMAIN}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="WQTA — Work Quietly, Think Ahead.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{DOMAIN}/assets/share.png">
"""
        if has_alternate:
            head+=f'<meta property="og:locale:alternate" content="{"zh_CN" if en else "en_US"}">\n'
        schema={"@context":"https://schema.org","@type":"WebSite" if route==home else "WebPage","name":raw_title,"url":canonical,"inLanguage":c["lang"]}
        head+='<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace("<","\\u003c")+'</script>\n'
    if scripts:
        head+=f'<link rel="stylesheet" href="{root}assets/vendor/feedback.css">\n'
        for script in ["vendor/scripts/actions.js","vendor/toast.js","actions.js","catalog.js"]:
            if script=="catalog.js" and not route.startswith(("domain/","en/domain/")):continue
            head+=f'<script defer src="{root}assets/{script}"></script>\n'
    go_label="Open OpenAA Go" if en else "打开 OpenAA Go 搜索"
    nav=f"""<a class="skip" href="#main">{c['skip']}</a>
<header class="top"><div class="wrap top-inner">
<a class="logo" href="{href(home)}" aria-label="WQTA.COM">{logo()}<span class="com">COM</span></a>
<nav aria-label="{'Main navigation' if en else '主导航'}">
<a href="{nav_home}#projects">{c['projectnav']}</a><a class="nav-brands" href="{nav_home}#brands">{c['brandnav']}</a><a href="{href(home+'about/')}">{c['aboutnav']}</a><a href="{nav_home}#contact">{c['contact']}</a>
<a class="lang" href="{href(lang_target)}" hreflang="{COPY[other]['lang']}" lang="{COPY[other]['lang']}" aria-label="{'简体中文' if en else ('English domain directory' if not has_alternate and route.startswith('domain/') else 'English')}">{'中文' if en else 'EN'}</a>
<a class="nav-go" href="https://go.openaa.com/" aria-label="{go_label}" title="{go_label}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3.5" y="3.5" width="6" height="6" rx="1.2"/><rect x="14.5" y="3.5" width="6" height="6" rx="1.2"/><rect x="3.5" y="14.5" width="6" height="6" rx="1.2"/><rect x="14.5" y="14.5" width="6" height="6" rx="1.2"/></svg></a>
</nav></div></header>"""
    links=[(nav_home+"#projects",c["projectnav"]),(nav_home+"#brands",c["brandnav"]),(href(home+"about/"),c["aboutnav"]),(nav_home+"#contact",c["contact"]),("https://go.openaa.com/","OpenAA Go"),(href(home+"privacy/"),c["privacy"])]
    # Preserve the common copyright and navigation across all page types.
    footer=f'<footer class="footer"><div class="wrap footer-inner">{COPYRIGHT}<div class="links">'+''.join(f'<a href="{link}">{e(label)}</a>' for link,label in links)+'</div></div></footer>'
    return head+'</head>\n<body>\n'+nav+'\n'+main+'\n'+footer+'\n</body>\n</html>\n'
