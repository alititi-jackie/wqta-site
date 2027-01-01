"""Dependency-free structural tests and generated-output freshness check."""
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit, unquote
import sys, json, hashlib, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from build import build
from src.content import DOMAIN, EMAIL, COPYRIGHT, PROJECTS, OPENAA_SITES, ASSET_DOMAINS, ALL_PROJECTS, OPENAA_SLUGS, project_route
from src.catalog import DATA
class HTML(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tags=[];self.in_anchor=False;self.feed(text)
    def handle_starttag(self, tag, attrs):
        if tag=="a":
            assert not self.in_anchor,"Nested anchors"
            self.in_anchor=True
        self.tags.append((tag,dict(attrs)))
    def handle_endtag(self, tag):
        if tag=="a": self.in_anchor=False
    def find(self, tag, **attrs): return [a for t,a in self.tags if t==tag and all(a.get(k)==v for k,v in attrs.items())]
def check(root, preview=False):
    pages=["index.html","en/index.html","privacy/index.html","en/privacy/index.html","404.html","domain/index.html","en/domain/index.html"]+["domain/"+d["slug"]+".html" for d in DATA]
    new_routes=[("en/" if lang=="en" else "")+route for lang in ("zh","en") for route in ["about/","history/"]]+[project_route(p["slug"],lang) for p in ALL_PROJECTS for lang in ("zh","en")]
    pages += [route+"index.html" for route in new_routes]
    assert set(pages)=={str(p.relative_to(root)) for p in root.rglob("*.html")}, "Unexpected or missing page"
    for path in pages:
        page=root/path; html=page.read_text(); doc=HTML(html); assert len(doc.find("h1"))==1, path
        assert html.count(COPYRIGHT)==1 and len(doc.find("span",id="copyright-year"))==1, path
        ids=[a["id"] for _,a in doc.tags if "id" in a];assert len(ids)==len(set(ids)),path
        lang="en" if path.startswith("en/") else "zh-CN"; assert doc.find("html",lang=lang),path
        robots=doc.find("meta",name="robots")[0]["content"]
        assert ("noindex" in robots)==(preview or path=="404.html"),path
        if path!="404.html":
            loc=DOMAIN+"/"+path.removesuffix("index.html")
            assert doc.find("link",rel="canonical",href=loc)
            if not (path.startswith("domain/") and path!="domain/index.html"):
                assert {a["hreflang"] for a in doc.find("link",rel="alternate")}=={"zh-CN","en","x-default"}
            assert doc.find("meta",property="og:url",content=loc)
            assert doc.find("meta",property="og:image",content=DOMAIN+"/assets/share.png")
        for tag,a in doc.tags:
            if tag not in ("a","link","img","script"): continue
            ref=a.get("href",a.get("src",""))
            if not ref or ref.startswith(("https:","mailto:")): continue
            u=urlsplit(ref); target=(root/unquote(u.path.lstrip("/"))) if u.path.startswith("/") else (page.parent/unquote(u.path) if u.path else page)
            if target.is_dir(): target=target/"index.html"
            assert target.is_file(),(path,ref,target)
            if u.fragment:
                other=HTML(target.read_text());assert any(x.get("id")==u.fragment for _,x in other.tags),(path,ref)
        if path in ("index.html","en/index.html"):
            assert [a["href"] for a in doc.find("a",**{"class":"flagship-copy"})+doc.find("a",**{"class":"project-link"})]==["projects/"+p["slug"]+"/" for p in PROJECTS]
            assert len(PROJECTS)==7
            prefix="../" if lang=="en" else ""
            assert [a["href"] for a in doc.find("a",**{"class":"domain"})]==[prefix+"domain/"+slug+".html" for _,slug,_,_ in ASSET_DOMAINS]
            assert doc.find("a",href="projects/domains/") and doc.find("a",href="domain/")
            assert [a["href"] for a in doc.find("a",**{"class":"family-link"})]==["projects/"+slug+"/" for slug in OPENAA_SLUGS]
            assert doc.find("a",href="mailto:"+EMAIL)
            assert any(a.get("id")=="brands" for _,a in doc.tags)
            assert len([a for t,a in doc.tags if t=="article" and "featured" in a.get("class","").split()])==1
            assert len([a for t,a in doc.tags if t=="article" and "project" in a.get("class","").split()])==7
        if path in [project_route(p["slug"],lang)+"index.html" for p in ALL_PROJECTS for lang in ("zh","en")]:
            slug=path.split("/")[-2]; p=next(p for p in ALL_PROJECTS if p["slug"]==slug)
            visits=doc.find("a",**{"class":"button primary official-link"})
            assert len(visits)==2 and all(a["href"]==p["url"] for a in visits),path
            assert all(doc.find("section",id=id) for id in ["overview","mission","audience","features","approach","direction"]),path
            assert len(doc.find("li"))==len(p["features"]),path
            assert doc.find("meta",name="description",content=p["summary"]["en" if lang=="en" else "zh"]),path
            assert all(not a["href"].startswith("https:") for a in doc.find("a",**{"class":"profile-card"})),path
    assert (root/"assets/share.png").read_bytes()[:8]==b"\x89PNG\r\n\x1a\n"
    assert (root/".nojekyll").is_file()
    ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls={x.text for x in ET.parse(root/"sitemap.xml").findall("s:url/s:loc",ns)}
    assert urls=={DOMAIN+"/",DOMAIN+"/en/",DOMAIN+"/privacy/",DOMAIN+"/en/privacy/",DOMAIN+"/domain/",DOMAIN+"/en/domain/"}|{DOMAIN+"/domain/"+d["slug"]+".html" for d in DATA}|{DOMAIN+"/"+route for route in new_routes}
    assert len(DATA)==22 and len({d["slug"] for d in DATA})==22 and sum(len(d["name"].split(" / ")) for d in DATA)==31
    for path in ("domain/index.html","en/domain/index.html"):
        doc=HTML((root/path).read_text()); assert len([a for t,a in doc.tags if t=="article" and a.get("class")=="catalog-card"])==len(DATA)
    assert ("Disallow: /" in (root/"robots.txt").read_text())==preview

vendor=ROOT/"src/vendor/openaa-ui"
lock=json.loads((vendor/"lock.json").read_text())
for path,sha in lock["sha256"].items():
    assert hashlib.sha256((vendor/path).read_bytes()).hexdigest()==sha,path
assert len(ALL_PROJECTS)==19 and len({p["slug"] for p in ALL_PROJECTS})==19
assert len({p["url"] for p in ALL_PROJECTS})==19
for p in ALL_PROJECTS:
    assert p["source"].startswith("https://github.com/")
    for k in ("name","category","summary","mission","background","audience","future"):
        assert set(p[k])=={"zh","en"} and all(p[k].values()),(p["slug"],k)
    assert len(p["features"])>=3 and all(set(f)=={"zh","en","detail"} and all(f.values()) and set(f["detail"])=={"zh","en"} and all(f["detail"].values()) for f in p["features"])
    for key in ("mission_detail","approach","direction_detail"):
        assert set(p[key])=={"zh","en"} and all(p[key].values())
    for key in ("overview_paragraphs","use_cases"):
        assert len(p[key])>=(1 if key=="overview_paragraphs" else 2) and all(set(x)=={"zh","en"} and all(x.values()) for x in p[key])
    for lang in ("zh","en"):
        full=[p[k][lang] for k in ("background","audience","mission_detail","approach","future","direction_detail")]+[x[lang] for k in ("overview_paragraphs","use_cases") for x in p[k]]+[f["detail"][lang] for f in p["features"]]
        if lang=="zh": assert sum(len(x) for x in full)>=(480 if p["parent"] is None else 360),p["slug"]
        else: assert sum(len(x.split()) for x in full)>=180,p["slug"]
    assert p["parent"] is None or p["parent"] in {p["slug"] for p in PROJECTS}
check(ROOT/"docs")
with TemporaryDirectory() as temp:
    out=Path(temp)/"production";build(out)
    generated={p.relative_to(out):p.read_bytes() for p in out.rglob("*") if p.is_file()}
    committed={p.relative_to(ROOT/"docs"):p.read_bytes() for p in (ROOT/"docs").rglob("*") if p.is_file()}
    # Pages writes the domain file when a custom domain is configured; it is not generated.
    cname=committed.pop(Path("CNAME"),None)
    if cname is not None:
        assert cname.decode("utf-8").strip()==urlsplit(DOMAIN).hostname,"Unexpected Pages custom domain"
    assert generated==committed,"Run python build.py and commit generated docs/"
    pre=Path(temp)/"preview";build(pre,True);check(pre,True)
print("PASS: all 71 pages including 38 bilingual project profiles, 4 about/history pages and 22 legacy domain detail pages, local links/anchors, language, SEO, privacy, assets, sitemap, preview noindex, reproducible build")
