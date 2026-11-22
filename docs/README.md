# docs/ · 文档总索引

> 这里放《渡阴簿》全部成文文档：正典、剧本、设定、考据、运营记录，以及被取代的旧稿。
>
> 一条规则压住其余所有规则：**数字只信 `canon/`，故事只信 `story/`；两者冲突时改 `story/`。**

## 先读哪一页

| 你想做什么 | 从这里进 |
|---|---|
| 知道这游戏讲什么 | 仓库根 [README.zh-CN.md](../README.zh-CN.md) |
| 写新章节、给新作品立项 | [canon/README.md](canon/README.md) → [`canon/宇宙运营架构.md`](canon/宇宙运营架构.md) |
| 查一个数字 | [`canon/NUMBERS.md`](canon/NUMBERS.md) |
| 查一个人名 | [`canon/百八名录.md`](canon/百八名录.md)、[`canon/登场清单.md`](canon/登场清单.md) |
| 改一句已经定下来的话 | [`canon/RULINGS.md`](canon/RULINGS.md) 先加一条裁决，再改引用处 |
| 看剧本 | [story/](story/) |
| 找考据和灵感 | [`research/渡阴簿_民俗考据清单.md`](research/渡阴簿_民俗考据清单.md) |
| 动手画立绘、做海报 | [`design/渡阴簿_美术规格书_立绘与海报.md`](design/渡阴簿_美术规格书_立绘与海报.md) |

---

## canon/ — 正典

唯一事实源。四层结构（L0 铁律 / L1 系列层 / L2 传疑 / L3 表现），版本 **v3.3**（v3.3 为程序类，正典事实零变动）。

| 文件 | 是什么 |
|---|---|
| [`canon/README.md`](canon/README.md) | 使用说明。**改任何东西之前先读这一页** |
| [`canon/宇宙运营架构.md`](canon/宇宙运营架构.md) | 主结构文件：三层划分、作品接口 W-1—W-11、长线节奏 |
| [`canon/百八名录.md`](canon/百八名录.md) | 卷一·奇点册：12 户 × 9 代 = 108 格（有名 107 + 洞 1），永冻 |
| [`canon/宇宙膨胀规则.md`](canon/宇宙膨胀规则.md) | 增长引擎：奇点模型与续卷公式，108 是起点不是上限 |
| [`canon/另册_存根.md`](canon/另册_存根.md) | 走脚另册：全系列唯一 1 本、11 格，第 12 格连纸撕走 |
| [`canon/渡阴簿_设定总纲_World_Bible_v2.0.md`](canon/渡阴簿_设定总纲_World_Bible_v2.0.md) | 权威散文文本（内容 v2.1，543 行；文件名保留 v2.0 以免断引用） |
| [`canon/L0_铁律清单.md`](canon/L0_铁律清单.md) | 20 条冻结铁律，带 A-01—A-20 断言。只能换作品，不能修 |
| [`canon/NUMBERS.md`](canon/NUMBERS.md) | 全部可核数字的唯一来源 |
| [`canon/RULINGS.md`](canon/RULINGS.md) | 裁决日志：R-001—R-030，另有 P-01—P-04 待决 |
| [`canon/登场清单.md`](canon/登场清单.md) | 叙事层人物台账与降级档案 |
| [`canon/分册/`](canon/分册/) | 三分册：时间轴与人物 / 家族与走脚 / 空间与美学 |
| [`canon/check_canon.py`](canon/check_canon.py) | 十类校验脚本 V1—V10 |
| [`canon/首份矛盾清单.md`](canon/首份矛盾清单.md) | 脚本上一次的输出 |
| [`canon/l0_hashes.json`](canon/l0_hashes.json) | L0 条目哈希，冻结用 |
| [`canon/CHANGELOG.md`](canon/CHANGELOG.md) | 正典版本演进 |

## story/ — 剧本

| 文件 | 是什么 |
|---|---|
| [`story/渡阴簿_系列剧本大纲.md`](story/渡阴簿_系列剧本大纲.md) | 五章大纲：分场、动机、每章那一根钉子 |
| [`story/渡阴簿_系列剧本大纲_千年线完整版.md`](story/渡阴簿_系列剧本大纲_千年线完整版.md) | 加上千年线的完整版，人物档案更细 |
| [`story/渡阴簿_收脚方有德_五场戏.md`](story/渡阴簿_收脚方有德_五场戏.md) | 单元人物《收脚》五场戏，走脚线的一次定调 |

## design/ — 设定与美术

| 文件 | 是什么 |
|---|---|
| [`design/渡阴簿_十二家矩阵表.md`](design/渡阴簿_十二家矩阵表.md) | 十二家矩阵定稿：姓、行当、禁忌、跨章关系 |
| [`design/渡阴簿_十二家轮值设定总表.md`](design/渡阴簿_十二家轮值设定总表.md) | 十二时辰轮值与家族对应，和代码同源 |
| [`design/渡阴簿_走脚副谱设定.md`](design/渡阴簿_走脚副谱设定.md) | 走脚这一支的行规、七段路、与主簿的关系 |
| [`design/渡阴簿_空的那一家_统一设定.md`](design/渡阴簿_空的那一家_统一设定.md) | 「空的那一家」唯一口径：为什么永远空着 |
| [`design/渡阴簿_美术规格书_立绘与海报.md`](design/渡阴簿_美术规格书_立绘与海报.md) | 立绘与海报的尺寸、色板、构图、文字规范 |
| [`design/渡阴簿_关系张力表.md`](design/渡阴簿_关系张力表.md) | 人物关系组的「谁欠谁／隔什么／差哪一步」与动作落点，内部工具表 |

## research/ — 研究与考据

| 文件 | 是什么 |
|---|---|
| [`research/渡阴簿_民俗考据清单.md`](research/渡阴簿_民俗考据清单.md) | 每一项民俗的出处、可信度、可用程度 |
| [`research/中式恐怖细分体系研究报告.md`](research/中式恐怖细分体系研究报告.md) | 中式恐怖的题材细分与代表作，找自己的位置 |
| [`research/中式恐怖地域分支扩容研究_第八至十四区.md`](research/中式恐怖地域分支扩容研究_第八至十四区.md) | 地域分支扩容：第八至十四区的地理与母题 |
| [`research/渡阴簿_国内合规性研究报告_2026-11-21.md`](research/渡阴簿_国内合规性研究报告_2026-11-21.md) | 版号、内容红线、发行路径的合规结论 |
| [`research/渡阴簿_GitHub开源方案研究报告.md`](research/渡阴簿_GitHub开源方案研究报告.md) | 开源策略与仓库形态的取舍 |
| [`research/渡阴簿_仓库命名研究报告.md`](research/渡阴簿_仓库命名研究报告.md) | 仓库名的候选与最终选择 |
| [`research/渡阴簿_HTML源码差异化方案.md`](research/渡阴簿_HTML源码差异化方案.md) | 单文件源码怎么做出辨识度 |
| [`research/渡阴簿_GitHub差异化与关注度提升方案.md`](research/渡阴簿_GitHub差异化与关注度提升方案.md) | 曝光路径与节奏 |
| [`research/Saltline-浏览器实测报告.md`](research/Saltline-浏览器实测报告.md) | 单文件 WebGL 同类的实测基准：耗时、体积、画面成本 |

## ops/ — 工程与运营记录

| 文件 | 是什么 |
|---|---|
| [`ops/渡阴簿_世界观稳定性方案_2026-11-21.md`](ops/渡阴簿_世界观稳定性方案_2026-11-21.md) | 让设定不再互相打脸的 30 天方案 |
| [`ops/渡阴簿_宇宙化改造报告_2026-11-21.md`](ops/渡阴簿_宇宙化改造报告_2026-11-21.md) | 从「一部作品」改成「一个宇宙」的改造记录 |
| [`ops/渡阴簿_奇点膨胀模型_2026-11-21.md`](ops/渡阴簿_奇点膨胀模型_2026-11-21.md) | 108 之后怎么办：续卷公式的推导 |
| [`ops/渡阴簿_四周落地验收报告_2026-11-21.md`](ops/渡阴簿_四周落地验收报告_2026-11-21.md) | 四周执行结果与指标核对 |
| [`ops/移出主干_操作说明.md`](ops/移出主干_操作说明.md) | 把 `index.html` 移出版本库主干的落地步骤与理由 |
| [`ops/发布前AI标识检查清单.md`](ops/发布前AI标识检查清单.md) | 每个发布节点要重跑的 AIGC 标识动作清单（T1 public / T2 Steam / T3 上架 / T4 出版） |
| [`ops/check_aigc.py`](ops/check_aigc.py) | AIGC 标识自检脚本：伪编码、伪头、尾注缺失、法律文本误标，四项一次跑完 |
| [`ops/渡阴簿_对外传播风险提示.md`](ops/渡阴簿_对外传播风险提示.md) | 九条禁忌的对外表述 + 六个传播风险口径、护城河、禁用清单与回应模板 |

## legacy/ — 已取代的旧稿

只读。不删，也不再改，留着看走过的路。

| 文件 | 被谁取代 |
|---|---|
| [`legacy/渡阴簿_设定总纲_World_Bible.md`](legacy/渡阴簿_设定总纲_World_Bible.md) | `canon/渡阴簿_设定总纲_World_Bible_v2.0.md` |
| [`legacy/渡阴簿_十二家矩阵表_草案.md`](legacy/渡阴簿_十二家矩阵表_草案.md) | `design/渡阴簿_十二家矩阵表.md` |
| [`legacy/渡阴簿_空的那一家_三版方案.md`](legacy/渡阴簿_空的那一家_三版方案.md) | `design/渡阴簿_空的那一家_统一设定.md` |

---

## 三条纪律

1. **不许在 `canon/` 之外另建第二份数字。** 别处的数字要么引用，要么删掉。
2. **改数字的顺序固定**：`RULINGS.md` 加裁决 → `NUMBERS.md` 改值并记变更 → 再改 Bible、分册、剧本。
3. **`legacy/` 只读。** 旧稿不修正，只标注被谁取代。

## 校验

```bash
cd docs/canon
python3 check_canon.py                 # 只看，不写盘
python3 check_canon.py --write         # 重写 首份矛盾清单.md
python3 check_canon.py --code /path/to/index.html   # 连轮值表与代码 case 一起校验
```

主干不含游戏源码（可玩文件只随 Release 发布），所以直接跑会跳过 V1/V2 的代码比对：

| 场景 | 结论 |
|---|---|
| 主干直接跑 | `BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 1 ｜ PASS 44`（那 1 条 MINOR 是「V2 代码校验跳过」，属预期） |
| 指定含轮值 switch 的源码 | `BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 0 ｜ PASS 48` |

脚本能抓：轮值表与代码不一致、case 数不对、出现 `case '子'`、`default` 不是 `undefined`、人数与家族配额越界、降级名单混进叙事层、对外文本命中禁用词、正文年份未登记、L0 条数/`[LOCKED]`/断言缺失、Bible 超行、宇宙层与另册接口断裂。

脚本抓不到，只能人看：设定好不好看、人物有没有戏、L2 传疑条目之间是否互斥、「空缺只有一个来源」有没有被新怪事开了第二个口子。

## 状态

- 正典版本 **v3.3**（另册存根 / W-11 / R-029；R-030 为程序类裁决，事实零变动）
- 最近一次完整校验：`BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 0 ｜ PASS 48`
- 2026-11-22：全部文档归入 `docs/`，按 canon / story / design / research / ops / legacy 六类归档
- 2026-11-22：AIGC 标识整改——移除 40 份文档的伪编码 YAML 头，统一为文末可见标识；新增仓库根 [AIGC.md](../AIGC.md) 作总声明，`check_aigc.py` 自检四项全绿

---

*文档目录本身不含许可授权，许可见仓库根 [LICENSE-SCOPE.md](../LICENSE-SCOPE.md)。*

> AI 生成初稿，人工裁校定稿。2026-11-22
