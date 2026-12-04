# WoW 12.2.0 PTR（71269）变更快照：Secret 值与 UI 显示

> 本文只记录 **12.2.0.71269**（2026-12-03）的源码快照，不代表后续 PTR 或正式服。后续构建请按构建号另记差异，不把新结论回填成 71269 的行为。

## 对照基线

- **PTR：** `ptr2`，12.2.0.71269，[提交 `74ed16a85`](https://github.com/Gethe/wow-ui-source/commit/74ed16a8532cde358ea16129af4d0af5678182a6)。
- **正式服对照：** 本地 `origin/live`，12.1.7.71263，[提交 `7e9910727`](https://github.com/Gethe/wow-ui-source/commit/7e9910727)。
- **比较口径：** 比较上述两个文件树，而非 PTR 的直接父提交；其父提交是 12.1.5.70340。证据来自导出的 UI 源码、XML 模板和生成的 API 声明，未在 PTR 客户端运行验证，也未审计 PixWOW 各应用的具体调用。

## 71269 确认改了什么

### 1. 部分显示方法只接受带 `Quantity` 标签的 secret 入参

`Enum.SecretTag` 在本构建中只声明了 `Quantity = 0`。标签附在 **secret 值本身**，不是 Frame 上的标签，也不是给 setter 多传一个参数。普通数值不受这条 secret 入参限制；带标签的 secret 也不会因此变成插件可自由读取的普通数值。

| 接口 | 71269 的声明 |
| --- | --- |
| `StatusBar:SetValue`、`SetMinMaxValues`、`SetStatusBarDesaturation` | 受污染执行路径传入 secret 时，要求该值带 `Quantity`。 |
| `Texture:SetDesaturation`、`SetRadialProgressBarPercent`、`SetRotation`、`SetSpriteSheetCell`、`SetTexCoord` | 同样声明 `Quantity` 条件；不是说各方法的所有参数都允许传 secret。 |
| `StatusBar:SetStatusBarDesaturated` | 和 `SetStatusBarDesaturation` 是不同方法。其 secret 入参只允许未受污染的执行路径。 |
| `Frame:SetAlpha`、`SetAlphaFromBoolean` | 对照例：仍声明受污染执行可以传 secret，未声明 `Quantity` 条件。并非所有 Frame 接口统一加标签门槛。 |

`UnitHealth`、`UnitHealthMax`、`UnitPower`、`UnitPowerMax` 声明了 `Quantity` 返回标签。暴雪团队框架直接把这些 API 的结果传给状态条，并不另外传标签。`GetValue`、`GetMinMaxValues` 的 secret 返回声明则取决于状态条的 `BarValue` aspect，不能据此断言 getter 会返回带 `Quantity` 的值。

证据：[标签定义](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecretTagConstantsDocumentation.lua#L6-L23) · [状态条 setter](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleStatusBarAPIDocumentation.lua#L230-L369) · [贴图 setter](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleTextureBaseAPIDocumentation.lua#L442-L610) · [Frame 透明度](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFrameAPIDocumentation.lua#L1134-L1155) · [暴雪团队框架调用](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_UnitFrame/Shared/CompactUnitFrame.lua#L713-L758)

### 2. 部分 Frame 可按条件拒绝受污染访问

`ScriptObjectAccessRestriction` 新增两种条件：**冷却信息为 secret 时**，或**战斗锁定期间**，拒绝受污染的执行路径访问受相应规则约束的对象。暴雪冷却管理器的 **Essential / Utility** 项绑定的是前一种；**Buff Icon / Buff Bar** 仍绑定原有 aura 限制。不能外推为所有 Frame 在战斗中都不可访问。

对象访问和入参标签是两道独立检查：能访问对象，不代表对应方法接受手上的 secret；值有 `Quantity`，也不代表可以访问任意对象。

证据：[限制枚举](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/SimpleFrameScriptObjectConstantsDocumentation.lua#L34-L44) · [Cooldown Viewer 模板（第 26、99、172、226 行）](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_CooldownViewer/CooldownViewer.xml)

### 3. 其他相关差异

- `UnitPredictedPowerCost`、`UnitPowerAfterPredictedCost` 使用新的预测资源消耗谓词：资源类型或当前施法任一为 secret，结果即为 secret；文档声明 `player`、`pet`、`vehicle` 以外的 unit token 始终产生 secret。[谓词原文](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/SecretPredicatesDocumentation.lua#L151-L159)
- `Blizzard_RestrictedAddOnEnvironment` 下的 `SecureAuraHeader.lua` 和 `.xml` 相对 71263 均被移除。这只能证明两份文件不在 71269 的源码快照里，不足以断言客户端已无等效功能。
- `GetFrameStrata` / `SetFrameStrata` 的 secret aspect 声明，以及 `SecretWhenLossOfControlRestricted`，在 71263 已存在，不计为 71269 新增。

## “没标签就直接空”能确认吗？

**不能。** 生成文档只确认部分 setter 不允许受污染路径传入缺少指定标签的 secret。这些 setter 本身没有文档化返回值，不能把它当成“缺标签就返回 `nil`”。真正明确会把 secret 过滤成 `nil` 的是 `scrub` / `scrubsecretvalues`；部分受限 Frame getter 调用了 `scrub`，它并不按 `Quantity` 筛选。另有 `GetRect()` 在锚定受限时直接返回 `nil`，也是独立的限制。

如果看到像素或控件变空，仅凭本快照不能区分是上游没有值、getter 过滤了值、对象访问受限，还是下游 setter 未更新显示。原生校验的错误文本和实际处理方式尚未验证。

证据：[过滤函数](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_APIDocumentationGenerated/FrameScriptDocumentation.lua#L392-L423) · [受限 Frame 的 getter](https://github.com/Gethe/wow-ui-source/blob/74ed16a85/Interface/AddOns/Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua#L104-L142)

## 对 PixWOW 的判断

**“插件不能读取 secret，但无条件原样交给条或贴图绘制”的做法不再能依赖。** 可能受影响的是接入了上述接口、且会收到不带 `Quantity` 的 secret 值的显示路径，以及依赖访问相应受限暴雪控件的路径。不能仅凭这些声明判定某个 PixWOW 像素位已经失效，也不能把本结论泛化为“所有像素显示都失效”。

后续核对请记录：**客户端构建号、数据来源 API、控件方法、是否处于战斗锁定、Lua 错误和实际显示结果**。把客户端实测与源码推断分开；若后续 PTR 的声明改变，优先与本文固定的 71269 提交做差异比较。
