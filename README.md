# WQTA.COM
**Work Quietly, Think Ahead.** · 低调做事，提前布局。

独立数字产品与项目展示入口。与 JOZL、OpenAA 的仓库和部署完全独立。

## 开发
- `src/content.py`：中英文字段、联系方式、项目统一配置。项目简介及中英字段来自 `src/data/projects.json`，新增项目以该数据为唯一入口。
- `src/style.css`：共用响应式样式；`src/*.svg`：品牌图形；`src/share.png`：社交分享图（1200×630）。
- `build.py`：无第三方依赖的 Python 静态生成器。
- `docs/`：生成后提交的静态网站，GitHub Pages 直接发布，少量本地原生 JS，无数据库、登录、追踪脚本或付费依赖。

```sh
python build.py
python tests/check.py
python build.py --preview --output .preview
python -m http.server 8000 --directory .preview
```

预览地址 http://localhost:8000/；预览产物带页面 noindex/nofollow、robots 全站禁止抓取。生产 docs 不用于公开 PR 预览。PR 的 Actions artifact 可下载预览及浏览器截图；解压后用静态服务器打开。无需另建可索引的公网预览站。

如需本地执行真实浏览器测试：
```sh
python -m pip install playwright==1.51.0
python -m playwright install chromium
python tests/browser.py
```
测试覆盖 320、390、768、1280、1440px，以及两语言首页、隐私页、404。截图在 test-results/，CI 同时检查生成结果、站内链接、语言、SEO 和预览索引策略。

## 发布步骤（站长验收后）
1. 核对 PR 和浏览器截图，合并 main。GitHub Settings → Pages 选择 Deploy from a branch、main、/docs。
2. 在更改任何 DNS 前查询 wqta.com 和 www.wqta.com 的 A/AAAA/CNAME、MX、TXT、CAA，保存现有记录与 HTTPS/重定向状态，确认无现有业务被影响；只在授权后更改必要的 Web 主机记录，保留邮件等无关记录。
3. 在 GitHub Pages 设置 Custom domain 为 wqta.com；按 GitHub 当时的官方文档配置 apex 及 www，注意验证域名所有权并避免域名接管。Pages 的自定义域名设置可生成 docs/CNAME；将其保留在 main。此次 PR 故意不添加 CNAME，也不更改 Pages 或 DNS 设置。
4. 等待 DNS 和 TLS 生效，启用 Enforce HTTPS。实际验证 https://wqta.com/、/en/、/privacy/、/en/privacy/、/robots.txt、/sitemap.xml、404 HTTP 状态、分享图、www → apex 的永久重定向及 HTTP → HTTPS。
5. 正式站上线后再次检查所有链接和索引状态。仅在另行确认后迁移 JOZL；本项目不会修改 JOZL 或 OpenAA。

## 核查记录
- 公开 JOZL 首页已经核对，沿用其公开邮箱 323748@gmail.com。
- 四条项目链接均在公开站点查到真实内容。NumberMobi 当前访问站点显示为 OpenAA Number / OpenAA 手机靓号，所以卡片兼顾两名称。
- WQTA apex 和 www 在本次公开网页查询中不可访问；当前执行环境的 DNS 查询也未能解析，故正式 DNS/HTTPS 状态不能据此断言，必须在发布前独立验证。
- 隐私政策按静态站及计划 GitHub Pages 托管编写；若实际托管方式或数据处理发生变化应同步更新。

## V2 品牌升级与 JOZL 内容迁移
- 主站中英文同步重做品牌首屏、旗舰项目、开发方向及核心品牌，项目整张卡片可点击。移动端优先。
- 读取 JOZL 仓库原始域名索引与 23 份独立详情（包含曾未在列表显示但仍在旧 sitemap 的 18Hub.vip）；将原介绍、应用方向、品牌建议、相关域名重新整理至 `src/legacy-domains.json`。旧域名名称作为资产本身保留，不再作为网站品牌。
- `/domain/` 及所有 23 个 `/domain/*.html` 沿用原路径，使用 WQTA 共用样式与静态模板。`/en/domain/` 提供英文目录摘要，完整历史介绍保持原中文并明确链接语言。
- 分类搜索、复制、分享仅在域名库使用小型原生 JS；首页仅使用版权年份脚本。原公开邮箱及域名咨询微信保留，站点不提供复杂表单。
- 旧页面的出售、组合购买、价格及过户承诺改为中性的咨询文案，避免把过去的展示当作当前有效的出售承诺；正在使用的域名不列为确定可售。域名馆依然独立，WQTA 可作为旧路径承接入口。
- WQTA 正式域名保持不变。日后 JOZL 迁移应保留路径（/ → WQTA /；/domain/ 与 /domain/*.html → WQTA 对应页面），核验后再处理 301。不修改 JOZL 仓库、DNS 或 OpenAA 系列。

## OpenAA 家族入口
- 首页旗舰卡片的独立入口名单来自 `alititi-jackie/openaa-ui/sites.json`，保持 8 站原顺序及中英文标签。在 `src/content.py` 一处维护静态快照；不在运行时加载 OpenAA 的 CSS/JS，也不修改 OpenAA 仓库。
- 主站入口及每个子站链接独立可点击（无嵌套链接）。Domains 继续独立展示，遵循 OpenAA 家族菜单不列 Domains 的约定。

## 精选项目与数字品牌资产
- 首页按站长确认的顺序展示 OpenAA（旗舰）、冯氏族谱、OpenDTV、OpenOMG、Hello New York、OneGoBuy、China BSR。China BSR 明确为独立非官方公益信息平台；同一品牌的子站、历史备份及内部试用项目不单列。
- 旗舰卡片继续保留 OpenAA 8 个家族菜单入口；NumberMobi 不重复做项目卡片，OpenAA Domains 移至域名资产区。六张独立项目卡片桌面三列、手机两列，360px 以下一列。
- 域名资产区从已有完整目录精选四个非重复项目的域名，链接保留中文原详情，并提供全部域名和 OpenAA 域名馆双入口。中英文首页从一份数据生成，不改变任何旧页面、外部项目或 JOZL 跳转。

## V3 — 独立 WQTA UI 与项目档案
- `src/ui/layout.py` 集中页首、页脚、语言切换、相对链接、SEO、分享元数据；`components.py` 集中按钮、面包屑、标识与正文模块。所有 72 页共用同一文档外壳；WQTA 原有 1200px 版宽、Logo、蓝色令牌和版权格式保留。
- `src/ui/tokens.css`、`src/style.css` 和 `src/ui/profile.css` 在构建时合成单份 CSS，无跨域样式依赖；项目详情与关于/历史模板分别位于 `src/templates/`。新增项目只填 `src/data/projects.json`，不手写 HTML。数据记录实际核查来源，内部档案 URL 不发布到项目页面。
- 首页项目卡、OpenAA 八站入口均进入 WQTA 内部介绍页面；介绍页提供正式网站入口。19 个项目（7 主项目、8 OpenAA 关联项目含 Domains、4 族谱子站）各有双语独立路径。Domains 不添加到八站名单，Number 不重复作为主项目；族谱仍为一品牌多资料库。
- 关于和发展历程独立中英页面，历史日期为可查证的档案及提交节点，不假定创立年份。旧 23 个中文域名介绍及路径完整保留，英文目录仍明确引导中文详情。未确认的项目状态、用户规模、商业承诺及内部项目不公开；项目截图不以模拟截图代替真实页面。
- OpenAA UI 0.26.1 固定来源 `745c197986885a72c1c40d6102735a4cfe2e1f47`，仅复制使用的 actions、toast、feedback 样式及 about/sites 数据，原文件 SHA256 见 `src/vendor/openaa-ui/lock.json`。WQTA 适配文件独立维护，不引入 OpenAA 品牌外壳、反馈、主题、安装或 PWA，不对其仓库做任何写操作。
- 生成：`python build.py`；结构及生产/预览一致性检查：`python tests/check.py`；浏览器检查：`python tests/browser.py`（320/390/768/1280/1440px，全部项目于 320 与 1440 验证，代表性页面截图通过 Actions artifact 下载）。

## V4 — 项目长篇介绍
- 19 个项目的中英文介绍按公开开发档案、项目功能表及网站源码扩充，分别呈现背景、使命、用户与场景、功能价值、建设理念及长期方向；首页摘要不变。
- 统一数据配置保存段落、场景及每项功能的详细解释；长文共用既有详情模板与样式，移动端正文提升至 16px。未来建设目标与现有功能分开，未独立验收的功能不作生产保证。
- 自动检查要求全部项目具备完整双语长文内容与对应章节，避免新增项目时退化为简短卡片。

## 卡片交互规范
- 可点击卡片保持静态背景与文字颜色，统一蓝色边框及入口下划线反馈；不移动、不放大、不加阴影。旗舰卡片左侧入口与家族链接独立响应。
- 鼠标反馈仅在支持悬停的精细指针设备启用，键盘保留焦点轮廓，非交互说明模块无悬停反馈。普通按钮的操作状态保留。
- 浏览器测试覆盖中英文首页、项目详情关联卡片、域名目录和域名详情的悬停、键盘焦点及触屏回归。

## 公共页首高度
- 电脑、平板及手机页首内容区统一 60px；另有原 1px 分隔线。
- `--header-height` 与 `--anchor-gap` 统一控制公共页首及吸顶锚点偏移，定位预留 72px。保留 Logo、导航字号、间距及吸顶行为。

### Domain inventory (2027-01-01)

The owner-approved 22 groups / 31 names are recorded in `src/domain-inventory.json`. Update the matching OpenAA Domains inventory together; the catalog checks enforce group order and exact names.
