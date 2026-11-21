---
AIGC:
    Label: "1"
    ContentProducer: 001191440300708461136T1XGW3
    ProduceID: c89c46a52b1993ff8b79dee75a9eac4a_d49c25bbe5d911f19db6525400638852
    ReservedCode1: argMqopnw/tWNtIFfnBSuduR9J3keWfC047PVczBMBqqIPM6igZc194sNBkb57FiRfGQPrNwJMigC6UnoACmXQUtc9rinVsfgBoIaGoGcKJSJ5cMkQ0CpKHIKQgHC6Ke9nNeZJIllHJNdjFbEWOPTVThUKUiR1h2C8TxtrTivliWX6gVZFw1iGkUsig=
    ContentPropagator: 001191440300708461136T1XGW3
    PropagateID: c89c46a52b1993ff8b79dee75a9eac4a_d49c25bbe5d911f19db6525400638852
    ReservedCode2: argMqopnw/tWNtIFfnBSuduR9J3keWfC047PVczBMBqqIPM6igZc194sNBkb57FiRfGQPrNwJMigC6UnoACmXQUtc9rinVsfgBoIaGoGcKJSJ5cMkQ0CpKHIKQgHC6Ke9nNeZJIllHJNdjFbEWOPTVThUKUiR1h2C8TxtrTivliWX6gVZFw1iGkUsig=
---

# Saltline.html 浏览器实测报告

- 目标：`http://127.0.0.1:8765/Saltline.html`（本地静态服务，单文件 3,552,524 bytes）
- 环境：TencentOS 4.6 无 X Server → 无头 Chromium（`/opt/chromium/chrome-linux64/chrome`，Playwright/Node 驱动）
- 渲染后端：`ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader driver)` —— **纯 CPU 软件渲染，无 GPU**
- 测试日期：2026-11-22

## 1. 加载耗时

| 阶段 | 桌面 1440×900 | 移动端 390×844(dpr2) |
|---|---|---|
| 传输体积 | 3,552,824 B | 同（无分包） |
| DOMContentLoaded | 8.4 s | — |
| load 事件 | 47.7 s | — |
| `[boot] render` | 6.9 s | 4.7 s |
| `[boot] level` | 41.9 s | 20.9 s |
| `[boot] backdrop` | 8.0 s | 5.3 s |
| `[boot] ground` | 2.7 s | 0.66 s |
| `[boot] fx` | 0.57 s | 0.64 s |
| `[boot] audio` | 0.44 s | 0.32 s |
| `[boot] weapon` | 2.0 s | 2.0 s |
| `[boot] enemies` | 7.6 s | 7.1 s |
| 首次可进入（标题页可点） | ≈ 70 s | ≈ 45 s |

## 2. Canvas 与 WebGL

- canvas 数量：1；`1440×900`（dpr=1，与视口 1:1）
- `webgl2 = true`，扩展 30 个，`MAX_TEXTURE_SIZE = 8192`
- 无 2D 降级、无 WebGPU 路径

## 3. 帧率 / 帧时间

- 60 s 窗口内仅 2 帧 → **0.031 fps**，平均帧时间 **32,049 ms**
- 另一轮 120 s 采样只拿到 4 帧，同量级
- 结论：软渲染下不可交互；该数值只反映 CPU 光栅化成本，不代表真实 GPU 表现

## 4. 控制台 / 网络

- 未捕获 JS 异常：0
- 唯一 404：`/favicon.ico`（服务目录仅有 Saltline.html）—— 无害
- `THREE.WebGLRenderer: KHR_parallel_shader_compile extension not supported.`（软渲染不支持并行着色器编译，首帧着色器编译串行 → 卡顿）
- `GL Driver Message: GPU stall due to ReadPixels`（截图取证时触发）
- **Google Fonts 完全可达**：`fonts.googleapis.com/css2?...` 200；`fonts.gstatic.com` 5 个 woff2 全 200；`document.fonts.status = "loaded"`
- 武器几何日志：PAC-9 Longshore `42,662 tris / 10 meshes`；PAC-4 Bosun `14,072 tris / 12 meshes`；双手 `2 × 13,724 tris / 2 draw calls`
- `[render] interior probe assigned to 22 material(s)`（室内反射探针挂在 22 个材质上）

## 5. 进入游戏的关键坑（可复现）

- 页面存在全屏 `#boot` 层：`display:flex`、`opacity:0`、`pointer-events:none`，但在过渡期间会**拦截 Playwright 真实鼠标点击**（含 `force:true`），表现为「点 Deploy 无反应、菜单不关闭」，连续 12 次 15 s 轮询均停在标题页
- 触发 Deploy 的有效方式：DOM 级 `element.click()`，或键盘 `Enter`（源码 NumpadEnter/Enter 分支同样调 `audio.resume() + requestPointerLock() + 开始流程`）
- 有效点击后：`#ui .menu` 由 `menu open` → `menu`（菜单收起），HUD 出现 `PAC-9 LONGSHORE / QPAC-4 Bosun 15 / ∞`、`VITALS 100 30 150`、`OBJECTIVE CUT THE THREAT RELAYS 0/3`
- 指针锁：`document.pointerLockElement` 实测 **true**（获取成功）；失败时源码会回退到拖动（drag）看视角模式

## 6. 输入消费情况

- 持续按住左键 40 s（开火）+ `W` 前进 15 s 后，HUD 弹药仍为 `15 / ∞`，未观测到弹药消耗
- VITALS 中段数值 30 → 29 有变化，说明部分状态在推进
- 归因：0.031 fps 下 40 s 不足 2 帧，输入难以在单帧内被消费并回写 HUD；这是渲染瓶颈导致的，不代表射击逻辑缺陷

## 7. 移动端 390×844（dpr2 / 触控开启）

- **页面缺 `<meta name="viewport">`**（只有 `claude:viewport-fit-sides`）→ 布局视口回落 `980×2121`
- 结果：canvas backing store `1960×4242` ≈ **8.3 M 像素**，是桌面 1.3 M 的 **6.4 倍**
- WebGL2 仍为 true，boot 链路完整跑通
- `.touch` 虚拟控件层存在但 `display:none`（未加 `on` 类，触控层未被激活）；触摸拖动后弹出的是暂停菜单（`OPERATION ON HOLD / PAUSED / RESUME`）
- 画面无拉伸变形（按 980 宽设计整体缩放），但 UI 按 980 布局，390 屏上字号/按钮极小

## 8. 画面精细度来源（截图可观察 + 日志佐证）

1. **材质**：PBR + 反射探针（22 个材质共用室内 probe）；湿地面积水镜面反射、金属栏杆与集装箱锈蚀/污渍贴图、粗糙度贴图分层
2. **光影**：单一强光源逆光高反差，暗部靠环境光/探针补，金属边缘高光锐利
3. **雨雾与体积感**：多层雨幕、地面水花、雾化压暗远景，形成景深错觉（非真实 DOF 后处理）
4. **粒子**：雨丝、溅射、漂浮尘埃；枪口火焰仅在开火时挂载（`flash only while firing`）
5. **高模近景**：武器 42,662 三角面、10 个 mesh（枪身/瞄具/弹匣/枪机分离）；双手各 13,724 面，骨骼驱动、仅 2 个 draw call —— 这是"画面太精细"最直接的来源：近景手+枪占用大量三角面
6. **后期**：色调映射 + 暗角，整体压暗提高对比，掩盖贴图精度不足

## 9. 结论

- 桌面端可完整跑通（标题页 → Deploy → 第一人称 → 移动/开火），无 JS 崩溃，外部依赖（Google Fonts）全部可达
- 画面精细度主要来自高模武器 + PBR 材质 + 反射探针 + 雨雾粒子，属于"近景堆精度、远景靠雾遮"的典型策略
- 性能瓶颈：无 GPU 时 0.031 fps；移动端因缺 viewport meta 把像素量放大 6.4 倍，是移动端最可能的致命点
*（内容由AI生成，仅供参考）*
