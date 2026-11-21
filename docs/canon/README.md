---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_be0bbf7be5be11f19db6525400638852
    ReservedCode1: X6FLpwoXH73TBDhxZNXBlMK8Rkphk64W4BUrx3a2mj8I1/klSmNwLi23JWleECZDAwA2dqY/NLFeJVQGvV+ecLt0+/csB8Yz40APZ7gqFElUBPyHKacHGTNVflDEcH+t30M0uQn/+pS0i+6+soMRU7spMC6gnzZeMRIUJguPoQleSKHvbzs1F5rdD3w=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_be0bbf7be5be11f19db6525400638852
    ReservedCode2: X6FLpwoXH73TBDhxZNXBlMK8Rkphk64W4BUrx3a2mj8I1/klSmNwLi23JWleECZDAwA2dqY/NLFeJVQGvV+ecLt0+/csB8Yz40APZ7gqFElUBPyHKacHGTNVflDEcH+t30M0uQn/+pS0i+6+soMRU7spMC6gnzZeMRIUJguPoQleSKHvbzs1F5rdD3w=
---

# canon/ 使用说明（先读这一页）

> 四层 canon 的落地目录。**冲突判定顺序：`NUMBERS.md` → `L0_铁律清单.md` → `宇宙运营架构.md` → Bible v2.1 → 三分册 → L2 → L3。**
>
> **结构变更（v3.0）**：宇宙层不写死章数，「五章」只是第一部的事实。新作品立项先读 `宇宙运营架构.md`，108 人名一律查 `百八名录.md`。
>
> **增长变更（v3.1）**：108 是**奇点**不是天花板。簿子靠续卷变厚：总格 `108+12(N−1)`、有名 `107+11(N−1)`、空 `=N`。户数恒 12，出场开口恒 ≤32。详见 `宇宙膨胀规则.md`。
>
> **物件变更（v3.2）**：另册**全系列只有 1 本，只有 11 格**——第 12 格**连纸一起被撕走**，永远找不到。它不是第四本谱，是走脚接单的**存根（物证）**。主簿缺一格是「留白」，另册缺一格是「被拿走」。详见 `另册_存根.md`、R-029、W-11。

## 文件清单

| 文件 | 作用 | 层级 | 改动要求 |
|---|---|---|---|
| `宇宙运营架构.md` | **主结构文件**：三层划分、作品接口 W-1—W-7、108 三层用法、长线节奏 | L1 系列层 | 每部作品立项先过七条接口 |
| `百八名录.md` | **卷一·奇点册**：12 户 × 9 代 = 108 格（有名 107 + 洞 1），**永冻** | L1 系列层 | 不可改；开口须一进一出 |
| `宇宙膨胀规则.md` | **增长引擎**：奇点模型、续卷公式、四条膨胀路径、§4.1 另册接口、W-8—W-10 | L1 系列层 | 每部立项按公式算三数 |
| `另册_存根.md` | **走脚另册（全系列唯一 1 本）**：11 格（第 12 格连纸撕走）、11 户印记各缺一笔、每部 ≤1 次「找第 12 格」 | L1 物件层 | 不可增第二本；不得补/找到第 12 格；不解释撕口与划痕 |
| `NUMBERS.md` | 全部可核数字的唯一来源（60+ 项） | 数字权威 | 先写 RULINGS → 改本表 → 改引用处 |
| `L0_铁律清单.md` | 20 条冻结铁律，带 A-01—A-20 断言 | L0 | 只能换作品，不能修 |
| `RULINGS.md` | 29 条裁决日志（至 R-029）+ P-01—P-04 待决 | 裁决 | 只追加，不改写历史条目 |
| `登场清单.md` | 叙事层人物台账（29 人）与降级清单 | L1 | 加人前先查配额 |
| `渡阴簿_设定总纲_World_Bible_v2.0.md` | 权威散文文本（**内容 v2.1**，543 行；文件名保留 v2.0 以免断引用） | L1 | 新增设定须找到归属章节 |
| `分册/时间轴与人物_分册.md` | 年表、阶段、谱系、人物档案 | L1 | 数字回指 NUMBERS |
| `分册/家族与走脚_分册.md` | 十二家细节、玩法禁忌、七段路 | L1 | 轮值表恒 12 行 |
| `分册/空间与美学_分册.md` | 三层地理、场景、材质声音符号 | L1 | 符号不许被解释 |
| `check_canon.py` | 十类校验脚本（V1—V10） | 工具 | 改校验逻辑须同步本条 |
| `首份矛盾清单.md` | 脚本输出（当前 BLOCKER 0） | 报告 | 每次改正典后重跑 |
| `l0_hashes.json` | L0 条目哈希（冻结用） | 数据 | 由脚本自动写 |
| `CHANGELOG.md` | 版本演进 | — | 升版时追加 |

## 日常三步

```bash
cd docs/canon
python3 check_canon.py            # 只看，不写盘
python3 check_canon.py --write    # 重写 首份矛盾清单.md
# 主干不含游戏源码，V1/V2 默认跳过；要校验轮值表与代码 case 的一致性，把 Release 解包后的 index.html 指进来：
python3 check_canon.py --code /path/to/index.html
# 或
DUYINBU_CODE=/path/to/index.html python3 check_canon.py
```

两种结论都正常：

| 场景 | 结论 | 说明 |
|---|---|---|
| 主干直接跑（未指定 `--code`） | `BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 1 ｜ PASS 44` | MINOR 那条就是「V2 代码校验跳过」，属预期 |
| 指定含轮值 switch 的源码 | `BLOCKER 0 ｜ MAJOR 0 ｜ MINOR 0 ｜ PASS 48` | 完整口径 |

1. **改任何数字**：先 `RULINGS.md` 加条目 → `NUMBERS.md` 改值并记变更记录 → 再改 Bible/分册。
2. **改任何 L0**：两人复核（本人 + 24 小时后自审）→ 改 `L0_铁律清单.md` → 脚本会因哈希变化报警，属预期。
3. **加任何人物**：`登场清单.md` 记一行 → 跑脚本查配额 → 超 32 必须先降级。

## 校验能抓什么、抓不到什么

**能抓**：轮值表与代码 case 不一致、case 数不等于 11、出现 `case '子'`、`default` 不是 `undefined`、总人数越界、家族配额越界、降级名单混入叙事层、对外文本命中 10 个禁用词、正文年份未登记、L0 条数/`[LOCKED]`/断言缺失、Bible 超 550 行、二级标题未标层级。

**抓不到**（必须人看）：

- 设定是否**好看**、人物是否有戏。
- L2 传疑条目之间的**互斥**是否成立（脚本不判语义）。
- "空缺只有一个来源"这条总闸是否被新怪事悄悄开了第二个口子。
- 序章四块砖是否真的立住。

## 三条不许做的事

1. 不许为了让脚本变绿而改铁律或补 `case '子'`。
2. 不许在本目录之外另建"第二份数字"。
3. 不许删条目——只能降级（L0 不许降，只能换作品）。
*（内容由AI生成，仅供参考）*
