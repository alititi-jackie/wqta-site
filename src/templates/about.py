from src.content import COPY, EMAIL
from src.ui.layout import layout,relative,e
from src.ui.components import button,crumbs,text_section

# Dates refer to evidence of milestones, not project launch or domain registration dates.
TIMELINE=[
("2026-12-12","多个项目形成完整开发档案","OpenAA、冯氏族谱、OpenDTV、OpenOMG、Hello New York 和 China BSR 等项目已建立功能表及长期维护记录。","Project documentation established","OpenAA, Feng Genealogy, OpenDTV, OpenOMG, Hello New York and China BSR have documented capabilities and maintenance records."),
("2026-12-26","OpenAA 统一子站品牌规范","开发档案确认主站独立维护、七个子站共享组件；系列网站的品牌与介绍规范进一步统一。","OpenAA subsite conventions clarified","Project records confirm independent main-site maintenance and shared components for seven subsites; common brand and introduction conventions were further aligned."),
("2027-01-01","WQTA 品牌与项目组合","WQTA 仓库完成品牌升级、历史域名目录迁移和精选项目整理；保留原有域名内页路径。","WQTA brand and portfolio","The WQTA repository records a brand upgrade, migration of the legacy domain catalog and a curated project portfolio, preserving existing domain detail paths."),
]
def render_about(lang,preview=False,history=False):
    en=lang=="en"; root="en/" if en else ""; route=root+("history/" if history else "about/")
    tx=lambda zh,english:english if en else zh
    title=tx("发展历程","Development history") if history else tx("关于 WQTA","About WQTA")
    desc=tx("基于可核实的开发记录，了解 WQTA 及项目的建设历程。","Explore WQTA’s project milestones based on documented development records.") if history else COPY[lang]["aboutbody"]
    breadcrumb=crumbs(route,[(tx("首页","Home"),root),(title,route)])
    if history:
        events=''.join(f'<li><time datetime="{d}">{d}</time><div><h2>{e(et if en else zt)}</h2><p>{e(eb if en else zb)}</p></div></li>' for d,zt,zb,et,eb in TIMELINE)
        content=f'<ol class="timeline">{events}</ol><p class="profile-note">{tx("以上日期为有记录的建设节点，并非网站创立或首次上线日期。","These dates identify documented development milestones, not founding dates or first launches.")}</p>'
        actions=button(tx("了解 WQTA","About WQTA"),"../about/","secondary")
    else:
        principles=[tx("简单好用：从真实需求出发，不为复杂而复杂。","Simple to use: start from real needs, not complexity."),tx("长期价值：通过持续维护和真实反馈逐步改进。","Long-term value: improve through maintenance and real feedback."),tx("可靠与隐私：明确数据使用边界，尊重用户。","Reliability and privacy: make data boundaries clear and respect users."),tx("独立开发：各数字品牌保持清晰定位，能共用的组件统一维护。","Independent development: distinct product identities with shared components where appropriate.")]
        content=text_section(tx("品牌使命","Mission"),tx("用简单、可靠的技术建设真正有用、具有长期价值的数字产品。","Build genuinely useful, lasting digital products with simple, reliable technology."))+text_section(tx("品牌愿景","Vision"),tx("通过持续积累与独立开发，逐步建设涵盖生活服务、实用工具、数字文化、知识传播及数字品牌的产品体系。","Through independent development, build a portfolio spanning everyday services, practical tools, digital heritage, knowledge sharing and digital brands."))+'<section class="profile-section"><h2>'+tx("开发理念","Development principles")+'</h2><ul class="feature-list">'+''.join(f'<li>{e(p)}</li>' for p in principles)+'</ul></section>'+text_section(tx("开发方向","Areas of development"),tx("网站与网页应用、人工智能与自动化、实用数字工具、数字品牌及域名建设。以项目实际进展为准，不虚构商业服务或团队规模。","Websites and web applications, AI and automation, practical utilities, digital brands and domains. Project descriptions reflect actual work rather than unverified services or team size."))
        actions=button(tx("查看发展历程","Development history"),"../history/","secondary")
    main=f'''<main id="main" class="wrap profile-page">
{breadcrumb}<section class="profile-hero about-profile"><p class="section-label">WQTA.COM</p><h1>{title}</h1><p class="profile-mission">{tx("低调做事，提前布局。","Work Quietly, Think Ahead.")}</p><p class="profile-intro">{e(desc)}</p></section>
<div class="profile-reading">{content}</div><div class="profile-end">{actions}{button(tx("探索项目","Explore projects"),relative(route,root)+"#projects")}{button(tx("联系","Contact"),"mailto:"+EMAIL,"secondary")}</div></main>'''
    return layout(lang,route,f"{title} | WQTA.COM",desc,main,preview=preview)
def build_about(out,preview):
    for lang in ("zh","en"):
        for h in (False,True):
            route=("en/" if lang=="en" else "")+("history/" if h else "about/")
            p=out/route/"index.html";p.parent.mkdir(parents=True,exist_ok=True)
            p.write_text(render_about(lang,preview,h),encoding="utf-8")
