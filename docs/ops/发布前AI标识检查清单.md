---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_1e76a7ece65811f1bfe1525400dc9a98
    ReservedCode1: 9i63x3hNGMSoISPGOZ//M5QFhuuma7Y10X9gglQYWQtQ+2B2NSN9PahWL0s0Xaut5iTGG1hfmjyebcexX9VW51dJu6pvlTU7nGNc74gXwICwxMUxmUt42sGo0zGMW9q4UBZwgM8lJJa6fD6CYz041QQC4eech1ImtdEFdz+Q18fsSd7ZHZtzmdeODgI=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_1e76a7ece65811f1bfe1525400dc9a98
    ReservedCode2: 9i63x3hNGMSoISPGOZ//M5QFhuuma7Y10X9gglQYWQtQ+2B2NSN9PahWL0s0Xaut5iTGG1hfmjyebcexX9VW51dJu6pvlTU7nGNc74gXwICwxMUxmUt42sGo0zGMW9q4UBZwgM8lJJa6fD6CYz041QQC4eech1ImtdEFdz+Q18fsSd7ZHZtzmdeODgI=
---

# 发布前 AI 标识检查清单

> 不是一次性任务，是**每个发布节点**都要重跑一遍的动作清单。
> 背景与依据见仓库根 [AIGC.md](../../AIGC.md)。机器可检的项由 [`check_aigc.py`](check_aigc.py) 负责，人工判断的项由本页负责。

---

## 一、每次提交前（机器可检）

```bash
python3 docs/ops/check_aigc.py
```

脚本校验四项，任一不过即退出码 1：

| # | 校验项 | 不过意味着什么 |
|---|---|---|
| C-1 | 全仓库不存在已废弃的厂商示例编码（原始值见 `AIGC.md` 第一节） | 伪标识回流，撞《标识办法》第十条 |
| C-2 | 不存在 YAML / front-matter 形式的 `AIGC:` 结构化头 | 有人又把元数据当显式标识用 |
| C-3 | 非豁免 Markdown 文末含可见标识（`AI 生成初稿`等） | 新增文档漏标 |
| C-4 | 法律文本（`LICENSE`、`LICENSE-SCOPE.md`、`THIRD_PARTY_NOTICES.md`）不含 AI 标识 | 权利文本被误标 |

豁免范围：`AIGC.md` 本身（它就是声明页）、`docs/legacy/`（旧稿只保留尾注，正文不再修订）、上述法律文本。

---

## 二、人工过一遍（脚本管不了）

- [ ] 新写的文档，正文里是否真的以人为主？AI 若只做了错别字润色，不必标；若整段结构是 AI 出的，必须标。
- [ ] 显式标识是否在**可见位置**、且是纯文本？没有藏进 HTML 注释、没有用同色字、没有塞进折叠块。
- [ ] 有没有把"仅供参考""不作为正式设定"之类的话贴在 `docs/canon/` 里？正典是唯一事实源，不许自贬。
- [ ] 仓库外发布的图（立绘、海报）画面内是否带可感知标识？原图元数据是否保留、未被二次压缩抹除？
- [ ] 对外文案里有没有出现"全部由人类创作"这类与事实不符的说法？

---

## 三、按发布节点追加

### T1 · 仓库转 public

- [ ] `AIGC.md` 的入口从 README 文末提升到**顶部可见段落**，不能只靠一个链接埋在第 240 行之后
- [ ] README 中英双版的 AI 参与表与 `AIGC.md` 内容一致
- [ ] 跑 `check_aigc.py`，全绿
- [ ] 确认仓库内无 API Key、无真实主体信息、无第三方受版权素材

### T2 · itch.io / Steam

- [ ] itch.io 项目编辑页 **AI Disclosure 为必填**，如实选择"文字内容 AI 辅助生成"
- [ ] Steam Content Survey 第三部分勾选 Pre-Generated / Live-Generated 对应项
- [ ] 商店页描述与预告文案中披露 AI 参与范围，措辞与 `AIGC.md` 对齐
- [ ] 注意区分：demo 的实时画面**不属于** AI 生成内容，不要多标；文字与宣传图**必须**标

### T3 · 境内应用商店上架

- [ ] 按《标识办法》第七条准备显式标识材料与隐式标识说明，供平台核验
- [ ] 隐式标识若确需写入，按 GB 45438-2025 附录 E 的 JSON 字符串格式，`ContentProducer` 填**名称**
- [ ] 不复制任何第三方的统一社会信用代码

### T4 · 出版 / 影视改编

- [ ] 图书封面或封底醒目位置告知"本书含 AI 生成内容"
- [ ] 广电视听、微短剧另有专门标注规范，另查当时生效版本
- [ ] 合同层面确认 AI 参与范围的披露义务由谁承担

---

## 四、六条红线（任何节点都不许破）

1. 不删除由真实 AI 平台嵌入的隐式元数据。
2. 不用翻转、裁切、遮盖、二次压缩淡化标识或水印。
3. 不自造 27 位编码，不复用他人统一社会信用代码。
4. 不在许可证等法律文本上添加 AI 标识。
5. 不在对外宣传中声称"完全由人类创作"。
6. 不把正典标成"仅供参考"。

---

## 五、为什么这套做法成立

不是"少标"，是"按义务边界标"：

- 义务是否成立，取决于**主体身份**与**行为**，不取决于内容里有多少 AI 成分。个人、私有仓库、不提供生成式 AI 服务，就不是《标识办法》第二条意义上的服务提供者。
- 但**披露义务**与**标识义务**是两件事。标识义务不成立，不等于可以不说。所以 `AIGC.md` 写得很细，README 里也留着对照表——该说的全说，只是不用伪造编码去"演"合规。
- 真正的硬约束在发布节点：平台核验要的是显式标识可见、隐式标识可查、宣传不虚假。这三条本仓库全部满足。

---
> AI 生成初稿，人工裁校定稿。2026-11-22
*（内容由AI生成，仅供参考）*
