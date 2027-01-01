"""Static migration of JOZL's published domain directory and detail content."""
import json
from pathlib import Path
from html import escape
from urllib.parse import quote
from src.content import DOMAIN, EMAIL
WECHAT = "hola24"
LIVE_DOMAINS = {"openaa":"https://openaa.com/","onegobuy":"https://onegobuy.com/","numbermobi":"https://number.openaa.com/","opendtv":"https://opendtv.com/"}

DATA=json.loads(Path(__file__).with_name("legacy-domains.json").read_text(encoding="utf-8"))
BY_SLUG={d["slug"]:d for d in DATA}
CATS=[("all","全部"),("brand","品牌型"),("chinese","华人生活"),("shopping","购物电商"),("media","内容媒体"),("pinyin","拼音中文"),("investment","投资收藏")]
EN_SUMMARIES={
"jozl":"Short brand domain pair with potential for personal projects, technology and an international brand.",
"openaa":"A platform-oriented brand family for community services, practical tools and Chinese-American resources.",
"meihuaren":"A direct name for Chinese-American community and local information projects.",
"numbermobi":"Mobile number and telecom-oriented domain pair.",
"elale":"Consumer, fashion, beauty and lifestyle brand domain pair.",
"onegobuy":"Shopping, product discovery and e-commerce.",
"supergobuy":"Shopping, deals and cross-border commerce.",
"bobaup":"Boba, tea drinks and youth-oriented beverage brands.",
"jmtea":"Tea, tea culture and beverage commerce.",
"foxtoday":"News, media and topical content.",
"opendtv":"Video, television and audiovisual discovery.",
"joyhush":"Calm, lifestyle, wellness and community content.",
"helloku":"A friendly brand for digital tools and online communities.",
"helloas":"Online services, assistants, learning and digital tools.",
"seekroam":"Travel discovery, exploration and destination guides.",
"69nav":"Directory, navigation and resource discovery.",
"fengshizupu":"Feng family genealogy and cultural heritage.",
"chinabsr":"Organization, research and community projects.",
"luckynumberusa":"Memorable U.S. phone numbers and related services.",
"amani-love":"Relationships, gifts and lifestyle branding.",
"asa-vip":"Short three-letter domain for premium or member-focused branding.",
"18hot-vip":"Trending content, rankings and entertainment.",
"18hub-vip":"Resource aggregation, community hubs and membership projects.",
}
def e(s):return escape(s,quote=True)
def page(title,description,route,main,preview=False,lang="zh",alternate=None,script=False):
    en=lang=="en";prefix="../../" if en else "../"
    canonical=DOMAIN+"/"+route
    alt_links=""
    if alternate:
        alt_links=f'<link rel="alternate" hreflang="zh-CN" href="{DOMAIN}/domain/"><link rel="alternate" hreflang="en" href="{DOMAIN}/en/domain/"><link rel="alternate" hreflang="x-default" href="{DOMAIN}/domain/">'
    title=f"{title} | WQTA.COM"
    robots="noindex, nofollow" if preview else "index, follow"
    langlink=(f'<a class="lang" href="{alternate}" hreflang="{"zh-CN" if en else "en"}">{"中文" if en else "EN"}</a>' if alternate else '<a class="lang" href="../en/domain/" hreflang="en">EN</a>')
    nav=f'<header class="top"><div class="wrap top-inner"><a class="logo" href="{prefix}{"en/" if en else ""}" aria-label="WQTA.COM">WQTA<span class="dot" aria-hidden="true"></span><span class="com">COM</span></a><nav aria-label="{"Navigation" if en else "主导航"}"><a href="{prefix}{"en/" if en else ""}">{"Home" if en else "首页"}</a><a href="./">{"Domains" if en else "全部域名"}</a><a href="{prefix}{"en/" if en else ""}#contact">{"Contact" if en else "联系"}</a>{langlink}</nav></div></header>'
    footer=f'<footer class="footer"><div class="wrap footer-inner"><span>© WQTA.COM</span><div class="links"><a href="{prefix}{"en/" if en else ""}">{"Home" if en else "首页"}</a><a href="https://openaa.com/">OpenAA</a><a href="https://go.openaa.com/">OpenAA Go</a><a href="{prefix}{"en/" if en else ""}privacy/">{"Privacy policy" if en else "隐私政策"}</a></div></div></footer>'
    return f"""<!doctype html><html lang="{'en' if en else 'zh-CN'}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">{alt_links}
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/style.css">
<meta property="og:type" content="website"><meta property="og:site_name" content="WQTA.COM"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{canonical}"><meta property="og:image" content="{DOMAIN}/assets/share.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(description)}"><meta name="twitter:image" content="{DOMAIN}/assets/share.png">
{'<script defer src="'+prefix+'assets/catalog.js"></script>' if script else ''}
</head><body><a class="skip" href="#main">{'Skip to main content' if en else '跳至主要内容'}</a>{nav}{main}{footer}</body></html>
"""
def catalog(lang="zh",preview=False):
    en=lang=="en";prefix="../../" if en else "../"
    category_labels=["All","Brandable","Chinese community","Shopping","Media","Pinyin","Collectible"]
    buttons="".join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{e(category_labels[i] if en else label)}</button>' for i,(key,label) in enumerate(CATS))
    cards=""
    for d in DATA:
        tags=([category_labels[[x[0] for x in CATS].index(c)] for c in d["categories"]] if en else d["tags"])
        tag_html="".join(f"<span>{e(t)}</span>" for t in tags)
        href=prefix+"domain/"+d["slug"]+".html" if en else d["slug"]+".html"
        desc=EN_SUMMARIES[d["slug"]] if en else d["summary"]
        cards+=f'<article class="catalog-card" data-categories="{e(" ".join(d["categories"]))}"><h2><a href="{href}">{e(d["name"])}</a></h2><p>{e(desc)}</p><div class="catalog-tags">{tag_html}</div><div class="catalog-card-actions"><a href="{href}">{"Chinese details" if en else "查看详情"} <span aria-hidden="true">↗</span></a><button type="button" data-copy="{e(d["name"].split(" / ")[0])}">{"Copy" if en else "复制"}</button></div></article>'
    title="Domain portfolio" if en else "精品域名展示"
    intro="Explore domain names and potential brand directions. Full legacy domain profiles are available in Chinese; current availability is subject to confirmation." if en else "精选域名及数字品牌方向，涵盖品牌建设、华人生活、购物电商、内容媒体与长期收藏。域名当前用途与合作情况请以实际咨询为准。"
    main=f"""<main id="main" class="wrap catalog-page"><div class="catalog-heading"><p class="section-label">WQTA.COM</p><h1>{title}</h1><p>{intro}</p><a class="more-link" href="https://domains.openaa.com/">{"OpenAA Domains" if en else "访问 OpenAA 域名馆"} ↗</a></div>
<div class="catalog-controls" hidden><label for="domain-search">{"Search domains" if en else "搜索域名"}</label><input id="domain-search" type="search" placeholder="{"Name, category or keyword" if en else "域名、分类或关键词"}"><div class="catalog-filters" role="group" aria-label="{"Filter domains" if en else "域名分类"}">{buttons}</div><p id="domain-result" role="status" aria-live="polite"></p></div>
<div class="catalog-grid">{cards}</div><p class="catalog-empty" hidden>{"No matching domains." if en else "未找到匹配的域名。"}</p>
<section class="catalog-contact"><h2>{"Domain inquiries" if en else "域名咨询"}</h2><p>{"Please include the domain name in your email." if en else "咨询请注明感兴趣的域名。"} </p><a class="button primary" href="mailto:{EMAIL}">{EMAIL}</a><p>{"WeChat" if en else "微信"}：{WECHAT} <button class="button secondary" type="button" data-copy="{WECHAT}">{"Copy" if en else "复制"}</button></p></section></main>"""
    return page(title,intro,("en/" if en else "")+"domain/",main,preview,lang,alternate=prefix+("domain/" if en else "en/domain/"),script=True)
def detail(d,preview=False):
    tags="".join(f"<span>{e(t)}</span>" for t in d["tags"])
    sections=[]
    for block in d["sections"]:
        paragraphs="".join(f"<p>{e(x)}</p>" for x in block["paragraphs"] if x)
        items="<ul>"+"".join(f"<li>{e(x)}</li>" for x in block["items"])+"</ul>" if block["items"] else ""
        cards='<div class="detail-grid">'+"".join(f'<div class="detail-card"><strong>{e(x["title"])}</strong><p>{e(x["text"])}</p></div>' for x in block["cards"])+"</div>" if block["cards"] else ""
        sections.append(f'<section class="detail-section"><h2>{e(block["heading"])}</h2>{paragraphs}{items}{cards}</section>')
    related="".join(f'<a class="domain" href="{e(slug)}.html"><strong>{e(BY_SLUG[slug]["name"])}</strong><span aria-hidden="true">↗</span></a>' for slug in d["related"] if slug in BY_SLUG)
    name=e(d["name"]);subject=quote(d["name"]+" 域名咨询")
    live = f'<a class="button secondary" href="{LIVE_DOMAINS[d["slug"]]}">访问网站 ↗</a>' if d["slug"] in LIVE_DOMAINS else ""
    main=f"""<main id="main" class="wrap detail-page"><a class="back-link" href="./">← 返回域名目录</a><div class="detail-hero"><p class="section-label">精品域名</p><h1>{name}</h1><p>{e(d["description"])}</p><div class="catalog-tags">{tags}</div><div class="actions"><a class="button primary" href="mailto:{EMAIL}?subject={subject}">联系咨询</a>{live}<button class="button secondary" type="button" data-copy="{e(d["name"].split(" / ")[0])}">复制域名</button><button class="button secondary" type="button" data-share hidden>分享</button></div><p class="copy-status" role="status" aria-live="polite"></p></div>
{''.join(sections)}
<section class="detail-section"><h2>联系与咨询</h2><p>咨询时请注明域名名称。域名当前用途、可合作情况、价格和过户方式以实际沟通为准。</p><a class="more-link" href="mailto:{EMAIL}?subject={subject}">{EMAIL}</a><p>微信：{WECHAT} <button class="button secondary" type="button" data-copy="{WECHAT}">复制</button></p></section>
<section class="detail-section"><h2>相关域名</h2><div class="detail-related">{related}</div></section></main>"""
    return page(d["name"]+" · 域名展示",d["description"],"domain/"+d["slug"]+".html",main,preview,script=True)
def build_catalog(out,preview):
    for lang,path in [("zh",out/"domain"),("en",out/"en/domain")]:
        path.mkdir(parents=True,exist_ok=True)
        (path/"index.html").write_text(catalog(lang,preview),encoding="utf-8")
    for d in DATA:
        (out/"domain"/(d["slug"]+".html")).write_text(detail(d,preview),encoding="utf-8")
