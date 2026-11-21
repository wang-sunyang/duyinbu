---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_924b2f73e58d11f19db6525400638852
    ReservedCode1: Q71c4NjNpbwXHULlgWkWnSZIsSP2GedrWqDXYEQjEwjybF4aHKscEihoeEYTOQXVGqP8oZBvMeSNOq8osuT/av0QhB6o+MfVdNM4W7hH6GAXve/gVEMPd+txxakD8u2VS/r9qPasPVwi1sJsvoukWwpV3qD9+2FbbNT/UKt3+e7E4ngynWkXJ1nSl3M=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_924b2f73e58d11f19db6525400638852
    ReservedCode2: Q71c4NjNpbwXHULlgWkWnSZIsSP2GedrWqDXYEQjEwjybF4aHKscEihoeEYTOQXVGqP8oZBvMeSNOq8osuT/av0QhB6o+MfVdNM4W7hH6GAXve/gVEMPd+txxakD8u2VS/r9qPasPVwi1sJsvoukWwpV3qD9+2FbbNT/UKt3+e7E4ngynWkXJ1nSl3M=
---

# 安全政策

**《渡阴簿》/ Duyinbu: The Ferrying Ledger** —— 单文件浏览器游戏。

漏洞请报至 **`nightglean@foxmail.com`**。不要开公开 issue。

---

## 支持范围

这是一个单人作品集项目，不是一个持续维护的库。只有以下范围会得到修复：

| 版本 | 是否支持 |
|---|---|
| `main`（最新提交） | 是 |
| 任何 tag 版本 | 仅当它是最新的那个 tag |
| 更早的版本 | 否——请拉最新代码重测 |

没有 LTS 分支。这里只有一个文件和一个作者。

---

## 怎么报

发邮件到 **`nightglean@foxmail.com`**，主题加前缀 `[SECURITY]`。

**请包含：**

- 一段话说明问题是什么
- 复现步骤，或最小可复现示例
- 受影响的浏览器与版本、操作系统
- 攻击者具体能拿到什么——代码执行、跳转、数据外泄、拒绝服务
- 你是否打算公开，以及时间线

**请不要：**

- 开公开 issue
- 在联系我之前发到社交平台
- 对你并不拥有所有权的设施发送武器化 payload

欢迎加密邮件，但不强制。需要公钥的话先说，会生成一个。

---

## 响应预期

先说清楚你在和什么打交道：

| 阶段 | 现实时间 |
|---|---|
| 确认收到 | 约 14 天内 |
| 评估 | 约 30 天内 |
| 修复 | 完全取决于严重程度和作者有多少时间 |

这是无偿单人项目。**没有赏金，没有 SLA，不保证修复。** 如果报告有效但修复代价很高，诚实的结果可能是"记录为已知限制"而不是打补丁。会明确告诉你属于哪一种。

除你要求匿名，会在发版说明里署名致谢。

---

## 属于范围内的

- 通过任何输入路径注入脚本（目前不存在输入路径，但未来加功能可能引入）
- CDN 加载的 Three.js 包被供应链投毒
- 恶意 PR —— 混淆代码、隐藏的网络请求、藏在"修复"里的外泄
- 正常游玩即可让标签页崩溃或设备卡死的拒绝服务
- 托管在 GitHub Pages 或 itch.io 上产生的跨站问题
- 通过公开产物泄露剧透（见末节——在这个项目里按真实严重度处理）

## 不属于范围内的

以下都是设计决策，不是缺陷。相关报告会直接关闭。

- **源码可见。** 每个浏览器都会下载 JavaScript。这就是 Web 的工作方式，`README.md` 里写得很直白。
- **素材可从运行中的页面提取。** 程序化生成贴图、合成音效，部分目的就是让可提取的东西尽量少。
- **低端设备上的移动端性能。** 能跑，有时慢。那是兼容性问题，不是安全漏洞。
- **作弊或改存档。** 没有存档，也没有分数。
- **这个游戏吓人。** 它是恐怖游戏。

---

## 已知缺陷，如实列出

当前版本有两处真实弱点，没有藏着。

### 1. Three.js 从 CDN 加载，没有 SRI

`index.html` 加载的是：

```
https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js
```

如果该 CDN 或该路径被攻破，任意代码会在玩家的浏览器里执行。修法是加一个 Subresource Integrity 哈希，两行改动：

```bash
curl -sL https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js \
  | openssl dgst -sha384 -binary \
  | openssl base64 -A
```

```html
<script src="https://cdn.jsdelivr.net/npm/three@0.149.0/build/three.min.js"
        integrity="sha384-<计算出的值>"
        crossorigin="anonymous"></script>
```

**注意：** SRI 把文件锁死到精确的字节序列。CDN 侧任何一次压缩实现变化都会让页面打不开。上线前务必实测。

### 2. 内联脚本削弱了 CSP

因为整个游戏内联在一个文件里，任何 CSP 都必须允许内联执行。成本最低、功能上零损失的一条缓解措施：

```html
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none';
               script-src 'unsafe-inline' https://cdn.jsdelivr.net;
               style-src 'unsafe-inline';
               img-src 'self' data: blob:;
               media-src 'self' blob:;
               connect-src 'self';
               base-uri 'none';
               form-action 'none';
               object-src 'none'">
```

这条仍然能挡住 `object`/`embed`、表单提交、base 标签劫持——一个静态游戏可能被滥用的方式，大部分在这些里。

基于哈希的 CSP（`script-src 'sha256-…'`）更强，但每次改动内联块都要重算。对一个单人发单文件的项目，这个成本目前不值得付。**这是权衡，不是疏忽。**

---

## 如果你 fork 或重新部署

上面那些弱点会跟着代码一起走。你托管一份，就由你承担。最低限度的加固：

1. 给 CDN script 标签加上 SRI 哈希。
2. 加上 CSP meta 标签。
3. 只走 HTTPS。
4. Three.js 版本钉死，不要改成 `@latest`。
5. 加任何依赖之前先审——最好是别加。

---

## 仿冒与盗版

这个项目很容易被克隆。如果你发现有人在卖它、拿它设付费墙、打包发行，或者把它当成自己的作品：

- 先确认那是不是授权分发渠道（`github.com/nightglean/duyinbu`）。许可允许 fork；**不允许商用再分发**——见 `LICENSE-SCOPE.md` 与 CC BY-NC-SA 4.0。
- 把网址发到 `nightglean@foxmail.com`。
- 不要直接和对方交涉。

---

## 剧透泄露

技术上不算漏洞，但这个项目能受的最重的伤就是这个。本系列建立在若干固定的揭示之上，而揭示一旦出去，收不回来。

以下情形请当作可报告项：

- 公开页面、wiki、评测或视频里说出了结局，或点出了子时那一格是哪一姓
- 误提交的 `docs/spoiler/` 文件或大纲片段
- 把叙事内容带出公开边界的 PR

**用邮件报，不要开 issue**——描述泄露的 issue 本身就是在复现泄露。附上网址，加一句话说泄露了什么，**不要引用内容本身**。

---

*最后更新：2026-11-21*
*（内容由AI生成，仅供参考）*
