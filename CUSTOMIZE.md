# 业务配置指南

先用样例验证口径。汇率和界面位置仅作历史示例，使用时请核对当期数据。

## 〇、市场参数表（东南亚六国）

所有 skill 里跟「国家」有关的东西就这几项。换市场时先在这张表里查好，再按下面各 skill 的说明填进去。

| 市场 | 货币 | 符号 | 1 人民币 ≈ | 时区 | 卖家后台域名 | 数字写法 |
|---|---|---|---|---|---|---|
| 越南 VN | VND | ₫ đ | 3,891 | UTC+7 | seller-vn.tiktok.com | 点=千分位，逗号=小数（`1.234.567` / `4,13`） |
| 泰国 TH | THB | ฿ | 4.5 | UTC+7 | seller-th.tiktok.com | 逗号=千分位，点=小数（`1,234.50`） |
| 印尼 ID | IDR | Rp | 2,250 | UTC+7 | seller-id.tiktok.com | 点=千分位，逗号=小数；缩写 rb=千 jt=百万 |
| 马来西亚 MY | MYR | RM | 0.6 | UTC+8 | seller-my.tiktok.com | 逗号=千分位，点=小数 |
| 菲律宾 PH | PHP | ₱ | 8.0 | UTC+8 | seller-ph.tiktok.com | 逗号=千分位，点=小数 |
| 新加坡 SG | SGD | S$ | 0.18 | UTC+8 | seller-sg.tiktok.com | 逗号=千分位，点=小数 |

汇率是写文档时的参考值，正式出数务必用当日实时汇率。**数字写法那一列最容易踩坑**：
同一串 `1.234.567` 在越南是一百二十三万，在泰国是 1.234567。脚本里的解析函数会自动判别，
但你手动核对数据时要按这一列看。

盈亏线 ROI、月目标、班次划分这些是各家自己的经营参数，不随国家变，按自己的佣金、退款率、人力成本反算。

## 技能配置

### tiktok-automation/tiktok-batch-exclude-creators（★★★★★）

纯操作流程。只有两处经验坐标，和你的业务无关，和屏幕分辨率有关：

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 第一行复选框坐标 | SKILL.md L20 | `(490, 480)` | 首次运行截图后重新记录 |
| 「保存」按钮坐标 | L43 | `(725, 660)` | 同上 |
| 上限计数 | L12、L38 | `X/200 已选择` | 平台限制，无需改 |

### tiktok-automation/tiktok-creative-id-to-creator（★★★★★）

没有任何业务参数。`38000+ 条` 与 `一次最多 400 个` 都是平台侧的量级与限制。

### kans-analysis/ttms-brand-diagnosis（★★★★★）

没有任何品牌参数。L27 列的是 TTMS 已覆盖市场清单（TH / VN / PH / MY / ID / SG / …），本身就是让你填自己的市场。可以直接用。

### kans-analysis/tiktok-brand-ads-analysis（★★★★）

四维基操（预算规模 / 定向 / 排期 / 创意数量）和大促三阶段节奏都是 TikTok 品牌广告的官方方法论，不绑品牌。要改的只有市场声明：

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 市场 | SKILL.md L3、L6、L41 | 「越南市场」「投放市场(应为越南)」 | 你的市场；或者把 L41 改成「投放市场（确认）」 |
| 行业 Benchmark | L24–26 | Beauty and Care 一行（CPCo 0.03 / 互动率 1.4% / 互动 0.03 / 点赞 0.1 / 评论 28.7） | 换成你所在行业那一行（同一份平台 C-ads Playbook 里有各行业数） |
| 出价方式 | L46 | 「应为 NoBid」 | 若你的 C-ads 不是 NoBid，改成实际方式 |
| 数值基准 | L53–54、L63、L68–69、L75–82 | `$85K` 拆分临界 / `$100` 下限 / `1→7 天 −6%` / `6–10 条创意` / `VV>1000`、`6s VTR>34%` 等 | 这些来自 TikTok 官方分享；除非你的客户经理给了别的数，否则保留 |

### data-cleaning/tkshop-daren-cleaning（★★★★ 越南 / ★★★ 其他国家）

清洗逻辑（区间取中位数、占位符不当 0、开区间按下界比、中英标签都认）完全通用；绑定的是「中文后台 + 越南盾」这两件事。

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 文件名触发 | SKILL.md L10、L20 | `xxxx-xx-xx_tkshop达人信息.xls` | 你后台导出的实际文件名模式 |
| 原始列名 | L98–99（`WAN_COLS` / `CURRENCY_COLS`）、L101–107（`RENAME_MAP`）、L268–285（派生列的源列名）、L425 | 中文后台的列名：`平均视频播放量`、`客单价`、`每个销售渠道的GMV`、`按商品类目查看GMV占比`、`粉丝性别占比`、`粉丝年龄区间占比` 等 | 若你的后台是英文界面，导出列名会不同，逐个替换 |
| 货币简写 | L169–170 | `(Tr|K|M)?\s*₫`，`Tr` = 越南语「百万」 | 你的货币符号与简写（如 `฿`、`RM`、`Rp`、`$`）；`K/M` 一般通用 |
| 小数格式 | L175、L197 | 越南语逗号是小数点（`1,8Tr ₫` = 1,800,000） | 若你的市场逗号是千分位，把 `replace(',', '.')` 改成 `replace(',', '')` |
| 「万」单位 | L154–166 | 中文后台播放量用「万」 | 英文后台可能是 `K/M`，需要另写分支 |
| 目标类目标签 | L110（`BEAUTY_LABELS`）、`filter_candidates.py` L32 | `{'美妆个护', 'Beauty & Personal Care'}`，派生列名「美妆个护占比」 | 你的主类目（如 `Womenswear`、`Food & Beverage`） |
| 初筛阈值 | SKILL.md L383–391；`filter_candidates.py` L24、L59–64 | 成交 ≥100 / 客单价 ≥131,800 ₫ / 男性占比 ≤60% / 视频占比 ≥50 且 >直播 / 美妆占比 >50% | 你的达人筛选标准；都是命令行参数 |
| 二次分池提示 | L434–436 | 「红精华 / 白精华的分池」 | 改成你自己的产品线名或删掉 |

### kans-analysis/kans-livestream-charts（★★★）

三张图的脚本按「列名契约」读数据，只要你能产出 `date, spend_usd, gmv_usd` 和 `date, short_k, live_k, card_k` 两张 CSV，图就能出。写死的是汇率、盈亏线、事件标注和标题：

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 触发词 | SKILL.md L3、L6 | 「KANS 越南」「KANS Campaign 导出」「TTMS Serums & Essences 导出」 | 你的品牌、你的类目名 |
| USD→本币汇率 | SKILL.md L18、L54；`scripts/1_gmv_roi_weekly.py` L26、L144 | `6.8`（USD→RMB） | 你的汇率；或用 `--no-rmb` 保持 USD；若你的结算币不是 RMB，改 `common.py` L85 `fmt_rmb` 的符号 |
| 退款后盈亏线 | SKILL.md L54、L81；`1_gmv_roi_weekly.py` L145 | `4.1` | 用你的佣金 + 物流 + 人力 + 退款率反算出来的 ROI 盈亏点 |
| 大促日 / 拉量日 | `2_livestream_correlation.py` L129–130 | `--promo 06-05 06-06 06-18`、`--ramp 06-17 06-19` | 你的大促日和自播加投日；建议把默认值改为空列表，每次传参 |
| 事件标注 | `3_market_stacked_gmv.py` L23–31（`EVENTS`、`BASELINE_NOTE`） | 「6.5–6.6 大促爆发」「6.18 二次拉量高峰」「≈ $340–460K 区间震荡」 | 换成你当月的事件；文案里 `{peak}/{total}/{live_share}/{dod}` 是自动填数占位符，保留 |
| 图标题 / 图例 | `1_*.py` L131–132；`2_*.py` L75、L92、L103、L111、L115 | 「KANS 越南直播间 …」「KANS 直播GMV」「TTMS · Serums & Essences」 | 你的品牌与数据源名 |
| 原始 xlsx 表头 | `common.py` L97–128（`启动时间` / `成本` / `总收入`）、L130–156（`日期` / `短视频GMV` / `直播GMV` / `商品卡GMV`） | 中文后台导出的表头 | 若后台是英文界面，把这几个表头字符串换掉；或者直接喂 CSV 绕过解析器 |
| 中文字体路径 | `common.py` L21–26 | Linux 下的 Noto Sans CJK / 文泉驿路径 | macOS / Windows 用户加上本机 CJK 字体路径；纯英文图可以忽略 |
| 示例数据 | `examples/*.csv`、`examples/README.md` | 2026-06 的真实快照，README 里写了预期 `r_full=0.430` | 换成你自己的样本后，预期值一起改掉或删掉 |

### tiktok-automation/kans-ttms-cads-report-batch（★★）

TTMS 结案页面的表单操作（配额循环、React 受控输入、双月面板选日期、坐标勾选 + 全名校验）是通用的，但**有几段 JS 用业务字符串来定位 DOM**，不改会直接找不到元素。注意这个文件的 frontmatter 出现了两次（L1–4 和 L6–9），改的时候两处都要改。

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 平台 URL | SKILL.md L31 | `marketscope.tiktok.com/brand/report/list?accountId=EXAMPLE_ID` | 你的 TTMS `accountId` |
| 账号名 | L32 | 「KANS Vietnam｜美妆个护」 | 你的 TTMS 账号名 |
| 产品三类 | L40 | `White Essence` / `Red serum` / `素颜霜` | 你的产品短名（写进报告名里的） |
| 导出文件名 | L43 | `Kans--02-Campaign Report-YYYY-MM-DD to YYYY-MM-DD.xlsx` | 你的广告后台导出文件名 |
| 广告组命名格式 | L43、L119、L231 | `MMDD-达人-产品-BC-人群包-素材ID`；校验正则 `^\d{4}-.*-\d{18,19}` | 你的命名格式；正则要跟着改，否则 L119 的水印规避和 L223–237 的勾选校验都失效 |
| 商品 ID → 产品名 | L44–47 | `EXAMPLE_ID → White Essence` 等三条 | 你的 GMV Max 商品 ID 映射 |
| 报告命名规则 | L24–25、L54、L148 | `素材ID_起投MMDD_截止MMDD_产品名` | 你的规则；L80 / L98 的幂等正则 `\d{15,}_\d{4}_0731` 要同步 |
| 默认分析周期 | L22、L55、L176 | `2026-07-01 ～ 2026-07-31` | 只是举例；第 0 条铁律要求每次都问用户，保留 |
| 归因期限 | L56 | `7 天` | 你的归因窗口 |
| **JS 定位字符串** | L186、L193 | `e.textContent.includes('KANS SKINCARE VIETNAM')`（用来找推广系列列表的滚动容器） | 换成你任意一个推广系列名里一定会出现的子串（如你的品牌名） |
| **JS 过滤正则** | L188 | `/KOL-Brand Consideration\|KANS/` | 换成你推广系列名的共同前缀 |
| 推广系列举例 | L62–71、L205、L216 | 8 个 `KOL-Brand Consideration-…` 系列名、`0629-beebong9909-Red serum-…` | 举例，但 L60 明确要求「每次现场枚举」，逻辑保留 |
| 水印 ID | L119 | `EXAMPLE_ID`、`EXAMPLE_ID` | 你账号的水印数字不同；靠 L119 的正则规避即可，不必手填 |

### kans-analysis/tiktok-vn-kans-live-ops（★★）

这是最早的一版「直播间周报分析师」，几乎所有阈值都是那家店在 2026 年中的目标值。七大板块结构、「人货场流」归因、「不要只看 GMV/ROAS，先看效率 + 漏斗 + 进房质量」这套方法论是通用的；下面每一个数字都要换。

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 触发词 | SKILL.md L3、L6 | 「越南韩束(KANS)SKINCARE」「月目标 NMV160万 / 月底 ROI5」「T3→T2→T1」 | 你的品牌 + 你的月目标 |
| 周报链接 | L7 | 飞书 wiki `EeSlwf4caiAU81k1KoJc1QQUnnh` | 你的周报文档，或删掉 |
| 两条汇率 | L37–38 | `USD × 6.8 = RMB`、`VND ÷ 3700 = RMB` | 你的币种与汇率（注意 `kans-vn-weekly-flow` 后来改成了 3890 / 6.75，两份不一致） |
| 大盘数据源 | L39、L84、L135 | FastMoss（周 GMV 以美元计） | 你用的第三方榜单 |
| 退款率取法 | L40 | 「筛选非合作的 skincare 账号」 | 你的直播间账号 |
| 月目标 / 目标 ROI | L53–54、L114 | NMV 160 万、ROI 4.6（区间 4.5–4.6）、月底 ROI 5 | 你的目标 |
| 盈亏线 | L115 | 退前 5.9 / 退后 4.1 | 你的反算值 |
| 主力 SKU | L67 | 白5 / 白3水+精华+霜 / 白3精+霜+素颜霜 / 白3防晒+精华+面霜 | 你的主力链接与组合 |
| 排班时段 | L74 | 早 08–12 / 中 12–16 / 下 16–20 / 晚 20–00（4 段） | 你的开播时段；`kans-vn-weekly-flow` 用的是 6 班次含凌晨，二者不一致 |
| 视觉结论与目标 | L79–80 | 「专柜卖场型 > 海滩型」、进房率目标 6%（5 月 3.7%） | 你自己 A/B 出来的结论；目标按你现状定 |
| 竞品名 | L84 | COLORKEY / Unilever / Carslan / L'Oréal / Olay | 你的竞品 |
| 相关性基准 | L85 | 「KANS vs 品类大盘 6 月 ≈ 0.9」 | 删掉或换成你算出来的 |
| 商品卡计划层级 | L89 | 账号整体 / 白精华 / 红精华 / 素颜霜 / 防晒 | 你的 GMV-MAX 商品卡计划 |
| 素材分级阈值 | L117–122 | CTR > 1%、转化 > 10%（目标 15%）、KOC 素材 ROI < 1 不投 | 你的素材基准 |
| 承接阈值 | L125–126 | 点击率 ≥ 26%、点击下单率 ≥ 3.5%（中位 3.4–3.7%）、进房率 6% | 你的直播间历史中位 |
| 排班原则 | L129 | 「4–5h/场」 | 你的场次时长 |
| 活动日历 | L56、L103、L130 | Double day / Middle day / Payday | 你市场的促销节点 |
| 长期梯队 | L133–137 | `$30K → $500K`、9 月进 T2（TOP23）、12 月进 T1（TOP6）、月阶梯 7 个数、FastMoss TOP160 四梯队门槛、「KANS ≈ #60/159」 | 全部换成你的市场梯队与目标路径；没有就整段删 |
| 关联技能 | L154–157 | `tiktok-brand-ads-analysis` / `ttms-brand-diagnosis` | 按需改 |

### live-script/vn-kans-script（★★，框架 ★★★★）

这个 skill 要拆开看。**框架层完全可复用**：一轮 6′40″ 十三段（L27–46）、「主播先开口、中控硬广收口」（L47–51）、P0/P1/P2 三种节奏（L53–70）、五种行类型配色（L72–82）、执行红线（L144–153）、手卡工作流四步（L157–207）、xlsx / PDF 输出规范（L245–267）、openpyxl / PIL 技术坑（L270–287）。**产品层全部要换**：

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 触发词 | SKILL.md L2–3、L6 | 「VN KANS话术」「越南 TikTok 韩束(KANS)」「1,427K 白系 vs 1,347K 红系」 | 你的品牌 + 市场 + 你最容易混的两个价格 |
| 产品线判别表 | L88–100 | 白系（美白）vs 红系（抗老）的越南语关键词、包装色、原价、核心成分 | 你的产品线；如果只有一条线，整节删掉 |
| 单品与套装价格 | L102–109 | 爽肤水 429K / 精华 499K / 面霜 499K / 原价 1,427,000 / 直播价 8XX K / 优惠 17% | 你的价格与货币 |
| 套装内容提示 | L109 | 「三件套里没有乳液」 | 你的套装边界 |
| 赠品 | L111–117、L205 | 氨基酸洁面 50g 正装 + 5 支次抛（价值 160K） | 你的赠品与价值锚点 |
| 成分讲法 | L119–133 | 「四层抑黑」四个成分及其越南语卡面文案；不讲 `Ticracle Pro` | 你的成分 / 技术点；「只讲卡面上有的」这条规则保留 |
| 证据与背书 | L135–140 | SGS 实测四个百分比、中国官方认证、「抖音第一品牌 / WWD TOP38 / 双研发中心 / 20+ 年 / 200+ 专利」、适用人群 18–60 | 你的检测报告与品牌资质 |
| 越南语固定文案 | L130–131、L203–205 | `14 NGÀY CHO DA SÁNG TRONG TRẺO`、`QUÀ 0 ĐỒNG` 等 | 你目标市场语言的卡面原文；「照抄卡面不另译」这条规则保留 |
| 本地化顾虑 | L217–221 | 越南消费者怕激素 / 怕假货 / 怕不会用 | 你市场的典型顾虑 |
| 翻译列名 | L215、L253–254 | `Tiếng Việt（本地翻译填写）` | 你的目标语言 |
| 字体路径 | L278 | `/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`，`index=2` | 本机字体路径；非中文市场换成对应字体 |

### kans-analysis/kans-vn-high-cost-low-roi-hourly（★）

接口重放、拦截器注入、分页停止条件、双维度扫描这些机制是通用的（任何 TikTok Shop 卖家后台的 GMV Max 都是同一个 `post_creative_list` 接口），但 SKILL.md 把一家店的全部计划写死在正文里了：

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 触发词 | SKILL.md L3、L6 | 「KANS 越南 GMV Max」 | 你的品牌 |
| 命中阈值 | L6、L19、L61、L81 | 成本 > ¥70（≈US$10）且 ROI < 2 | 你的「烧钱且没效果」阈值；四处要一起改 |
| VND→本币汇率 | L18、L61、L80、L86 | `mixed_real_cost / 3891` | 你的汇率；接口返回的是店铺本币，若你就想看本币，把除法去掉 |
| 扫描时刻 | L10–11 | 每小时跑当天；本地小时 == 10 或 14 时加跑近 7 天 | 你的时区与节奏 |
| 卖家后台 | L22、L39、L45 | `seller-vn.tiktok.com`、`shop_region=VN`、账号 `Kans Official Vietnam` | 你的国家域名（`seller-th` / `seller-id` / `seller-us` …）、`shop_region`、账号名 |
| 计划清单 | L24–34 | 6 个商品 GMV Max（`campaign_id` / `product_id`）+ 1 个直播 GMV Max（`EXAMPLE_ID`） | 你的计划；在后台抽屉 URL 里能直接读到 |
| 抽屉 URL | L39、L45 | 带具体 `campaign_id` / `product_id` | 任选你的一个商品计划和一个直播计划 |
| 输出文件名 | L68 | `KANS_高成本低ROI素材预警_<时间>.xlsx` | 你的命名 |
| 接口字段名 | L16–18 | `onsite_mixed_real_roi2_shopping`、`lod_shop_direct_onsite_mixed_real_shopping_roas`、`order_field='mixed_real_cost'` | 平台字段，保留 |

### kans-analysis/kans-vn-weekly-flow（★）

13 步编排、GMV 五口径对照、交叉核对阈值、UV 三条铁律、转化率只保留三个、82 条已知坑 —— 这些是骨架，跟品牌无关，而且是这个仓库里最值钱的部分。但正文与脚本里塞满了一家店一个月的具体数字。建议分两步：先改 `scripts/_config.py`，再按下表把 SKILL.md 里的清单换掉；脚本里带「本期数据」的那几份当模板看。

**SKILL.md 正文**

| 参数 | 位置 | 原值 | 换成什么 |
|---|---|---|---|
| 触发词 | L3、L6 | 「KANS 越南 SKINCARE 直播间」 | 你的品牌 + 直播间 |
| 交付目录 | L18、坑 50（L488）、坑 82（L523） | `…/VN-TK-复盘/<期次文件夹>/` | 你的复盘文件夹 |
| 月目标 | L21、L36、L367 | 「NMV 160万（旧）」vs「退后 120万（当月）」 | 你的月目标；L36 那条「问清楚是哪个口径」保留 |
| 两条汇率 | L38–42 | `VND ÷ 3890`、`USD × 6.75` | 你的币种与汇率；「每期开工必须确认」保留 |
| 平台服务费 | L46、L96、L105、L167、L213、L361 | 广告消耗 `×1.04`（VXP） | 你的平台附加费率；没有就删掉所有 `×1.04` |
| 盈亏线 | L48、L106、L146、L148、L162、L419 | 退后 ROI `4.1`；退前达标线 `4.1 ÷ (1−退款率)` | 你的反算值；换算公式保留 |
| 大盘数据源 | L119–121、坑 34（L463） | Kalodata「越南美妆个护」（`country: VN`）/ TTMS `Beauty & Personal Care › Serums & Essences` | 你的国家 + 类目 |
| 退款率过滤 | L154、L158 | `Creator Handle=kans.skincare_vn`；状态值中文 `已发货 / 已取消 / 已完成` | 你的直播间 handle；后台语言不同时状态值也不同 |
| 竞品榜 | L172–173 | TikTok 官方 Top200；`TOP30 + KANS 双位置` | 你的榜单来源；「自播 + 达播必须同时看」保留 |
| 直播 campaign ID | L228 | `EXAMPLE_ID` | 你的直播 GMV-MAX 计划 |
| 商品卡 15 列 | L223–225 | 固定列名 | 通用，保留 |
| 单链接判定清单 | L245–256 | 5 条商品 ID（`EXAMPLE_ID` 等）+ 简称「白3 / 白 single / 白7 / 白3 / 白2」 | 你的主力链接；「清单固定、其余汇总成一行」这条规则保留 |
| 品线关键词 | L259 | 红系 `collagen\|lão hóa\|nếp nhăn\|black waist\|peptide`；白系 `niacinamide\|trắng\|thâm\|…` | 你的产品线在商品标题里的关键词（目标市场语言） |
| 主播表 | L283、坑 18（L447）、坑 74–75（L515–516） | Google Sheet「REPORT PERFORMANCE … SKINCARE」，`Tháng 0X \| SKINCARE` 分页，中文名列，行尾 `#N/A` 平衡行 | 你的主播排班 / 业绩表结构 |
| 时段划分 | L299 | 6 班次：06–10 / 10–14 / 14–18 / 18–22 / 22–02 / 02–06 | 按你的开播时间切，但「必须覆盖 24h」这条保留 |
| 排班表 | L303 | 不读 `CHICMAX LIVESTREAM INHOUSE LỊCH` | 你的排班表名（或删掉这条） |
| 别的直播间 | L305 | 「KHTH」 | 你的其他直播间简称 |
| 飞书目标文档 | L309 | `直播周会-杨佳林-KANS`（docx） | 你的周会文档 |
| 文件命名 | L354、L358、L423 | `KANS_VN_<期次>_…`、标题 `8.31-9.6日复盘-SKINCARE直播间` | 你的命名法 |
| 店铺名 | 坑 10（L439） | `Kans Official Vietnam` | 你的店铺名 |
| 数字格式 | 坑 11（L440）、坑 31 | 越南「点 = 千分位、逗号 = 小数」 | 你市场的数字格式；欧洲市场同越南，英语市场反过来 |
| 关联技能 | L561 | 四个 skill 名 | 按需改 |

**scripts/**

| 文件 | 位置 | 内容 | 处理方式 |
|---|---|---|---|
| `_config.py` | L4–13 | `PERIOD` / `W1` / `W2` / `VND=3890` / `USD=6.75` / `BREAKEVEN=4.1` / `OUT='/home/claude/w/out'` / `SKILL_CHART='/root/.claude/skills/synced/kans-livestream-charts/scripts'` | 每期只改这里；两条路径改成你本机的输出目录和 `kans-livestream-charts/scripts` 所在位置 |
| `kol_koc.py` | L26–35 | 计划名 → 商品 ID 映射（7 条）、`LINE` 品线分组 | 换成你的 GMV-MAX 商品卡计划与品线 |
| `s105.py` | L15–24、L64–65、L75–76、L109–117 | 7 条计划的两期成本 / 收入、上期 KOL 占比、目标 ROI、预算 | **内嵌了一期真实数据**，当模板：保留结构，把数字换成从导出里读 |
| `s11.py` | L22–28、L37–38、L51、L89 | 5 条链接 + 上期值、红 / 白系正则、上期品线合计、红系两条大链 | 同上 |
| `gmvmax_card.py` | L29–35、L88、L98–100 | 商品卡两期数据元组、品线说明、结论文案 | 同上 |
| `seg5_chart.py` | L28–30、L112 | `A` / `B` 两期 CLP 指标字典、顶部「一句话」 | 同上；README 已注明「每期手改」 |
| `host_periods.py` | L10、L27–28 | Google Sheet 名、`host_raw.txt` 十列约定 | 表名换掉；列约定可以照用 |
| `step12_charts.py` / `host_period_chart.py` / `std_charts.py` | 标题与页脚（`step12` L7–8、L112–121；`host_period_chart` L84、L90；`std_charts` L121、L235、L268） | 「KANS 越南 SKINCARE 直播间」「REPORT PERFORMANCE｜KANS › Tháng 08」「Kalodata 美妆个护」 | 换成你的品牌与数据源名 |
| `style.py` | L68 | 字体 `Noto Sans CJK JP / WenQuanYi` | 本机字体 |
