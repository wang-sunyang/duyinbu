---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_76e74d1ce56f11f1bfe1525400dc9a98
    ReservedCode1: Pp29EUVIXbPG1627spdy/525Hp8te6EA4Pce2JEJWi/7VEZuXintaM0kz+Su0OdxhoKEnWbaL8guFgFcqWQX9F1P0kT9oif8JsH5XbJ9dzUOdr5vb29Cg7w2s98iZh41P53jr7Oc/EQthNAU2AvpiEvamfFONSAggR1CtH80+NaQhi+bNBnFxGoa3Bk=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_76e74d1ce56f11f1bfe1525400dc9a98
    ReservedCode2: Pp29EUVIXbPG1627spdy/525Hp8te6EA4Pce2JEJWi/7VEZuXintaM0kz+Su0OdxhoKEnWbaL8guFgFcqWQX9F1P0kT9oif8JsH5XbJ9dzUOdr5vb29Cg7w2s98iZh41P53jr7Oc/EQthNAU2AvpiEvamfFONSAggR1CtH80+NaQhi+bNBnFxGoa3Bk=
---

# 《渡阴簿》GitHub 开源方案研究报告

> 研究对象：独立开发者（单人）将 Three.js 单文件网页恐怖游戏 + 系列剧本大纲一并开源到 GitHub 的最佳实践组合
> 覆盖四个决策维度：开源范围 / 仓库定位 / 许可证 / 目录结构
> 研究方式：多角度网络检索 + 同类仓库实测拆解（2026-11-21）

---

## 一、结论先行

| 决策项 | 推荐方案 | 一句话理由 |
|---|---|---|
| 开源范围 | 代码全开 + 大纲"脱敏后"开源，拆成 `docs/bible/` 与 `docs/spoiler/` 两层 | 世界观是这款游戏的核心卖点，全封闭浪费传播势能；但未发布章节的谜底必须单独隔离 |
| 仓库定位 | 作品集为主 + 有限协作（Portfolio-first, Contribution-welcome） | 单人项目写全套 CLA/RFC 是纯负债；只要能一键跑起来就该接受 PR |
| 许可证 | 路径式双许可：代码 MIT，文本/剧本 CC BY-NC-SA 4.0（或更严格 CC BY-NC-ND） | 业界成熟做法，代码要传播、内容要防商用，两者诉求天然不同 |
| 目录结构 | 保持"可直接双击运行"的根级 HTML + 分层 `src/` `docs/` `assets/` | 单文件是最大分发优势，不能为了工程化把它毁掉；但纯单文件不可维护 |

---

## 二、维度一：开源范围（代码 vs 大纲文档）

### 2.1 检索到的事实

1. **代码与资产可以、也应该分开授权**。Open Source Stack Exchange 关于"既想公开又保留商业化空间"的高票回答指出：多数游戏并不必须作为单一实体授权，代码（程序）与内容（美术、音乐、文本）完全可以适用不同许可证；同时应单独考虑**游戏名称的商标保护**——参照 Firefox 模式，源码全开但品牌名不可被他人复用。来源：opensource.stackexchange.com/questions/10906
2. **"公开代码 ≠ 公开内容"是被验证过的常见安排**。同类仓库 `awesome-chinese-folk-game`（中式民俗恐怖推理游戏，零依赖离线运行）就采用：`src/` `tools/` `tests/` 走 MIT，而 `cases/`（剧本）、美术、音频走 CC BY-NC-SA 4.0。这是国内个人开发者已落地的完整样本，路径清晰、可直接照抄。来源：github.com/momozi1996/awesome-chinese-folk-game
3. **完整世界观公开反而促进协作**。MADGER 的 "World Bible" 公开实践给出正面论据：把角色设定做成版本化 canon（当前版本指针 + 结构化设定 + 角色/地点登记册 + 可重建源文件），能让贡献者在不猜测的前提下产出内容，评审焦点从"重建基础事实"转移到"创意是否成立"。他们同时区分了"官方 canon / 草稿 / 视觉研究 / 同人演绎"。来源：madgercoin.com/blog-open-burrow-blueprints.html
4. **但剧透隔离必需**。上述案例的做法是把 canon 与草稿分离；对本项目而言，未上线章节的谜底属于"草稿级"，不能与已公开章节混在一个文件里。

### 2.2 对本项目的判断

《渡阴簿》的大纲体量（约 6 万字，六家族二十七角色，时间跨度 855—2026）是**叙事资产而非代码附属物**，它的传播价值甚至高于代码本身。因此：

- **序章《茨溪》+ 已上线章节：全量公开**，作为世界观展示窗口；
- **未上线章节的谜底、反转、真凶指向：脱敏或暂不公开**，或写入 `docs/spoiler/` 并在 README 明确标示剧透区；
- 脱敏重点不是"藏名字"，而是处理三类信息：① 具体谜底与反转机制；② 角色命运终局表；③ 与现实原型过度贴近的细节（本项目地名已全部虚构，这块风险本就低，实际只需在 README 声明一声）。

---

## 三、维度二：仓库定位（作品集 vs 协作开发）

### 3.1 检索到的事实

1. **作品集型 README 的硬要求**：安装步骤必须在干净克隆下实测通过（评审者照着 README 跑不起来，会对整个作品打折扣）；需写明前置依赖与精确命令；游戏类项目**必须放截图/GIF/试玩链接**，且截图要用完成度最高的版本而非开发中状态。来源：macmyths.com/how-to-create-a-github-portfolio
2. **"可试玩 + 可看源码 + 技术复盘"三段式是转化率最高的组合**。一位独立开发者的实测总结：每个作品条目包含 playable demo（itch.io 或 GitHub Pages）+ 60 秒演示视频 + 源码链接 + 说明技术挑战的短文 + 具体指标，其响应率比旧版作品集高 60%。来源：dredyson.com（Game Jam → 自由职业收入流复盘）
3. **协作型基础设施要按规模裁剪**。CONTRIBUTING 模板的分档建议非常明确：**单人/业余项目**只需"环境搭建 + 代码规范 + PR 流程 + 安全联系人"，外加一条"我不会接受什么"以省掉尴尬的拒绝；**CLA/DCO、RFC 流程、issue 分诊规则应当跳过**；行为准则（CoC）也属于团队规模以上再补的内容。来源：stackpractices.com/docs/contributing-guide
4. **同类项目实践**：`awesome-chinese-folk-game` 明确把"完全开源 × 可扩展资料库"作为定位，靠 README 直接给出克隆命令和一行 Python 启动方式，并把"每个案卷自动做线索可达性 BFS 校验"写进 README 当作质量背书。

### 3.2 对本项目的判断

单人项目最容易犯的错，是把仓库当成"一个正式开源工程"来配齐仪式性文件，结果 README 里全是规则、没有一个能点的试玩链接。正确顺序是：

1. 先让"点开就能玩"成立（GitHub Pages 部署）；
2. 再让"想读源码的人读得懂"（结构 + 注释 + 技术复盘）；
3. 最后才补协作规范（只补最小集）。

**推荐定位**：Portfolio-first, Contribution-welcome。README 首屏是试玩入口 + 一张截图 + 一句话定位，规则文件只写 1 个精简 CONTRIBUTING。

---

## 四、维度三：许可证

### 4.1 代码侧：MIT / Apache-2.0 / GPL / AGPL 的实际差异

| 许可证 | 他人可商用 | 衍生作品是否必须开源 | 对本网页游戏的适配 |
|---|---|---|---|
| MIT | 是 | 否 | 传播最大化，面试官/同行最省心，但无法阻止他人拿去做闭源商业游戏 |
| Apache-2.0 | 是 | 否 | 与 MIT 接近，多了专利授权与 NOTICE 义务，对单人游戏偏重 |
| GPL-3.0 | 是 | 是（分发即触发） | 有明显威慑力，但"分发"定义在网页场景下容易被绕开 |
| AGPL-3.0 | 是 | 是（网络交互即触发） | 网页游戏唯一能堵住"改完自己挂服务器卖"漏洞的选项 |

关键事实：

- **网页游戏天然暴露源码**：判断标准是"是否把副本交给用户"——发给浏览器的 JavaScript 就是一份副本，因此闭源网页游戏在 GPL 下本就难以成立。这一条对本项目影响很直接：**代码开源几乎是网页游戏的默认结局，选许可证真正决定的是"别人能不能拿去闭源商用"**。来源：rightshold.com 关于 MIT/GPL/AGPL 与闭源 SaaS 的问答
- **AGPL 是网页游戏的最强防线**：只要用户通过网络与之交互，修改版就必须向这些用户提供源码。参考案例：单 HTML 文件 3D 游戏 `founders-way` 就选择了 **AGPL-3.0**。来源：dev.to/tobeficv/i-built-a-3d-startup-tycoon-in-a-single-html-file-and-open-sourced-it-496h
- **国内法律层面**：开源不等于放弃知识产权。据上海市科协"柯律师信箱"（北京大成(上海)律师事务所答复），源代码依法享有著作权，开源许可协议对初始授权人与后续接收者均有约束力；即便公开发布，仍可通过协议设定授权范围与用途限制；发现他人擅自商业化，可依协议主张违约与侵权责任。来源：sast.gov.cn

### 4.2 内容侧：必须用 CC，不能用 MIT

- **CC 与软件许可证不可互换**：CC 官方定位适用于文字、图片、音乐等内容作品，软件代码应使用 MIT/BSD/GPL 等。CSDN 的一篇速查总结给出口诀：BY 是底线，SA 锁后代，NC 挡商业，ND 禁修改。来源：blog.csdn.net/gitblog_00015/article/details/156039150
- **六种 CC 的实际取舍**：CC BY（最宽松，允许商用）／CC BY-SA（衍生须同协议）／CC BY-NC（禁商用）／CC BY-ND（禁改编）／CC BY-NC-SA（禁商用 + 衍生同协议）／CC BY-NC-ND（最严，只能原样转发）。
- **对剧本的推荐**：`CC BY-NC-SA 4.0`——禁止直接商用（防止他人拿你的世界观做付费游戏/短剧），允许二次创作但衍生内容也必须非商用同协议开放。若极度介意他人改编你的角色设定，可升级到 `CC BY-NC-ND 4.0`，代价是放弃同人创作生态。

### 4.3 双许可在仓库里的落地形式（可照抄）

检索到一个成熟的**路径式双许可（path-based dual-license）仓库实例**，其做法值得直接借用：

- 根 `LICENSE` 放主许可（内容侧），`LICENSES/` 目录放其他许可全文（如 `LICENSES/MIT.txt`）；
- 单独一份 `LICENSE-SCOPE.md` 明确"哪个路径适用哪份许可"，逐条列出目录；
- 处理**嵌入式代码豁免**：内容文件里夹带的可执行片段归代码许可；
- 附带 `TRADEMARKS.md`（商标/名称使用边界）、`THIRD_PARTY_NOTICES.md`（第三方资源来源）、`COMMERCIAL.md`（商业化联系方式）。
- 来源：itdojp.github.io/composable-software-design-book/LICENSE-SCOPE

对单人项目可裁剪为：`LICENSE`（MIT，代码）+ `LICENSES/CC-BY-NC-SA-4.0.txt`（内容）+ `LICENSE-SCOPE.md`（路径划分）+ README 顶部一段许可证说明。`TRADEMARKS.md` 可写成 README 里的一句"《渡阴簿》名称与系列标识保留所有权利"。

---

## 五、维度四：目录结构

### 5.1 "单文件"是不是原罪

不是。`founders-way` 的开发者给出了单人项目的正面论证：整个游戏是一个约 1MB 的 `index.html`，唯一外部脚本是 CDN 上的 three.js r128。收益是——任何人立刻能玩、能从 GitHub Pages / itch.io 嵌入 / 双击文件三种方式运行、合并即上线约一分钟、贡献者不需要工具链。代价是**巨型文件内的导航成本**，靠清晰的分节标题与 grep 缓解。来源：dev.to/tobeficv

这个收益清单与《渡阴簿》现有交付形态高度同构：单 HTML + 内联 JS + Three.js r149 UMD + 程序化贴图 + Web Audio 合成音效，零外部资源，双击即玩。**丢弃这个特性是本项目最大的架构风险**。

### 5.2 但纯单文件不可维护

Three.js 官方/社区主流建议的工程化结构（Vite + `src/` 分层）：

```
my-threejs-project/
├── index.html
├── package.json
├── public/            # 直接复制到根目录的静态资源
└── src/
    ├── main.js        # 入口：初始化场景、渲染循环
    ├── core/          # SceneManager / CameraManager / RendererManager
    ├── objects/       # 自定义 3D 物体
    ├── utils/         # loaders / helpers
    └── assets/        # models / textures / sounds
```

来源：hqwc.cn 的 Three.js 工程化实践；另一份三维可视化项目的结构建议额外强调"模型、贴图、数据三类资产分目录"，理由是为了后续做按需加载与缓存策略——"全堆在根目录，等到二十个模型文件就崩了"。来源：blog.csdn.net/weixin_31961675/article/details/170578776

### 5.3 折中方案：分层 + 构建产物

对本项目，建议采用**"源码分层、产物单文件"**：仓库里 `src/` 存可读的分模块源码，`build` 脚本把所有模块内联回一个 `dist/index.html`，GitHub Pages 直接发布 `dist/`。这样同时满足：维护性（人能读懂）、分发优势（用户双击即玩、零构建）、协作友好（PR 改的是小文件而不是一个 3 万行的巨物）。

若不想引入构建链路（与本项目"零依赖、可重建"的技术洁癖冲突），退化方案是：**根目录保留单文件可玩版作为"发布快照"，另开 `src/` 存"下一章的分模块源码"**，两者以 tag 对齐，README 说明清楚哪个是"能玩的"、哪个是"在写的"。

---

## 六、三个必须避开的坑

1. **许可证后期改不了**。已经以 MIT 发布的代码，无法单方面收紧为 GPL——除非取得所有历史贡献者的授权。因此**第一版就必须选对**，这是本次四个决策里唯一"不可逆"的一项。
2. **被 clone 不等于被抢走，但被商用是真实风险**。检索到的国内律师答复明确指出可依许可协议追究违约与侵权，但举证成本高。用 NC 条款 + 商标声明把门槛前置，比事后维权划算。
3. **README 的安装命令必须实测**。作品集型仓库最常见的致命伤是"照着 README 跑不起来"。对单文件项目这不是问题，但一旦引入构建步骤，就必须在干净环境验证一遍。

---

## 七、推荐方案总表（可直接执行）

### 7.1 仓库定位
- 定位语：单人独立作品集 + 开放协作
- 首屏三件套：GitHub Pages 试玩链接 / 一张实机截图或 GIF / 一句话定位（"中式恐怖 3D 网页游戏，单文件零依赖"）
- 协作规范只放 1 份精简 `CONTRIBUTING.md`：环境搭建、代码风格、PR 流程、安全联系人、明确不接受什么
- **不建**：CLA/DCO、RFC 流程、issue 分级制度、完整行为准则

### 7.2 许可证
| 路径 | 许可 |
|---|---|
| `src/`、`tools/`、`scripts/` | MIT（若希望防闭源商用则改 AGPL-3.0） |
| `docs/`（大纲、世界观） | CC BY-NC-SA 4.0 |
| `docs/spoiler/`（未上线章节谜底） | 可选：保留所有权利，不授权 |
| 名称《渡阴簿》及系列标识 | 保留所有权利（README 声明） |

配套文件：`LICENSE`、`LICENSES/CC-BY-NC-SA-4.0.txt`、`LICENSE-SCOPE.md`、`THIRD_PARTY_NOTICES.md`（three.js 为 MIT，CDN 引用需注明）

### 7.3 目录结构
```
duyinbu/
├── index.html                 # 可玩入口（发布快照，双击即玩）
├── README.md                  # 试玩链接 + 截图 + 定位 + 许可说明 + 结构导览
├── LICENSE / LICENSES/ / LICENSE-SCOPE.md
├── CONTRIBUTING.md            # 精简版
├── CHANGELOG.md
├── src/                       # 分模块源码（构建后内联进 index.html）
│   ├── main.js
│   ├── core/                  # 渲染器、相机、输入（WASD / 摇杆 / 指针锁定）
│   ├── world/                 # 场景、材质、程序化 CanvasTexture
│   ├── entities/              # 交互物（门、灯、纸人、供桌、棺木）
│   ├── systems/               # 音效（Web Audio 合成）、状态、存档
│   └── ui/                    # HUD、移动端按钮
├── assets/                    # 少量非程序化资源（若有）
├── docs/
│   ├── bible/                 # 世界观 canon：人物、家族、时间线、地名表
│   ├── outline/               # 已上线章节大纲（公开）
│   ├── spoiler/               # 未上线章节谜底（剧透区，README 标注）
│   └── tech/                  # 技术复盘：单文件架构取舍、程序化贴图、移动端适配
└── tools/                     # 校验脚本（node --check、线索可达性校验等）
```

### 7.4 开源范围
- 公开：游戏代码、序章《茨溪》完整实现、已上线章节大纲、世界观 canon（人物/家族/时间线/杜撰地名表）、技术复盘
- 脱敏后公开：后续章节大纲——保留世界观设定与人物弧光，抽走谜底与反转
- 暂不公开：`docs/spoiler/` 下的终局设计、角色命运表

---

## 八、信息来源

1. Open Source Stack Exchange — 游戏同时公开与商业化的许可证模型：https://opensource.stackexchange.com/questions/10906
2. rightshold.com — MIT/GPL/AGPL 与闭源 SaaS（含"发给浏览器的 JS 即副本"）：https://www.rightshold.com/answers/can-i-use-mit-gpl-or-agpl-code-in-a-closed-source-saas
3. github.com/momozi1996/awesome-chinese-folk-game — 中式民俗恐怖开源仓库，代码 MIT / 内容 CC BY-NC-SA 双许可实例
4. dev.to/tobeficv — 单 HTML 文件 3D 游戏开源源码（AGPL-3.0）与架构取舍复盘
5. itdojp.github.io — 路径式双许可仓库的 LICENSE-SCOPE 落地写法
6. macmyths.com — GitHub 作品集 README 的硬性要求
7. dredyson.com — 可玩 demo + 视频 + 源码 + 复盘 的四件套转化率复盘
8. stackpractices.com — CONTRIBUTING 模板按项目规模裁剪的清单
9. blog.csdn.net/gitblog_00015 — CC 六种许可证与软件许可证的适用边界
10. hqwc.cn / blog.csdn.net/weixin_31961675 — Three.js 项目目录结构实践
11. sast.gov.cn（上海市科协·柯律师信箱，北京大成(上海)律所答复）— 开源不等于放弃著作权、可依协议追责
12. madgercoin.com — 公开 World Bible 作为版本化协作 canon 的实践
*（内容由AI生成，仅供参考）*
