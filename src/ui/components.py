"""Shared presentation primitives; content and routing belong to data/templates."""
from src.ui.layout import e,relative
def button(label,href,kind="primary",external=False,extra=""):
    classes = "button " + kind + (" " + extra if extra else "")
    arrow = ' <span aria-hidden="true">↗</span>' if external else ""
    return f'<a class="{e(classes)}" href="{e(href)}">{e(label)}{arrow}</a>'
def mark(p):
    return f'<span class="mark {e(p["color"])}" aria-hidden="true">{e(p["mark"])}</span>'
def crumbs(route,items):
    return '<div class="crumbs" aria-label="'+('Breadcrumb' if route.startswith('en/') else '当前位置')+'">'+''.join(f'<a href="{e(relative(route,target))}">{e(label)}</a><span aria-hidden="true">/</span>' for label,target in items[:-1])+f'<span aria-current="page">{e(items[-1][0])}</span></div>'
def text_section(title,text,id=None):
    anchor = f' id="{e(id)}"' if id else ""
    paragraphs=[text] if isinstance(text,str) else text
    return f'<section class="profile-section"{anchor}><h2>{e(title)}</h2>'+''.join(f'<p>{e(part)}</p>' for part in paragraphs)+'</section>'
def feature_list(features):
    return '<ul class="feature-list">'+''.join(f'<li>{e(feature)}</li>' for feature in features)+'</ul>'

def detailed_features(features,lang):
    return '<ul class="feature-list feature-list-detailed">'+''.join(f'<li><h3>{e(f[lang])}</h3><p>{e(f["detail"][lang])}</p></li>' for f in features)+'</ul>'
