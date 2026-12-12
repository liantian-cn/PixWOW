# PixRetribution 像素布局

Lua 的 `cells/NNN_name.lua`、本表与 `Context` 属性必须同时更新。此版本与 PixBlood 的职业字段不兼容，插件和 Python 必须配套使用。

## 编码约定

- 正式模式 Cell 为 4×4 物理像素，基板高 12 px；位置由现有 Cell、ValueBar、IconTile 实现计算。截图和 Matrix 保持原协议。
- 布尔通常白=真、黑=假；圣能直接使用灰度字节值。百分比为灰度 / 255 × 100。
- 配置阈值069、071–075使用灰度字节直接表示整数百分数（RGB=阈值/255），不同于生命与施法进度的百分比编码。Python四舍五入读取；069越界回退30，071–075超出0–100分别回退20、15、60、30、30，合法0保留为关闭。
- 技能冷却沿用亮度 `0/25/115/155/255` 对应剩余秒数 `245/120/30/10/0` 的分段曲线；白=就绪，黑也可能表示技能未知或不可用，不能当成就绪。
- 审判充能使用单个 CellBackplate 承载实心字符，RGB 灰度字节直接表示 0–2 充能，Python 四舍五入返回整数；零充能或缺失数据均为黑色。光环只读取存在性，由 AuraContainer 原生筛选和显隐。
- 射程布尔代表指定技能射程，不代表精确码数。敌人数只包含射程可观察的姓名板，不能解释为完整的周围敌人数；自动模式计数为 0 或 1 时走单体，至少 2 时走 AOE；仅单体和仅AOE覆盖人数判断，均保留四件套特殊规则。

## 普通格

| 位置 | 字段／文件名后缀 | 类型 | 参数与含义 |
| --- | --- | --- | --- |
| 001 | `enable` | Cell / 布尔 | 反应addonTable.ENABLE的状态 |
| 002 | `in_burst` | Cell / 布尔 | 反应addonTable.InBurst()的状态 |
| 003 | `delaying` | Cell / 布尔 | 白=延迟中；Python 暂停全部自动动作，包括打断、自保和物品。 |
| 004 | `player_is_alive` | Cell / 布尔 | 玩家存活 |
| 005 | `player_health_pct` | Cell / 百分比 | 玩家预测生命百分比；UnitHealthPercent(unit, true, curve)，usePredicted=true |
| 006 | `power_holy_power` | Cell / 整数 | 圣能；普通整数直接编码为灰度字节，Python 四舍五入读取；秘密值或非法整数明确报错。 |
| 007 | `attack_mode` | Cell / 整数 | 灰度字节0=自动、10=仅单体、20=仅AOE；非法模式回退自动。加载和脱战恢复自动，按钮位置单独保存；两种强制模式仍保留四件套反向消耗。 |
| 008 | `player_in_combat` | Cell / 布尔 | 玩家是否处于战斗。 |
| 009 | `player_is_player_target` | Cell / 布尔 | 玩家的目标是自己 |
| 010 | `player_is_moving` | Cell / 布尔 | 玩家正在移动 |
| 011 | `player_in_vehicle` | Cell / 布尔 | 玩家在坐骑/载具上 |
| 012 | `player_is_targeting_spell` | Cell / 布尔 | 玩家在选取施法目标的状态 |
| 013 | `player_is_chatting` | Cell / 布尔 | 玩家在聊天 |
| 014 | `ticket_13_ready` | Cell / 布尔 | 一号饰品可用（SLOT 13）；自动饰品开启、爆发窗口内、有复仇之怒增益且目标在 853 射程内时优先使用。 |
| 015 | `ticket_14_ready` | Cell / 布尔 | 二号饰品可用（SLOT 14）；同上，优先级低于一号饰品，每轮重新读取可用状态。 |
| 016 | `healthstone_ready` | Cell / 布尔 | 治疗石 item:5512；冷却启用且物品可使用时为白色。 |
| 017 | `heal_potion_ready` | Cell / 布尔 | 银月城生命药水 item:241304；冷却启用且物品可使用时为白色。 |
| 018 | `player_has_heal_absorb` | StatusBar / 阈值布尔 | 玩家治疗吸收量严格大于 250000（>250000） |
| 019 | `player_has_damage_absorb` | StatusBar / 阈值布尔 | 玩家伤害吸收量严格大于 500000（>500000） |
| 020 | `player_cast_progress` | Cell / 百分比 | 玩家的cast/channel进度 |
| 021 | `player_is_empowering` | Cell / 布尔 | 玩家是否在蓄力 |
| 022 | `target_is_exists` | Cell / 布尔 | 目标存在 |
| 023 | `target_is_alive` | Cell / 布尔 | 目标存活 |
| 024 | `target_can_attack` | Cell / 布尔 | 目标可攻击 |
| 025 | `target_can_assist` | Cell / 布尔 | 目标可协助 |
| 026 | `target_health_pct` | Cell / 百分比 | 目标预测生命百分比；UnitHealthPercent(unit, true, curve)，usePredicted=true |
| 027 | `target_cast_interruptible` | Cell / 布尔 | 目标可打断 |
| 028 | `target_cast_progress` | Cell / 百分比 | 目标的cast/channel进度 |
| 029 | `target_in_melee_range` | Cell / 布尔 | target 在责难 96231 技能射程内；nil 或无单位显示黑色。 |
| 030 | `target_in_ranged_range` | Cell / 布尔 | target 在最终审判 383328 技能射程内；不是精确 20 码测距。 |
| 031 | `target_in_interrupt_range` | Cell / 布尔 | target 在责难 96231 技能射程内；nil 或无单位显示黑色。 |
| 032 | `focus_is_exists` | Cell / 布尔 | 焦点存在 |
| 033 | `focus_is_alive` | Cell / 布尔 | 焦点存活 |
| 034 | `focus_can_attack` | Cell / 布尔 | 焦点可攻击 |
| 035 | `focus_can_assist` | Cell / 布尔 | 焦点可协助 |
| 036 | `focus_health_pct` | Cell / 百分比 | 焦点预测生命百分比；UnitHealthPercent(unit, true, curve)，usePredicted=true |
| 037 | `focus_cast_interruptible` | Cell / 布尔 | 焦点可打断 |
| 038 | `focus_cast_progress` | Cell / 百分比 | 焦点的cast/channel进度 |
| 039 | `focus_in_melee_range` | Cell / 布尔 | focus 在责难 96231 技能射程内；nil 或无单位显示黑色。 |
| 040 | `focus_in_ranged_range` | Cell / 布尔 | focus 在最终审判 383328 技能射程内；不是精确 20 码测距。 |
| 041 | `focus_in_interrupt_range` | Cell / 布尔 | focus 在责难 96231 技能射程内；nil 或无单位显示黑色。 |
| 042 | `spell_cd_global_cooldown` | Cell / 冷却曲线 | [Global Cooldown]。SPELLID:61304 的冷却时间,ignore_gcd = false |
| 043 | `spell_cd_rebuke` | Cell / 冷却曲线 | 责难 96231 冷却。 |
| 044 | `spell_cd_avenging_wrath` | Cell / 冷却曲线 | 复仇之怒 31884 冷却。 |
| 045 | `spell_cd_execution_sentence` | Cell / 冷却曲线 | 处决宣判 343527 冷却。 |
| 046 | `spell_cd_wake_of_ashes` | Cell / 冷却曲线 | 灰烬觉醒 255937 冷却。 |
| 047 | `spell_cd_blade_of_justice` | Cell / 冷却曲线 | 公正之剑 184575 冷却。 |
| 048 | `spell_charges_judgment` | Cell / 0–2 | 审判 20271；RGB 灰度字节直接表示充能数，Python 四舍五入返回整数；零充能或缺失数据均为黑色。 |
| 049 | `mouseover_in_melee_range` | Cell / 布尔 | 鼠标指向在责难 96231 技能射程内；保留监控，不用于手动插入。 |
| 050 | `burst_potion_enabled` | Cell / 布尔 | 独立爆发药水开关；默认关闭，配置持久化，不随爆发窗口联动。 |
| 051 | `spell_cd_divine_toll` | Cell / 冷却曲线 | 圣洁鸣钟 375576 冷却。 |
| 052 | `spell_cd_lay_on_hands` | Cell / 冷却曲线 | 圣疗术 633 冷却。 |
| 053 | `spell_cd_divine_shield` | Cell / 冷却曲线 | 圣盾术 642 冷却。 |
| 054 | `item_cd_lights_potential` | Cell / 布尔 | 共用爆发药水 271886、271887、241308、241309 分别查询非银行库存和冷却；任一有库存、冷却启用且结束即为真；不检查额外可用性，保留原字段名；宏按此顺序尝试 |
| 055 | `player_has_buff_avenging_wrath` | Cell / 布尔 | 玩家复仇之怒 31884 是否存在。 |
| 056 | `player_has_buff_divine_purpose` | Cell / 布尔 | 玩家神圣意志 408458 是否存在；按源 JSON 的 ID，不替换成 223819。 |
| 057 | `player_has_buff_dawnlight` | Cell / 布尔 | 玩家晨光 431522 是否存在；无需层数或剩余时间。 |
| 058 | `player_has_buff_art_of_war` | Cell / 布尔 | 玩家战争艺术 406086 是否存在。 |
| 059 | `player_has_buff_divine_arbiter_storm` | Cell / 布尔 | 玩家神圣仲裁光环组1306161、1306162任一是否存在；保留历史字段名。 |
| 060 | `four_piece_enabled` | Cell / 布尔 | 白=启用四件套规则，黑=关闭；默认开启，配置持久化。 |
| 061 | `target_in_blade_of_justice_range` | Cell / 布尔 | 目标在公正之剑 184575 技能射程内；不是精确 12 码测距。 |
| 062 | `target_in_judgment_range` | Cell / 布尔 | 目标在审判 20271 技能射程内。 |
| 063 | `target_in_hammer_of_justice_range` | Cell / 布尔 | 目标在制裁之锤 853 技能射程内；七个输出技能及自动饰品统一使用，nil 或无目标为黑色。 |
| 064 | `player_has_dispellable_poison_or_disease` | Cell / 布尔 | 玩家自身存在可驱散的中毒或疾病；AuraContainer 使用 HARMFUL\|RAID_PLAYER_DISPELLABLE 及 Poison、Disease 类型筛选，不检查其他单位。 |
| 065 | `spell_cd_cleanse_toxins` | Cell / 冷却曲线 | 清毒术 213644 冷却，忽略 GCD；技能未知或不可用为黑色，不视为就绪。 |
| 066 | `auto_cleanse_enabled` | Cell / 布尔 | 自动清毒开关，默认开启，游戏内配置持久化。 |
| 067 | `auto_trinket_enabled` | Cell / 布尔 | 自动饰品开关，默认开启，游戏内配置持久化。 |
| 068 | `player_melee_enemies_count` | Cell / 0–40 | 制裁之锤 853 范围内可观察、存活、可攻击的姓名板敌人数；保留历史字段名，要求入战；上限 40，灰度=count/40，每 0.2 秒刷新。秘密或 nil 射程不计入。 |
| 069 | `interrupt_progress_threshold` | Cell / 整数 | 打断已经过进度阈值，默认30%，范围10–90%、步长1%；焦点与目标共用，严格超过才允许打断。 |
| 070 | `target_interrupt_enabled` | Cell / 布尔 | 目标打断开关，默认关闭；仅配置值为true时白色，不影响焦点打断。 |
| 071 | `lay_on_hands_health_threshold` | Cell / 整数 | 圣疗术预测生命百分比阈值，默认20%；0–100%、步长1%，0关闭自动使用。 |
| 072 | `divine_shield_health_threshold` | Cell / 整数 | 圣盾术预测生命百分比阈值，默认15%；范围与关闭语义同上。 |
| 073 | `word_of_glory_health_threshold` | Cell / 整数 | 荣耀圣令预测生命百分比阈值，默认60%；范围与关闭语义同上，仍要求圣能≥3。 |
| 074 | `healthstone_health_threshold` | Cell / 整数 | 治疗石预测生命百分比阈值，默认30%；范围与关闭语义同上。 |
| 075 | `heal_potion_health_threshold` | Cell / 整数 | 生命药水预测生命百分比阈值，默认30%；范围与关闭语义同上，与治疗石独立配置。 |

普通区连续占用 1–75 格；审判充能仅占第 48 格。其余旧 DK 专属字段、光环层数条和沸点计时已移除。输出模式加载和脱战重置，按钮位置及其余配置持久化；基板随Cell最大编号自动扩宽，截图与Matrix无需改变。

第 29、30、39、40、49、61、62 格保留原射程监控，不用于输出循环的距离判断。责难仍使用第 31、41 格自身射程。审判、公正之剑、灰烬觉醒、最终审判、神圣风暴、圣洁鸣钟、处决宣判均使用第 63 格；AOE 使用第 68 格，自动模式至少 2 个进入多目标；仅单体和仅AOE直接选择对应循环。

自动动作沿用现有入口限制：插件启用、玩家存活且在战斗、有可攻击目标，并且不处于手动延迟、载具、聊天、地面选点或施法状态。优先级为原打断与自保、治疗石、治疗药水、清毒、原爆发药水、上饰品、下饰品、爆发灰烬觉醒、复仇之怒、其余输出。爆发灰烬觉醒要求 `in_burst`、自身冷却就绪及第 63 格为真，不限制圣能或复仇之怒冷却。清毒同时要求第 64 格为真和清毒冷却就绪；饰品要求 `in_burst`、复仇之怒增益、第 63 格及对应槽位可用，每轮最多使用一个。

新增宏与 Python 键位对应：`RSHIFT-NUMPAD7` → `/cast [@player]清毒术`；`RSHIFT-NUMPAD8` → `/use 13`；`RSHIFT-NUMPAD9` → `/use 14`。

## IconTile

| 位置 | 内容 | 参数 |
| --- | --- | --- |
| I01 | `player_cast_icon` | 玩家施法／引导图标。 |
| I02 | `assisted_combat_icon` | 游戏辅助战斗推荐图标；不替代本项目手写循环。 |
| I03 | `target_cast_icon` | 目标施法／引导图标。 |
| I04 | `focus_cast_icon` | 焦点施法／引导图标。 |
| I05–I19 | `interrupt_blacklist` | 按法术 ID 升序取前 15 个黑名单图标；加载失败的槽位留空。 |

`Context.target_cast_interruptible` 和 `focus_cast_interruptible` 同时要求可打断 cell 为真、施法图标非空、图标不在黑名单。Rotation 再检查对应单位有效性、责难冷却、责难射程及已经过进度严格大于第069格阈值；目标另要求第070格为真。两个单位均满足时优先焦点。焦点没有开关，仍要求有效当前目标及原有全局门控。

## 游戏内验收

本表描述编码约定，不表示已通过游戏实测。安装配套插件后核对：圣能 0–5、审判 0/1/2 充能、五个 buff 的出现与消失、四件套与输出模式开关、目标／焦点责难射程、853 射程及范围敌人数、爆发和延迟状态，以及图标黑名单。保持 `debug = false`，先用 `C:\python\python.exe -m pix.test_captura` 检查定位。

新增行为验收：验证七个输出技能超出 853 射程时不触发；AOE入战计数0/1/2、未入战敌人排除及三态切换；自身中毒、疾病、不可驱散减益、仅队友中毒、清毒冷却和开关关闭；爆发窗口与翅膀增益的组合、目标超距、单个或两个饰品就绪、共用冷却和开关关闭。确认两个开关重新加载后保持设置，以及清毒、饰品遵守上述优先级。

配置行为实机核对：打断进度阈值前后、目标打断开关切换、焦点优先且不受目标开关影响、无有效当前目标仍暂停；五项保命血量各自设置0／默认值／100，检查原有优先级、冷却及圣能条件，并确认重载后保留设置。配套更新插件和Python，检查扩宽后的定位与069–075灰度读取；静态检查不代表这些状态已实测。

## 刷新与解析约定

005、006、018、019、026、036 保留事件更新并每秒兜底；007、050、060、066、067 保留配置回调并每秒刷新输出。I05–I19 每秒只重绘已选图标，不重复请求法术数据；其他已有快速轮询及原生光环绑定保持不变。

069–075在初始化时输出，保留配置回调即时刷新及每秒刷新兜底，随机错开初始刷新相位；五项保命配置值为普通用户设置，不读取或运算秘密生命值，业务比较在Python执行。

输出模式提示中的范围统一指制裁之锤 853 范围内可观察、已入战敌人数。布尔异常、计数显示与图标比较采用[共用 API 与解析约定](../../.context/wow-api-notes.md)。

第007格改为三态数值，Lua插件和Python必须配套更新。按钮左击按自动→仅单体→仅AOE循环，Shift+左键拖动并保存位置，状态变化在聊天框提示；配置面板和 `/pix auto|single|aoe` 共用同一状态。加载和脱战恢复自动，不迁移旧强制单体值。核对66×66按钮及三种图标、位置保存、配置同步和每秒刷新。
