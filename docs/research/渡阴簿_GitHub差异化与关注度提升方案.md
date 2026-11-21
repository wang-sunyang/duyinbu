---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_fc9d3ccbe58d11f19db6525400638852
    ReservedCode1: iVKCVEcKsVCX1BJ3JlGx1Nxz4mdnBa7GEd88TFTQlVUrDpOc/KEUOHOpwSHNx6wujUjsZhwh/nYbWE8zBIjn8B3RMQOpC7aJiffDcYg71fK2UhkMw/GvbbGVXqu24O5/7uFfJjKjCr5RCFMaGVJdyVtNJWaCFlmggi7EVNHRGQfmmJz0Iu5BrFJIaXE=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_fc9d3ccbe58d11f19db6525400638852
    ReservedCode2: iVKCVEcKsVCX1BJ3JlGx1Nxz4mdnBa7GEd88TFTQlVUrDpOc/KEUOHOpwSHNx6wujUjsZhwh/nYbWE8zBIjn8B3RMQOpC7aJiffDcYg71fK2UhkMw/GvbbGVXqu24O5/7uFfJjKjCr5RCFMaGVJdyVtNJWaCFlmggi7EVNHRGQfmmJz0Iu5BrFJIaXE=
---

# 《渡阴簿》GitHub 差异化与关注度提升方案

> 目标：**让一个单人独立项目的仓库，看起来像一支有组织的团队在做一件值得被记住的事。**
> 
> 核心逻辑：GitHub 关注度的本质不是"代码多优秀"，而是**"这个故事值不值得别人转发"**。
> 所以所有动作都围绕两件事展开：① 让人一眼看懂你在做什么 ② 让人看完之后忍不住分享。

---

## 一、差异化定位（你凭什么被记住）

### 1.1 一句话定位（必须钉死）

不要写"一款中式恐怖游戏"——这句话毫无信息量。换成：

```
Duyinbu: The Ferrying Ledger — a single-file, zero-dependency Chinese folk-horror game you can play by double-clicking an .html file.
```

中文副标题：

```
渡阴簿 · The Ferrying Ledger —— 双击就能玩的零依赖中式恐怖游戏，附带一部从唐大中九年写到今天的千年因果史。
```

**为什么有效**：三组对比词同时出现——single-file / zero-dependency / double-clicking。这三个词组合在一起，本身就是稀缺性声明。同类竞品没有同时满足这三点的。

### 1.2 三个差异化锚点

| 锚点 | 具体表现 | 为什么能打动人 |
|---|---|---|
| **"双击即玩"** | 根目录 `index.html`，无构建、无安装、无 npm | 对非技术玩家是降维打击；对技术玩家是反常识挑战 |
| **"千年同构律"** | 同一件事做了二十三次，855→1938→2026 对照表 | 这是叙事层面的钩子，不是技术噱头 |
| **"十二家轮值"** | 子时那一格空着，读者自己数出来 | 自带传播性，不需要任何宣传 |

把这三个锚点全部塞进 README 首屏的前三行。**不要等读者往下翻。**

### 1.3 对标物选择（决定你的参照系）

不要跟《纸嫁衣》比——那是商业大作，比了显得自己渺小。要跟这些比：

- **founders-way/founders-way** — 单 HTML 3D 游戏，AGPL-3.0，Star 数可观
- **awesome-chinese-folk-game** — 同类题材合集，MIT+CC BY-NC-SA 双许可
- **itch.io 上的 indie horror** — 同赛道但不同形态

**话术模板**："Unlike commercial titles that require downloads and installs, Duyinbu ships as one file..."

这样既承认差距，又划出你自己的赛道。

---

## 二、README 首屏设计（转化率引擎）

首屏必须在一页内完成以下动作：

### 2.1 结构模板

```markdown
# Duyinbu: The Ferrying Ledger

[![License](...)](...) [![Stars](...)](...) [![Play](...)](...)

## Play now (no install)

[▶️ PLAY DEMO](https://nightglean.github.io/duyinbu)   [📖 READ THE BIBLE](docs/bible/)   [📜 CHINESE VERSION](README.zh-CN.md)

A single-file Chinese folk-horror game with zero dependencies. Double-click index.html to play.

[![Demo GIF]()]()

## What this is

One sentence that does the work of three paragraphs.

## Why it exists

The core proposition in blockquote form.

## Structure

Table of contents for the repo.

## How to contribute

Link to CONTRIBUTING.md.

## License

Path-based dual licence summary table.
```

### 2.2 关键细节

1. **GIF 必须是游戏画面，不是 logo**。放一张玩家视角的截图动图，带 UI 文字（红烛、纸钱、铜铃），让人一眼看到"这是个恐怖游戏"而不是"这是个网页"。
2. **按钮用 emoji 前缀**。▶️ 📖 📜 这种符号在移动端和暗色主题下识别度极高。
3. **中英文切换放在第一行**。英文优先，中文版反向指回。这是国际读者的默认预期。
4. **许可证徽章放第二行**。AGPL + CC BY-NC-SA 的组合本身就是一种态度表达，很多人会因为这个而点进来。

### 2.3 绝对不要做的事

- ❌ 放一张精美的概念图当封面——那是美术的事，不是 README 的事
- ❌ 写"本项目正在开发中"——没人关心开发进度，只关心能不能玩
- ❌ 堆砌技术栈列表——除非技术栈本身就是卖点（这里不是）
- ❌ 放作者照片或自我介绍——作品集项目不需要人设

---

## 三、内容资产（让人愿意转发的东西）

GitHub 上真正被转发的从来不是代码，而是**故事**。准备四样东西：

### 3.1 千年时间轴长图

把 855–2026 的时间轴做成一张横向长图，标注每个节点的事件和家族。这张图的传播力远超任何文字描述。

**制作要点**：
- 横轴是时间，纵轴是分家族的时间线
- 颜色按家族区分（孙家纸扎=暖黄、何家宗族=深灰、柳家傩戏=靛蓝……）
- 最右边留白一格，写上"子时无人当值"
- 底部一行小字："同一件事，一千年做了二十三次。"

这张图可以发微博、小红书、Twitter、Reddit，每一处都是引流入口。

### 3.2 十二家轮值时钟盘

圆形时钟盘，十二格，每格一个姓 + 属相 + 判词，子时那格留白。

**为什么它值钱**：
- 它是"考据党"的最爱——有人会逐字逐句核对地支对应关系
- 它可以做成壁纸、手机锁屏、鼠标垫
- 它在视觉上足够简洁，适合社交媒体传播

### 3.3 绝谱十三页透光效果视频

如果采用 B 版方案，录一段十三页叠起来透光的短视频，墙上投出一个缺口方框。

**时长控制在 15 秒以内**，配一段低频嗡鸣音效。这类内容在抖音/B站/TikTok 的传播效率极高。

### 3.4 "子时那一格是谁"悬念帖

这不是素材，而是**话题**。在知乎、豆瓣、贴吧发帖：

> "我在一个开源恐怖游戏的设定集里发现了一个问题：十二家轮值，子时那格是空的。谁去接引那个时辰亡故者的魂？"

然后引导大家去看仓库。这个话题天然带有讨论属性，评论区就是免费的推广渠道。

---

## 四、GitHub 运营动作（低成本高回报）

### 4.1 Issue 模板（自动弹出）

创建 `.github/ISSUE_TEMPLATE` 目录，放两个模板：

**bug_report.md**：
```yaml
name: Bug Report
description: Report a bug or compatibility issue
body:
  - type: markdown
    attributes:
      value: "Please include browser/version, OS, steps to reproduce."
  - type: textarea
    id: description
    attributes:
      label: What happened?
      placeholder: Expected vs actual behavior
  - type: textarea
    id: reproduction
    attributes:
      label: Steps to reproduce
      placeholder: Step-by-step instructions
  - type: textarea
    id: environment
    attributes:
      label: Environment
      placeholder: Browser, OS, device model
```

**feature_request.md**：
```yaml
name: Feature Request
description: Suggest something new
body:
  - type: markdown
    attributes:
      value: "**Note:** This is a portfolio project, not a product roadmap. I may not implement your suggestion, but I will read every request."
  - type: checkboxes
    id: scope
    attributes:
      label: Does this fit the project?
      options:
        - label: It improves accessibility or performance without adding dependencies
        - label: It adds a new locale translation
        - label: It fixes a real bug
  - type: textarea
    id: proposal
    attributes:
      label: Your idea
```

**作用**：降低提 issue 的心理门槛，同时过滤掉不符合范围的需求。

### 4.2 标签体系

不要用 `bug/enhancement/help wanted` 这套通用标签。改用有辨识度的：

| 标签 | 含义 |
|---|---|
| `folklore-research` | 民俗研究类 PR |
| `mobile-compat` | 移动端兼容 |
| `audio-synth` | 音频合成相关 |
| `texture-procedural` | 程序化贴图 |
| `spoiler-free` | 已确认不含剧透的内容 |
| `needs-review` | 需要维护者审核 |

**技巧**：每合并一个 PR，就在 commit message 里带上对应的标签关键词。这样仓库的标签云会自动形成一套"项目画像"。

### 4.3 Release 发布节奏

不要等"完成"才发 release。按里程碑发：

| 版本 | 内容 | 目的 |
|---|---|---|
| v0.1 | 序章《茨溪》可玩 demo | 建立第一印象 |
| v0.2 | 第一章《纸扎铺》完整流程 | 证明项目可持续推进 |
| v0.3 | 第二章《傩面》+ 移动端适配 | 扩大受众 |
| v0.4 | 第三章《水袖》+ 性能优化 | 巩固口碑 |
| v0.5 | 第四章《归乡》+ 全章节奏统一 | 接近完整版 |
| v1.0 | 五章完结 + 世界观圣经公开 | 正式交付 |

每次 release 附一篇简短说明，重点讲**这次解决了什么问题**，而不是罗列改动。

### 4.4 星标激励（谨慎使用）

不要在 README 里写"请给我 Star"——这会显得廉价。但可以这样做：

- 在 release notes 末尾加一句："If this game gave you chills, consider starring the repo so others can find it too."
- 或者更隐晦地：在 README 顶部放一个 Star 计数徽章，数字本身就有社会证明效应。

---

## 五、外部流量入口（不依赖 GitHub）

GitHub 只是终点之一。提前布局四个入口：

### 5.1 itch.io 页面

虽然不支持支付宝微信，但它支持 Pay What You Want，且自带社区推荐机制。上传 demo 后，标题写清楚"Single-file, no install required"。

### 5.2 B站/抖音短视频

录制 15 秒的游戏片段，配上字幕："这是一个不用下载就能玩的中式恐怖游戏"。这类内容的完播率极高。

### 5.3 微信公众号/知乎专栏

写一篇长文，题目可以是《我用一个 HTML 文件做了一个中式恐怖游戏》，正文穿插时间轴图和轮值盘。文章末尾附上仓库链接。

### 5.4 Twitter/X 国际圈

用英文发一条推文，配图是那张缺口方框的透光效果图，文案：

> "I built a Chinese folk-horror game as a single HTML file. No install, no build, just open it. There's also a missing family in the roster—twelve families, one empty hour. What do you think happened? #indiegame #chinesefolkhorror"

这条推文的评论区和转发量决定了你能不能进入国际独立游戏圈子。

---

## 六、风险与底线

### 6.1 不要做的事

- ❌ 买星刷榜——一旦被识破，信誉归零
- ❌ 抄袭其他项目的 README 风格——会被一眼看穿
- ❌ 过度承诺功能——没做完的东西不要写在 README 里
- ❌ 把未公开的剧情放进 public 分支——剧透政策第一条

### 6.2 必须守住的东西

- ✅ 单文件的纯粹性——任何新增依赖都要经过严格审查
- ✅ 叙事的完整性——大纲已经写完的部分不动
- ✅ 许可的一致性——路径式双许可贯穿始终
- ✅ 诚实的态度——已知缺陷如实列出，不美化

---

## 七、一句话总结

> **GitHub 关注度不是求来的，是被"值得记住的故事"吸引来的。**
> 
> 你的武器不是代码质量，而是：一个能双击就玩的中国式恐怖游戏 + 一部写了千年的因果史 + 一个永远填不满的子时空位。
> 
> 把这三件事讲清楚，剩下的交给算法和人性的好奇心。
*（内容由AI生成，仅供参考）*
