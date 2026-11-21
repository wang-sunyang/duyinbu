---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_74f4ff7ce59a11f1bfe1525400dc9a98
    ReservedCode1: M/fIdLXmMFTKB0TfoHjAD1DNpdrr4yBPsc1PPi7Lmfsp1gncD0Yem04vSCiLrYZre7tURrcNqOHn/TpYqVlFnBjSPVVhK1U9emSWWC6JUFlGh+zGLegjFEnhgIEAFeVtPJpkWJYdAqm4sHCn09SB8RqHbXApQMqxcx0THrLZL7i/378CoTuxC4sRAtY=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_74f4ff7ce59a11f1bfe1525400dc9a98
    ReservedCode2: M/fIdLXmMFTKB0TfoHjAD1DNpdrr4yBPsc1PPi7Lmfsp1gncD0Yem04vSCiLrYZre7tURrcNqOHn/TpYqVlFnBjSPVVhK1U9emSWWC6JUFlGh+zGLegjFEnhgIEAFeVtPJpkWJYdAqm4sHCn09SB8RqHbXApQMqxcx0THrLZL7i/378CoTuxC4sRAtY=
---

# 路线：一期维持现状，二期再谈双轨

**English summary** — Decision of 2026-11-21: Phase 1 keeps a single track. Nothing in the story's core is adjusted for publishing approval. A mainland-facing "disenchanted" edition is a **Phase 2 option only**, not current work, and it starts only after overseas distribution is running. Phase 2 pre-work is three zero-cost habits, listed below — no rewrite, no split files.

> 决策日期：2026-11-21。一期维持现状，不为过审改内核；国内版（祛魅版 / 双轨制）列为二期备选，非当前工作项。

---

## 一期 · 维持现状

**目标**：把作品做成它本来的样子，并在海外跑通发行。国内只做非可玩形态的露出（设定文本、美术、考据、创作记录、赞助）。

**一期做什么**

- 内容按原设计推进：不解释、不补人、缺口保留。
- 发行只走一条轨：Steam / itch.io，海外收款。
- 国内露出限于不可玩形态：设定、图、创作记录、爱发电赞助。
- 执行[合规清单](COMPLIANCE.md)中的四件待办——全部零成本，不改内核，不改一句台词。

**一期明确不做**

| 不做的事 | 原因 |
|---|---|
| 为过审调整结局、补充解释、填上缺口 | 内核即「缺口是设计」，改写等于另一部作品，且不保证过 |
| 申请版号、找出版社合作 | 需公司主体 + 题材价值观重构，成本≈重做，且结果不可控 |
| 在国内上线任何可玩形态，包括「小范围测试」 | 所有测试形态均须接入实名与防沉迷，个人无通道 |
| 打赏满额解锁内容 | 属变相销售，同时触发版号与经营性资质要求 |
| 提前宣传未存在的页面 | 没做好的东西不放链接 |

**一期验收标准**：四件待办全部勾选；仓库不含任何在线可玩入口；海外发行链路跑通（能收款、能被访问、能交付）。

---

## 二期 · 双轨制备选（未启动）

### 触发条件

**海外发行跑通之后**再启动。未跑通之前，二期不占用任何工时，也不进入讨论。

理由是顺序问题：一期没跑通，说明作品与海外读者的匹配尚未验证；此时投入国内版，等于在未验证的产品上做一个更难的版本。

### 三件零成本预备（现在就可以顺手做）

这三件事不增加工作量，只是写文档时多写一行的习惯。它们的作用是——真到二期那天，账是清的，不用回头翻聊天记录。

#### 1. 文本分轨标记

在剧本与设定文档里，用注释给段落打两种标记：

- `[内核]`——删掉或改写就会使「缺口是设计」失效的部分。
- `[表皮]`——地方名、称谓、具体仪式道具、可替换的表述层。

判断标准只有一条：**改动它，是否削弱「解释不了」这件事本身。**

标记以注释形式存在，不拆文件、不建分支、不影响阅读。

#### 2. 素材隔离

主线美术、音效独立存放；国内版若要另起一套，单独目录，不共用可变资源。

```
assets/
├── main/     # 主线，定稿后锁定
└── cn/       # 国内版备选（二期才建）
```

共用的只能是完全中立的东西（UI 基础件、无民俗指向的环境底噪）。带符号、带仪式指向的资源一律不共用。

#### 3. 缺口台账

每章单独记一行：本章「解释不了的细节」是什么。

一行一条，不写分析。累积起来就是一份清单，二期时用来判断——哪些缺口必须保留（内核），哪些只是表现手法（可替换）。现在不判断，只记录。

### 隔离方式：只有一种有效

**不同目录 + 不同时间 + 主线先定稿锁定。**

同一份文本同时服务两个版本，是最容易失控的做法：改一处为过审，主线也跟着变了，而改动是渐进的、不会报错，等发现时已经找不回原稿。

所以顺序必须是：主线定稿 → 锁定 → 再开另一套。反过来做，两版都会废。

### 国内版的技术路线（若启动）

优先走**外部框架**，不动正文：

- 作者序 / 后记：交代创作立场与虚构声明。
- 民俗考据附录：把「哪些是真民俗、哪些是为叙事编的」讲清楚。
- 现实注解：作品边界上的一行提醒。

这条路线的好处是——**不改一句台词**。作品还是那部作品，只是外面多包了一层说明。它能不能解决审查问题尚不确定，但它是唯一不损伤作品的方案；若要动到正文，那就不做。

---

## 时间线

| 阶段 | 状态 | 前置条件 |
|---|---|---|
| 一期：维持现状 + 四件待办 | 进行中 | — |
| 一期：海外发行跑通（Steam / itch.io） | 未开始 | demo 完成度、商店页、收款链路 |
| 二期：双轨制预备转正式 | 未启动 | 海外发行跑通 |
| 二期：国内版是否真的做 | 未决策 | 届时再定，现在不预设结论 |

---

## 相关文档

- [COMPLIANCE.md](COMPLIANCE.md) —— 合规状态、四件待办、红线依据
- [README.md](README.md) —— 项目说明与免责声明

---

*最后更新：2026-11-21*
*（内容由AI生成，仅供参考）*
