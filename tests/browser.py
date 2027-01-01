"""Real Chromium checks at the required viewport widths; screenshots for review."""
from pathlib import Path
from datetime import datetime
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.content import OPENAA_SITES, PROJECTS, ASSET_DOMAINS, ALL_PROJECTS, OPENAA_SLUGS, project_route
results=ROOT/"test-results";results.mkdir(exist_ok=True)
class Handler(SimpleHTTPRequestHandler):
    def send_error(self, code, message=None, explain=None):
        if code == 404:
            data=(ROOT/"docs/404.html").read_bytes()
            self.send_response(404);self.send_header("Content-Type","text/html; charset=utf-8");self.end_headers();self.wfile.write(data)
        else: super().send_error(code,message,explain)
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Handler,directory=str(ROOT/"docs")))
Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for width,height in [(320,800),(390,844),(768,1024),(1280,900),(1440,900)]:
            page=browser.new_page(viewport={"width":width,"height":height},device_scale_factor=1,reduced_motion="reduce")
            errors=[];page.on("pageerror",lambda err: errors.append(str(err)))
            for route,label in [("/","zh"),("/en/","en"),("/privacy/","privacy-zh"),("/en/privacy/","privacy-en"),("/not-a-page/","404"),("/domain/","domains-zh"),("/en/domain/","domains-en"),("/domain/jozl.html","domain-jozl"),("/domain/openaa.html","domain-openaa"),("/domain/18hub-vip.html","domain-18hub"),("/projects/openaa/","project-openaa-zh"),("/en/projects/openaa/","project-openaa-en"),("/projects/fengshizupu/","project-feng"),("/en/projects/hello-new-york/","project-ny-en"),("/about/","about-zh"),("/en/about/","about-en"),("/history/","history-zh"),("/en/history/","history-en")]:
                response=page.goto(base+route);assert response.status==(404 if label=="404" else 200)
                assert page.locator("h1").is_visible()
                year=page.evaluate("new Date().getFullYear()")
                assert page.locator(".footer-inner > span").inner_text()==f"© {year} WQTA.COM. All rights reserved."
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),(width,route,"overflow")
                assert page.locator("nav").is_visible()
                for a in page.locator("nav a:visible").all():
                    box=a.bounding_box();assert box and box["x"]>=0 and box["x"]+box["width"]<=width+1,(width,route,"nav")
                if label in ("zh","en"):
                    assert page.locator(".project").count()==7
                    projects=page.locator(".project")
                    for tile,project in zip(projects.all(),PROJECTS):
                        name=project.get("name_en",project["name"]) if label=="en" else project["name"]
                        assert tile.locator("h3").inner_text()==name
                        assert tile.locator(".flagship-copy, .project-link").get_attribute("href")=="projects/"+project["slug"]+"/"
                        box=tile.bounding_box()
                        assert box and box["x"]>=0 and box["x"]+box["width"]<=width+1
                    assert page.locator("#brands .domain").count()==len(ASSET_DOMAINS)
                    assert page.locator("#brands a[href='projects/domains/']").is_visible()
                    assert page.locator("#brands a[href='domain/']").is_visible()
                    columns=page.locator(".projects").evaluate("(el)=>getComputedStyle(el).gridTemplateColumns.split(' ').length")
                    assert columns==(1 if width<=360 else 2 if width<=680 else 3)
                    family=page.locator(".family-link")
                    assert family.count()==len(OPENAA_SITES)==8
                    for link,slug,(zh,en,url) in zip(family.all(),OPENAA_SLUGS,OPENAA_SITES):
                        assert link.is_visible() and link.get_attribute("href")=="projects/"+slug+"/"
                        assert link.inner_text()==(zh if label=="zh" else en)
                        box=link.bounding_box()
                        assert box and box["height"]>=43 and box["x"]>=0 and box["x"]+box["width"]<=width+1
                    # Home -> local profile -> actual official website link.
                    family.nth(3).click()
                    expected=base+"/"+project_route(OPENAA_SLUGS[3],label)
                    assert page.url==expected
                    assert page.locator(".official-link").first.get_attribute("href")==OPENAA_SITES[3][2]
                    page.route("https://**/*",lambda r:r.fulfill(body="Destination",content_type="text/plain"))
                    page.locator(".official-link").first.click()
                    assert page.url==OPENAA_SITES[3][2]
                    page.unroute("https://**/*")
                    page.goto(base+route)
                    page.locator("nav a").first.click();assert page.evaluate("location.hash")=="#projects"
                    assert page.locator("#projects").bounding_box()["y"]>=0
                    page.goto(base+route)
                    page.locator("nav .lang").click();assert page.locator("html").get_attribute("lang")==("en" if label=="zh" else "zh-CN")
                    page.goto(base+route)
                    assert page.locator(".email").get_attribute("href")=="mailto:323748@gmail.com"
                if label.startswith("domains-"):
                    assert page.locator(".catalog-card:visible").count()==23
                    page.locator("#domain-search").fill("openaa")
                    assert 0<page.locator(".catalog-card:visible").count()<23
                    page.locator("#domain-search").fill("")
                    page.locator("[data-filter=shopping]").click()
                    assert 0<page.locator(".catalog-card:visible").count()<23
                    page.locator("[data-filter=all]").click()
                    assert page.locator(".catalog-card:visible").count()==23
                page.screenshot(path=str(results/f"{label}-{width}.png"),full_page=True)
            # Every project is checked on narrow mobile and desktop; representative pages have screenshots above.
            if width in (320,1440):
                for project in ALL_PROJECTS:
                    for lang in ("zh","en"):
                        route=project_route(project["slug"],lang)
                        page.goto(base+"/"+route)
                        assert page.locator("h1").inner_text()==project["name"][lang]
                        assert page.locator(".official-link").first.get_attribute("href")==project["url"]
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),(width,route)
                        assert page.locator("[data-share]").is_visible()
                        page.locator(".lang").click()
                        assert page.url==base+"/"+project_route(project["slug"],"en" if lang=="zh" else "zh")
            assert not errors,errors
            page.close()
        page=browser.new_page(viewport={"width":320,"height":800})
        page.clock.set_fixed_time(datetime(2030,6,1))
        page.goto(base+"/")
        assert page.locator(".footer-inner > span").inner_text()=="© 2030 WQTA.COM. All rights reserved."
        page.close()
        browser.close()
    print("PASS: Chromium 5 viewport widths, all project profiles and representative pages, navigation, language switch, overflow, 404, email and screenshots")
finally:
    server.shutdown()
