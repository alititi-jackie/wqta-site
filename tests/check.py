"""Dependency-free structural tests and generated-output freshness check."""
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit, unquote
import sys, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from build import build
from src.content import DOMAIN, EMAIL, COPYRIGHT, PROJECTS, OPENAA_SITES, ASSET_DOMAINS, DOMAIN_GALLERY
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
            if tag not in ("a","link","img"): continue
            ref=a.get("href",a.get("src",""))
            if not ref or ref.startswith(("https:","mailto:")): continue
            u=urlsplit(ref); target=(root/unquote(u.path.lstrip("/"))) if u.path.startswith("/") else (page.parent/unquote(u.path) if u.path else page)
            if target.is_dir(): target=target/"index.html"
            assert target.is_file(),(path,ref,target)
            if u.fragment:
                other=HTML(target.read_text());assert any(x.get("id")==u.fragment for _,x in other.tags),(path,ref)
        if path in ("index.html","en/index.html"):
            assert [a["href"] for a in doc.find("a",**{"class":"flagship-copy"})+doc.find("a",**{"class":"project-link"})]==[p["url"] for p in PROJECTS]
            assert len(PROJECTS)==7
            prefix="../" if lang=="en" else ""
            assert [a["href"] for a in doc.find("a",**{"class":"domain"})]==[prefix+"domain/"+slug+".html" for _,slug,_,_ in ASSET_DOMAINS]
            assert doc.find("a",href=DOMAIN_GALLERY) and doc.find("a",href="domain/")
            assert [a["href"] for a in doc.find("a",**{"class":"family-link"})]==[link for _,_,link in OPENAA_SITES]
            assert doc.find("a",href="mailto:"+EMAIL)
            assert any(a.get("id")=="brands" for _,a in doc.tags)
            assert len([a for t,a in doc.tags if t=="article" and "featured" in a.get("class","").split()])==1
            assert len([a for t,a in doc.tags if t=="article" and "project" in a.get("class","").split()])==7
    assert (root/"assets/share.png").read_bytes()[:8]==b"\x89PNG\r\n\x1a\n"
    assert (root/".nojekyll").is_file()
    ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls={x.text for x in ET.parse(root/"sitemap.xml").findall("s:url/s:loc",ns)}
    assert urls=={DOMAIN+"/",DOMAIN+"/en/",DOMAIN+"/privacy/",DOMAIN+"/en/privacy/",DOMAIN+"/domain/",DOMAIN+"/en/domain/"}|{DOMAIN+"/domain/"+d["slug"]+".html" for d in DATA}
    assert len(DATA)==23 and len({d["slug"] for d in DATA})==23
    for path in ("domain/index.html","en/domain/index.html"):
        doc=HTML((root/path).read_text()); assert len([a for t,a in doc.tags if t=="article" and a.get("class")=="catalog-card"])==23
    assert ("Disallow: /" in (root/"robots.txt").read_text())==preview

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
print("PASS: all 30 pages including 23 legacy domain detail pages, local links/anchors, language, SEO, privacy, assets, sitemap, preview noindex, reproducible build")
