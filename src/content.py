DOMAIN = "https://wqta.com"
EMAIL = "323748@gmail.com"
# One copyright line for all pages, with a static fallback when JavaScript is disabled.
COPYRIGHT = (
    '<span>© <span id="copyright-year">2027</span> WQTA.COM. All rights reserved.</span>'
    '<script>document.getElementById("copyright-year").textContent=new Date().getFullYear();</script>'
)
# OpenAA UI sites.json is the authoritative public family-menu list.
# Keep this build-time snapshot in its original order; no runtime cross-site dependency.
OPENAA_SITES = [
    ("OpenAA", "OpenAA", "https://openaa.com/"),
    ("Go搜索", "Go Search", "https://go.openaa.com/"),
    ("EN英语", "EN English", "https://en.openaa.com/"),
    ("Nav导航", "Nav Directory", "https://nav.openaa.com/"),
    ("DMV题库", "DMV Practice", "https://dmv.openaa.com/"),
    ("Tools工具", "Tools", "https://tools.openaa.com/"),
    ("Box百宝箱", "Box Toolbox", "https://box.openaa.com/"),
    ("Number手机靓号", "Number", "https://number.openaa.com/"),
]
PROJECTS = [
    dict(name="OpenAA", mark="OA", color="oaa", featured=True, category_zh="美国华人生活平台", category_en="Community platform", url="https://openaa.com/", zh="面向美国华人的生活服务与实用信息平台，涵盖求职、住房、生活导航和实用工具。", en="A practical community resource for Chinese Americans, covering jobs, housing, everyday information and useful tools."),
    dict(name="冯氏族谱", name_en="Feng Genealogy", mark="冯", color="feng", category_zh="数字文化", category_en="Digital heritage", url="https://fengshizupu.com/", zh="各地冯氏族谱、数字化查阅与寻根资讯。", en="Digitized Feng family genealogies, regional archives and family history."),
    dict(name="OpenDTV", mark="TV", color="tv", category_zh="视频与电视", category_en="Video & TV", url="https://opendtv.com/", zh="全球精选视频、电视直播入口及实用观看指南。", en="Curated global videos, TV links and practical viewing guides."),
    dict(name="OpenOMG", mark="OMG", color="omg", category_zh="精彩发现", category_en="Discoveries", url="https://openomg.com/", zh="探索自然奇观、科技发现、人文与全球趣闻。", en="Discover remarkable nature, science, culture and stories from around the world."),
    dict(name="Hello New York", mark="NY", color="ny", category_zh="城市生活", category_en="City life", url="https://hellonewyork.org/", zh="纽约生活指南、实用资讯与美国华人生活入口。", en="Practical New York guides and resources for Chinese Americans."),
    dict(name="OneGoBuy", mark="OG", color="ogb", category_zh="购物导航", category_en="Shopping", url="https://onegobuy.com/", zh="中美电商、品牌与日常购物的一站式导航。", en="A one-stop directory for U.S. and Chinese shopping platforms and brands."),
    dict(name="China BSR", mark="BSR", color="bsr", category_zh="公益科普", category_en="Public education", url="https://chinabsr.org/", zh="独立非官方公益信息平台，分享民间救援故事与救援文化。", en="An independent, unofficial public-interest site sharing rescue stories and awareness."),
]
# A curated selection from the existing legacy catalog, not duplicate project links.
ASSET_DOMAINS = [
    ("meihuaren.com", "meihuaren", "华人生活品牌", "Chinese community brand"),
    ("elale.com", "elale", "简约生活品牌", "Lifestyle brand"),
    ("helloku.com", "helloku", "数字产品品牌", "Digital product brand"),
    ("seekroam.com", "seekroam", "旅行与探索品牌", "Travel and discovery brand"),
]
DOMAIN_GALLERY = "https://domains.openaa.com/"
DIRECTIONS = [
    ("web", "Web Development", "网站与网页应用开发", "Websites and web applications."),
    ("ai", "AI & Automation", "人工智能与自动化", "Artificial intelligence and automation."),
    ("product", "Digital Products", "实用数字产品与工具", "Practical digital products and tools."),
    ("brand", "Brand & Domains", "数字品牌与域名建设", "Digital brands and domain development."),
]
COPY = {
    "zh": dict(lang="zh-CN", title="WQTA.COM｜独立数字产品开发与项目展示", desc="WQTA — 低调做事，提前布局。专注网站开发、人工智能、自动化及数字品牌建设，创造简单、可靠、实用的数字产品。",
        projects="精选项目", projectnav="项目", brands="数字品牌与域名资产", brandnav="品牌", projectintro="从真实需求出发，持续建设简单、实用、值得长期使用的数字产品。", brandintro="展示精品域名及数字品牌创意，探索长期价值。", moredomains="查看全部域名", domain_gallery="访问 OpenAA 域名馆", asset_note="", featured="核心项目", family="OpenAA 系列网站", abouttitle="把想法变成有用的产品。", contacttitle="让好的想法成为现实。", about="关于 WQTA", aboutnav="关于", contact="联系", directions="开发方向", explore="探索项目", learn="了解 WQTA", visit="访问网站", privacy="隐私政策", skip="跳至主要内容",
        tagline="低调做事，提前布局。", intro="专注网站开发、人工智能、自动化及数字品牌建设，创造简单、可靠、实用的数字产品。",
        aboutbody="WQTA 是一个专注于实用数字产品的独立开发品牌。我们相信好的技术应该简单、可靠，并能解决实际生活中的问题。通过网站、人工智能、自动化和实用工具，持续探索及建设具有长期价值的数字产品。",
        contactbody="欢迎交流网站开发、AI、数字产品与品牌合作。", privacydesc="了解 WQTA.COM 如何处理访问、电子邮件和外部链接涉及的信息。",
        missing="页面未找到", missingbody="该页面可能已经移动或不存在。", home="返回首页",
        sections=[
            ("网站及信息收集", "WQTA.COM 是静态项目展示网站，没有注册、登录、联系表单或网站自建数据库。本站不主动设置 Cookie，不嵌入第三方分析或广告追踪脚本。"),
            ("托管服务", "网站由 GitHub Pages 托管。托管服务可能为提供服务、安全和维护而处理 IP 地址、浏览器信息等访问日志，适用其隐私政策。"),
            ("电子邮件", "如果您通过电子邮件主动联系 WQTA，我们可能处理您的邮箱地址及您提供的信息，以回复您的咨询或进行相关交流。请勿发送不必要的敏感信息。"),
            ("外部网站", "项目链接会带您离开 WQTA.COM。外部网站适用各自的隐私政策，本站不控制其数据处理方式。"),
            ("联系与更新", "如有隐私问题，请通过下方电子邮箱联系。本站功能变化时，本政策将相应更新。"),
        ]),
    "en": dict(lang="en", title="WQTA.COM | Independent Digital Products & Projects", desc="WQTA — Work Quietly, Think Ahead. Building simple, reliable, practical digital products across the web, AI, automation and digital brands.",
        projects="Selected projects", projectnav="Projects", brands="Digital brands & domains", brandnav="Brands", projectintro="Built around real needs, with a focus on useful products that last.", brandintro="Selected domain names and digital brand ideas with long-term potential.", moredomains="Explore all domains", domain_gallery="Visit OpenAA Domains", asset_note="Domain detail pages are available in Chinese.", featured="Flagship project", family="OpenAA websites", abouttitle="Build things that are useful.", contacttitle="Let’s build something useful.", about="About WQTA", aboutnav="About", contact="Contact", directions="Development focus", explore="Explore projects", learn="About WQTA", visit="Visit website", privacy="Privacy policy", skip="Skip to main content",
        tagline="", intro="Focused on web development, AI, automation and digital brands. Creating simple, reliable and practical digital products.",
        aboutbody="WQTA is an independent development brand focused on practical digital products. We believe good technology should be simple, reliable and solve real problems. Through websites, AI, automation and useful tools, we keep exploring and building digital products with lasting value.",
        contactbody="Let's connect about web development, AI, digital products and brand collaboration.", privacydesc="Learn how WQTA.COM handles visits, email communications and external links.",
        missing="Page not found", missingbody="This page may have moved or no longer exist.", home="Back to home",
        sections=[
            ("Website and information collection", "WQTA.COM is a static project showcase with no accounts, sign-in, contact form or site-owned database. This site does not set cookies or include third-party analytics or advertising tracking scripts."),
            ("Hosting", "The site is hosted by GitHub Pages. The hosting provider may process IP addresses, browser information and other access logs for service delivery, security and maintenance, subject to its privacy statement."),
            ("Email", "If you contact WQTA by email, we may process your email address and information you choose to share to respond to your inquiry or related communications. Please avoid sending unnecessary sensitive information."),
            ("External websites", "Project links take you away from WQTA.COM. External websites have their own privacy policies, and WQTA does not control their data handling."),
            ("Contact and updates", "For privacy questions, contact the email address below. This policy will be updated when site functionality changes."),
        ]),
}
