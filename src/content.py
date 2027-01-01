DOMAIN = "https://wqta.com"
EMAIL = "323748@gmail.com"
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
    dict(name="OneGoBuy", mark="OG", color="ogb", category_zh="购物导航", category_en="Shopping directory", url="https://onegobuy.com/", zh="一站式购物导航与消费入口。", en="A one-stop shopping directory and starting point for everyday purchases."),
    dict(name="NumberMobi", mark="NM", color="num", category_zh="手机靓号", category_en="Mobile numbers", url="https://number.openaa.com/", sub="OpenAA Number", zh="美国手机靓号展示及相关服务。", en="A showcase of memorable U.S. mobile numbers and related services."),
    dict(name="OpenAA Domains", mark="AD", color="dom", category_zh="数字品牌资产", category_en="Digital brands", url="https://domains.openaa.com/", zh="精品域名与数字品牌资产展示。", en="A showcase of premium domains and digital brand assets."),
]
DOMAINS = [
    ("wqta.com", DOMAIN + "/", "独立开发品牌", "Independent development"),
    ("openaa.com", "https://openaa.com/", "美国华人生活", "Community platform"),
    ("onegobuy.com", "https://onegobuy.com/", "购物导航", "Shopping directory"),
    ("numbermobi.com", "https://number.openaa.com/", "手机靓号", "Mobile numbers"),
    ("opendtv.com", "https://opendtv.com/", "视频与电视", "Video & TV"),
]
DIRECTIONS = [
    ("web", "Web Development", "网站与网页应用开发", "Websites and web applications."),
    ("ai", "AI & Automation", "人工智能与自动化", "Artificial intelligence and automation."),
    ("product", "Digital Products", "实用数字产品与工具", "Practical digital products and tools."),
    ("brand", "Brand & Domains", "数字品牌与域名建设", "Digital brands and domain development."),
]
COPY = {
    "zh": dict(lang="zh-CN", title="WQTA.COM｜独立数字产品开发与项目展示", desc="WQTA — 低调做事，提前布局。专注网站开发、人工智能、自动化及数字品牌建设，创造简单、可靠、实用的数字产品。",
        projects="精选项目", projectnav="项目", brands="核心数字品牌", brandnav="品牌", projectintro="从真实需求出发，持续建设简单、实用、值得长期使用的数字产品。", brandintro="连接正在建设的产品与数字品牌。", moredomains="查看全部域名", featured="核心项目", family="OpenAA 系列网站", abouttitle="把想法变成有用的产品。", contacttitle="让好的想法成为现实。", about="关于 WQTA", aboutnav="关于", contact="联系", directions="开发方向", explore="探索项目", learn="了解 WQTA", visit="访问网站", privacy="隐私政策", skip="跳至主要内容",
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
        projects="Selected projects", projectnav="Projects", brands="Digital brands", brandnav="Brands", projectintro="Built around real needs, with a focus on useful products that last.", brandintro="Connecting active projects and digital brands.", moredomains="Explore all domains", featured="Flagship project", family="OpenAA websites", abouttitle="Build things that are useful.", contacttitle="Let’s build something useful.", about="About WQTA", aboutnav="About", contact="Contact", directions="Development focus", explore="Explore projects", learn="About WQTA", visit="Visit website", privacy="Privacy policy", skip="Skip to main content",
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
