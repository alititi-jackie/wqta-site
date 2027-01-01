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
# Regression: card backgrounds and foregrounds must never change on hover or
# keyboard focus. The nested family links must not highlight the flagship.
def card_style(card):
    return card.evaluate('''el => {
        const s=getComputedStyle(el);
        return {background:s.backgroundColor, border:s.borderColor,
                radius:s.borderRadius, transform:s.transform,
                shadow:s.boxShadow,
                colors:[el,...el.querySelectorAll('h2,h3,h4,p,span,strong,a')].map(x=>getComputedStyle(x).color)};
    }''')

def assert_highlight(page, card, target, label, mode="hover"):
    page.mouse.move(0,0)
    page.evaluate('document.activeElement.blur()')
    before=card_style(card)
    if mode=="hover":
        target.hover()
    else:
        page.keyboard.press("Tab")
        target.focus()
        assert target.evaluate("el=>el.matches(':focus-visible')"),label
    after=card_style(card)
    assert after["border"]=="rgb(113, 157, 255)",(label,mode,before,after)
    assert {k:v for k,v in before.items() if k!="border"}=={k:v for k,v in after.items() if k!="border"},(label,mode,before,after)
    if mode=="focus":
        assert target.evaluate("el=>getComputedStyle(el).outlineStyle")!="none",label
    page.mouse.move(0,0)
    page.evaluate('document.activeElement.blur()')
    assert card_style(card)==before,(label,mode,"resting style not restored")

def interaction_checks(browser):
    page=browser.new_page(viewport={"width":1440,"height":900},reduced_motion="reduce")
    for prefix in ("","en/"):
        page.goto(base+"/"+prefix)
        assert page.evaluate("matchMedia('(hover:hover) and (pointer:fine)').matches")
        flagship=page.locator(".featured")
        assert card_style(flagship)["background"]=="rgb(16, 27, 53)"
        for mode in ("hover","focus"):
            assert_highlight(page,flagship,flagship.locator(".flagship-copy"),"flagship",mode)
            for card in page.locator(".project:not(.featured)").all():
                assert_highlight(page,card,card.locator(".project-link"),"project",mode)
            for link in flagship.locator(".family-link").all():
                parent_before=card_style(flagship)
                if mode=="hover": link.hover()
                else:
                    page.keyboard.press("Tab")
                    link.focus()
                    assert link.evaluate("el=>el.matches(':focus-visible')")
                assert card_style(flagship)==parent_before,("family parent",mode)
                page.mouse.move(0,0)
                page.evaluate('document.activeElement.blur()')
                assert_highlight(page,link,link,"family",mode)
            for card in page.locator("#brands .domain").all():
                assert_highlight(page,card,card,"homepage domain",mode)
        flagship.locator(".flagship-copy").hover()
        page.screenshot(path=str(results/f"flagship-hover-{prefix.replace('/','') or 'zh'}.png"))
        page.goto(base+"/"+prefix+"projects/openaa/")
        for mode in ("hover","focus"):
            for card in page.locator(".profile-card").all():
                assert_highlight(page,card,card,"related project",mode)
        page.goto(base+"/"+prefix+"domain/")
        card=page.locator(".catalog-card").first
        for mode in ("hover","focus"):
            for target in card.locator("a,button").all():
                assert_highlight(page,card,target,"domain catalog",mode)
    page.goto(base+"/domain/jozl.html")
    for mode in ("hover","focus"):
        for card in page.locator(".detail-related .domain").all():
            assert_highlight(page,card,card,"related domain",mode)
    page.close()
    touch=browser.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,reduced_motion="reduce")
    touch.goto(base+"/")
    assert not touch.evaluate("matchMedia('(hover:hover) and (pointer:fine)').matches")
    card=touch.locator(".featured")
    before=card_style(card)
    card.locator(".flagship-copy").hover()
    assert card_style(card)==before,"touch-only hover"
    card.locator(".flagship-copy").tap()
    touch.wait_for_url(base+"/projects/openaa/",wait_until="domcontentloaded")
    touch.go_back(wait_until="domcontentloaded")
    touch.wait_for_url(base+"/",wait_until="domcontentloaded")
    assert card_style(touch.locator(".featured"))==before,"touch-only return"
    touch.close()

try:
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for width,height in [(320,800),(390,844),(768,1024),(1280,900),(1440,900)]:
            page=browser.new_page(viewport={"width":width,"height":height},device_scale_factor=1,reduced_motion="reduce")
            errors=[];page.on("pageerror",lambda err: errors.append(str(err)))
            for route,label in [("/","zh"),("/en/","en"),("/privacy/","privacy-zh"),("/en/privacy/","privacy-en"),("/not-a-page/","404"),("/domain/","domains-zh"),("/en/domain/","domains-en"),("/domain/jozl.html","domain-jozl"),("/domain/openaa.html","domain-openaa"),("/domain/yigoto.html","domain-yigoto"),("/projects/openaa/","project-openaa-zh"),("/en/projects/openaa/","project-openaa-en"),("/projects/fengshizupu/","project-feng"),("/en/projects/hello-new-york/","project-ny-en"),("/about/","about-zh"),("/en/about/","about-en"),("/history/","history-zh"),("/en/history/","history-en")]:
                response=page.goto(base+route);assert response.status==(404 if label=="404" else 200)
                assert page.locator("h1").is_visible()
                year=page.evaluate("new Date().getFullYear()")
                assert page.locator(".footer-inner > span").inner_text()==f"© {year} WQTA.COM. All rights reserved."
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),(width,route,"overflow")
                assert page.locator("nav").is_visible()
                assert page.locator("nav .nav-go").is_visible()
                assert page.locator("nav .nav-go").get_attribute("href")=="https://go.openaa.com/"
                assert page.locator('.footer a[href="https://go.openaa.com/"]').count()==1
                header_height=60
                assert abs(page.locator(".top-inner").bounding_box()["height"]-header_height)<1,(width,route,"header height")
                assert page.evaluate("getComputedStyle(document.documentElement).scrollPaddingTop")==f"{header_height+12}px",(width,route,"anchor padding")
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
                    assert page.locator("#projects").bounding_box()["y"]>=page.locator(".top").bounding_box()["height"],(width,route,"anchor obscured by header")
                    page.goto(base+route)
                    page.locator("nav .lang").click();assert page.locator("html").get_attribute("lang")==("en" if label=="zh" else "zh-CN")
                    page.goto(base+route)
                    assert page.locator(".email").get_attribute("href")=="mailto:323748@gmail.com"
                if label.startswith("domains-"):
                    assert page.locator(".catalog-card:visible").count()==22
                    page.locator("#domain-search").fill("openaa")
                    assert 0<page.locator(".catalog-card:visible").count()<22
                    page.locator("#domain-search").fill("")
                    page.locator("[data-filter=shopping]").click()
                    assert 0<page.locator(".catalog-card:visible").count()<22
                    page.locator("[data-filter=all]").click()
                    assert page.locator(".catalog-card:visible").count()==22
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
        interaction_checks(browser)
        browser.close()
    print("PASS: Chromium 5 viewport widths, all project profiles and representative pages, navigation, language switch, overflow, 404, email, card mouse/keyboard/touch states and screenshots")
finally:
    server.shutdown()
