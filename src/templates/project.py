"""Project portfolio pages, with one template for all bilingual profiles."""
from urllib.parse import urlsplit
from src.content import ALL_PROJECTS, BY_PROJECT, OPENAA_ABOUT, project_route
from src.ui.layout import layout, relative, e
from src.ui.components import button, mark, crumbs, text_section, feature_list

def related_card(p,lang,route):
    return f'<a class="profile-card" href="{e(relative(route,project_route(p["slug"],lang)))}">{mark(p)}<div><strong>{e(p["name"][lang])}</strong><p>{e(p["summary"][lang])}</p></div><span aria-hidden="true" class="profile-next">›</span></a>'

def render_project(p,lang,preview=False):
    en=lang=="en"; root="en/" if en else ""; route=project_route(p["slug"],lang)
    tx=lambda zh,english:english if en else zh
    val=lambda key:p[key][lang]
    name=val("name"); parent=BY_PROJECT.get(p["parent"])
    items=[(tx("首页","Home"),root),(tx("项目","Projects"),root+"#projects")]
    # Project breadcrumb links back to the home portfolio.
    if parent: items.append((parent["name"][lang],project_route(parent["slug"],lang)))
    items.append((name,route))
    breadcrumb=crumbs(route,items)
    host=urlsplit(p["url"]).netloc
    visit=button(tx("访问官方网站","Visit website"),p["url"],external=True,extra="official-link")
    summary=val("summary")
    mission=val("mission")
    background=val("background")
    if p["slug"]=="openaa":
        # Shared public brand copy comes from the pinned UI source, not remote HTML.
        shared=OPENAA_ABOUT[lang]
        background=background+" "+shared["paragraphs"][0]
    children=[x for x in ALL_PROJECTS if x["parent"]==p["slug"]]
    if children:
        related=children
        related_title=tx("系列网站与关联项目","Related websites and projects")
    elif parent:
        related=[parent]+[x for x in ALL_PROJECTS if x["parent"]==parent["slug"] and x["slug"]!=p["slug"]]
        related_title=tx("同系列网站","Explore this website family")
    else:
        related=[x for x in ALL_PROJECTS if x["parent"] is None and x["slug"]!=p["slug"]]
        related_title=tx("探索其他项目","Explore other projects")
    related_html=''.join(related_card(x,lang,route) for x in related)
    # Core capabilities and plans are expressly separated.
    main=f'''<main id="main" class="wrap profile-page">
{breadcrumb}
<section class="profile-hero">
  <div class="profile-heading">{mark(p)}<div><p class="section-label">{e(val("category"))}</p><h1>{e(name)}</h1></div></div>
  <p class="profile-mission">{e(mission)}</p>
  <p class="profile-intro">{e(summary)}</p>
  <div class="profile-actions">{visit}<span class="profile-host">{e(host)}</span><button class="button secondary" type="button" data-share hidden>{tx("分享项目","Share project")}</button></div>
</section>
<div class="profile-reading">
{text_section(tx("建设背景与项目简介","Background and overview"),background,"overview")}
{text_section(tx("服务对象","Who it serves"),val("audience"),"audience")}
<section class="profile-section" id="features"><h2>{tx("核心功能","Core features")}</h2>{feature_list([x[lang] for x in p["features"]])}</section>
{text_section(tx("长期建设方向","Development direction"),val("future"),"direction")}
</div>
<section class="profile-related"><h2>{related_title}</h2><div class="profile-grid">{related_html}</div></section>
<div class="profile-end">{button(tx("返回全部项目","All projects"),relative(route,root)+"#projects","secondary")}{visit}</div>
</main>'''
    return layout(lang,route,f"{name} | WQTA.COM",summary,main,preview=preview,scripts=True)

def build_projects(out,preview):
    for p in ALL_PROJECTS:
        for lang in ("zh","en"):
            path=out/project_route(p["slug"],lang)/"index.html"
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(render_project(p,lang,preview),encoding="utf-8")
