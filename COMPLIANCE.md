---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_7476f098e59a11f1bfe1525400dc9a98
    ReservedCode1: mrljZLAEKp5Y5ZyO345VElxQ39HgrpqHe66ss0sCH+LHMKNZ3oSwDClCHiHYHcHkSnaxUUxhZeUWIm/g1TjAPzUWxWT64EXUnx/v4vNdRgFszcarsEc/o2lmTZGnQBQSlTCGT/MDP6yfFegFSBprKN5imn/V1c+DULAz+fP/jKPVsf6B1knzgAkwsvQ=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_7476f098e59a11f1bfe1525400dc9a98
    ReservedCode2: mrljZLAEKp5Y5ZyO345VElxQ39HgrpqHe66ss0sCH+LHMKNZ3oSwDClCHiHYHcHkSnaxUUxhZeUWIm/g1TjAPzUWxWT64EXUnx/v4vNdRgFszcarsEc/o2lmTZGnQBQSlTCGT/MDP6yfFegFSBprKN5imn/V1c+DULAz+fP/jKPVsf6B1knzgAkwsvQ=
---

# 合规状态与执行清单

**English summary** — This repository ships **source code, documentation and offline build artifacts only**. The project has **not** obtained a Chinese game publication licence (版号) and is **not distributed in mainland China** in playable form. No hosted playable build is provided. All rituals depicted are fiction and cannot be performed. See §1 for the four current action items.

> 一句话结论：内容本身不违法，但「以个人身份在中国大陆公开可玩发行」走不通。两个程序性条件无法靠改内容解决。

---

## 0. 当前形态与判定

| 形态 | 是否可做 | 依据 |
|---|---|---|
| 网页互动作品，公开可玩（境内外均可访问） | 不可 | 未经批准擅自上网出版网络游戏，《网络出版服务管理规定》第 27、51 条；与是否收费无关 |
| 网页互动作品，仅海外发行（Steam / itch.io） | 可 | 不在境内提供网络出版服务 |
| 中国大陆境内：设定文本、美术、考据、创作记录、赞助 | 可 | 非可玩形态，不构成网络游戏出版 |
| 中国大陆境内：可玩 demo、试玩、测试版 | 不可 | 2021 防沉迷新规要求所有测试形态均须接入实名与防沉迷系统，个人无法接入 |

**两个死结**

1. **程序**：上网出版网络游戏须经审批。个人主体无申报通道，与是否盈利无关。已有个人 H5 游戏被处罚的判例。
2. **题材**：审查要求作品对民俗/迷信内容给出祛魅结论；本项目内核恰恰是「不解释、不补人、缺口是设计」。两者方向互斥，无法通过修改表述调和。

**常见误区**（不必再查）

- 《网络游戏管理办法》仍为征求意见稿，未生效，不是现行处罚依据。
- 2019 年后《网络文化经营许可证》经营范围已不含游戏，无需办理。
- itch.io 全站在中国大陆不可直接访问（GreatFire 2026-10-26 测试 28/28 不可达），只能作为海外门面，不能当作国内渠道。

---

## 1. 四件待办（一期，维持现状）

一期不为过审做任何改动，只做四件纯降险的事。全部零成本，不改内核，不改一句台词。

### ① 关闭在线可玩入口

- **做什么**：不启用 GitHub Pages；仓库与任何推广物料中不放「点开就能玩」的链接。demo 以文件形式提供——只从 Release 取 `duyinbu-<版本>.zip`，解压后本地双击运行。**仓库主干不存放任何 HTML 文件**，可玩文件在仓库内没有任何可被第三方渲染的位置。
- **为什么**：可在线直接游玩 = 在境内提供网络游戏出版服务，形态从「开放源码」变成「擅自上网出版」，且触发实名/防沉迷义务。
- **验收**：仓库 Settings → Pages 为未启用；README 与推广物料中不存在任何在线试玩 URL；主干（含全部子目录）不存在 `.html` 文件，`git ls-files '*.html'` 输出为空。
- **验收记录（2026-11-21 实测，已通过）**：
  - `GET /repos/wang-sunyang/duyinbu/git/trees/main?recursive=1` → 8 个 blob，`.html` / `.htm` 命中数为 0。
  - `GET /repos/wang-sunyang/duyinbu/pages` → `404 Not Found`。GitHub 对「未启用 Pages」的仓库在该端点返回 Not Found，而非权限错误；已用同 token 对两个已启用站点做对照，均返回 `200`（`build_type=legacy`，`source=main:/`），证明 404 表示「无站点」而非「无权限」。
  - 可复现：把两处查询重跑一遍即可复核，不依赖截图。
- **已执行的硬隔离**：公开仓库中的 HTML 会被第三方预览服务（htmlpreview、statically、jsDelivr 等）用一条 raw 地址渲染成可玩页面，本项目不控制这些服务，也拦不住。声明只能做事后抗辩。因此 `index.html` 已移出版本库主干，改为 Release 附件（`duyinbu-<版本>.zip`）提供，仓库只保留说明、文档与许可。压缩包内是未压缩、未混淆的原样源码，AGPL 的源码可得性义务由该附件满足。
- **剩余注意**：Release 附件同样可能被第三方下载后另行托管。区别在于项目方不再提供一个稳定、可被预览服务直接抓取的渲染入口，也不在任何物料中指向在线可玩形态。
- **复核项：同账号下已启用 Pages 的站点（新增，2026-11-21）**：`wang-sunyang/wang-sunyang.github.io` 与 `nightglean/nightglean.github.io` 两个仓库均已启用 Pages（`build_type=legacy`，发布源为 `main` 分支根目录）。这意味着存在一条比「转公开 + 开 Pages」更省事得多的泄漏路径——把可玩文件放进这两个仓库的任意子目录，`https://<user>.github.io/duyinbu/` 立即成为在线可玩页面，无需新建仓库、无需开启 Pages、无需任何设置变更。
  - 硬约束：可玩 HTML 不得进入这两个站点仓库的任何路径，包括 `posts/`、测试目录、草稿目录。
  - 现状（2026-11-21 核对）：`wang-sunyang.github.io` 共 5 个 HTML（`index.html`、`blog.html`、`404.html`、`posts/handwritten-html.html`、`posts/three-habits.html`），`nightglean.github.io` 共 2 个（`index.html`、`404.html`），逐个确认均为个人主页与博客页面，不含本项目文件。
  - 复核方式：对两个仓库各跑一次 `git trees?recursive=1`，检查 HTML 文件名与内容是否涉及本项目；任何新增 HTML 都要过一遍这项检查。

### ② README 明确不境内发行

- **做什么**：README 顶部写明——本仓库为源码与设定文档；本项目未在中国大陆取得版号，不在中国大陆发行；作品内仪式纯属虚构、不可操作、请勿模仿。国内推广物料中的 itch.io 链接替换为爱发电 + 仓库链接，并注明海外渠道需科学访问。
- **为什么**：把「形态」说清楚，是把行为从灰区拉回绿区的唯一开关；也是对外传播时的第一道说明。
- **验收**：`README.md` / `README.zh-CN.md` 首屏可见该声明；本地化推广文案中无 itch.io 直链。
- **状态**：已在本次提交完成（见两份 README 顶部声明）。

### ③ 作品内与设定文档加现实注解

- **做什么**：`index.html` 首屏（进入游戏前）与《设定总纲》首页各加一行注解：「本作为虚构作品，文中仪式、符箓、咒语均为创作设定，不可操作，请勿模仿。」
- **为什么**：注解写在作品外，不解释设定、不给方法论、不改内核，只切断「可操作」的联想。这是成本最低、且不损伤叙事的一步。
- **验收**：两处注解可见，且注解之外没有新增任何对仪式的解释性文字。
- **注意**：不要把它写成免责长文，也不要放在剧情内部。位置在作品边界上，语气克制。

### ④ 美术与音频合规

- **做什么**：
  - AI 生成内容（立绘、海报、场景图）逐张加**显式标识**（画面内可感知的文字标注），并保留生成工具的**隐式元数据**（不清理、不二次压缩抹除）。依据《人工智能生成合成内容标识办法》，2025-09-01 施行。
  - 字体、照片、录音逐一确认来源与授权，无授权的删除替换。
- **为什么**：AI 标识是新增的法定义务，不是可选项；未授权素材是随时可被投诉的硬伤，与版号问题相互独立。
- **验收**：美术清单每项标注「来源 / 工具 / 授权状态 / 标识方式」；不存在来源不明素材。

---

## 2. 定期复核项

| 项目 | 频率 | 说明 |
|---|---|---|
| 境内外网络可达性 | 季度 | itch.io 与推广渠道的可达状态会变，结论随之调整 |
| Pages 站点污染 | 季度 | 两个已启用 Pages 的站点仓库（`*.github.io`）是否出现可玩 HTML，见 §1 ① 复核项 |
| AIGC 标识规则 | 半年 | 标识办法仍在配套标准落地期，细则可能补充 |
| 收入与税务 | 年度 | 爱发电仅收 6% 平台服务费、不代扣个税，需自行年度汇算申报 |
| 赞助文案合规 | 每次改档位 | 只写「赞助/支持」，不出现「购买/解锁/获取内容」——打赏满额解锁属变相销售，会同时触发版号与经营性资质要求 |

---

## 3. 设计层面的唯一高危点

「流程对、数字对」是本项目最强的表现优势，也是最接近「可操作 / 可传授」的地方。创作上保留，公开物料与作品内不展开成步骤、不列出完整可复现流程。这条约束不针对审查，针对的是作品被模仿的实际后果。

---

## 4. 依据

- 《网络出版服务管理规定》（总局令第 5 号）第 27、51 条：https://www.gov.cn/gongbao/content/2016/content_5074079.htm
- 《互联网信息服务管理办法》：https://www.gov.cn/gongbao/content/2011/content_1860864.htm
- 《未成年人网络保护条例》（国务院令第 766 号）：https://www.gov.cn/gongbao/2023/issue_10806/202311/content_6913813.html
- 《人工智能生成合成内容标识办法》：https://www.cac.gov.cn/2025-03/14/c_1743654685899683.htm
- 文旅部关于文网文不含游戏经营范围的答复：https://www.mct.gov.cn/wlhdjl/hdjl_detail.html?mailId=b951d6352944470a8f27f69db259d1a4

完整分析见内部报告《渡阴簿_国内合规性研究报告》。

---

*最后更新：2026-11-21*
*（内容由AI生成，仅供参考）*
