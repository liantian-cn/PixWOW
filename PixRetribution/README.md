<p align="center">
  <img src="banner.png" alt="PixRetribution：金白圣光与烈日惩戒骑" width="100%">
</p>

<h1 align="center">PixRetribution</h1>

<p align="center"><strong>烈日惩戒骑 · 像素读取 · 自动循环</strong></p>
<p align="center">Lua 显示战斗状态，Python 读取像素，按优先级执行技能。</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Windows-555555?style=flat-square" alt="Windows">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square" alt="Python 3.13">
  <img src="https://img.shields.io/badge/UI-PySide6-41CD52?style=flat-square" alt="PySide6">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPLv3-B32636?style=flat-square" alt="GPLv3"></a>
</p>

## 项目简介

PixRetribution 是运行在 Windows 上的《魔兽世界》烈日惩戒骑像素循环工具，由游戏内 Lua 插件和 Python 桌面程序组成。插件将圣能、技能冷却、审判充能、增益和单位状态等信息显示为色块、进度条与图标；桌面程序截图解码后，执行手写循环并向游戏窗口发送按键。

- **专注烈日惩戒骑**：围绕烈日先驱惩戒圣骑士编写一套优先级循环，包含自保、打断和输出技能。
- **目标与焦点协同**：输出技能面向目标；打断支持焦点和目标。
- **按需控制**：游戏内启停、爆发计时、输出模式、四件套与爆发药水开关，以及可编辑的打断黑名单。
- **运行状态可见**：桌面端分别控制截图和循环，显示定位状态、动作与错误日志。
- **便于修改**：像素协议、状态对象、循环决策和按键执行各自独立，规则集中在一个 Python 文件中。

## 快速开始

### 1. 准备环境

| 项目 | 要求 |
| --- | --- |
| 操作系统 | Windows，截图和按键驱动使用 Windows API |
| Python | 3.13，系统级安装到 `C:\python`，依赖由根 `requirements.txt` 提供 |
| 游戏 | 《魔兽世界》正式服，烈日惩戒骑 |
| 客户端语言 | 当前技能宏使用简体中文名称 |
| 插件版本 | 当前 TOC 声明 Interface `120100`、版本 `12.1.0.69933`；这是仓库声明的版本，不代表其他版本已验证 |

先安装 Git 和 Python 3.13（安装到 `C:\python`），然后在 PowerShell 中运行：

```powershell
git clone https://github.com/liantian-cn/PixWOW.git
cd PixWOW
C:\python\python.exe -m pip install -r requirements.txt
cd PixRetribution
```

### 2. 安装游戏插件

启动游戏，再在项目目录中启动桌面程序：

```powershell
C:\python\pythonw.exe -m pix
```

1. 等待桌面程序识别游戏进程并显示游戏目录。
2. 点击 **拷贝插件**，将 `pix/lua/` 下的**每一个文件和子目录**复制到该游戏目录中的 `Interface/AddOns/PixRetribution/`。
3. 看到复制成功提示后，在游戏内执行 `/reload`，确认插件已启用并显示控制面板。

程序会自动创建目录、覆盖同名文件，并保留目标中的额外文件。更新插件时也可以使用此按钮；游戏未运行时按钮不可用。若复制失败，请根据错误提示处理后重试。

<details>
<summary><strong>手动安装（备用方式）</strong></summary>

也可以将仓库中 `pix/lua/` 的**全部内容**复制到游戏目录下，保留所有子目录、字体和图片文件：

```text
World of Warcraft/
└── _retail_/
    └── Interface/
        └── AddOns/
            └── PixRetribution/
                ├── PixRetribution.toc
                ├── macro.lua
                ├── core/
                ├── cells/
                └── ui/
```

确认 `PixRetribution.toc` 直接位于 `AddOns/PixRetribution/` 下，启用插件并在游戏内执行 `/reload`。

</details>

插件加载后在下一帧检查职业与专精，检查前保持关闭；匹配后绑定技能组合键、注册 `/pix` 并启用插件。不匹配时不执行这些激活步骤，仍初始化界面。插件加载时还会调整部分游戏 CVar，包括 UI 缩放、抗锯齿、亮度、对比度和镜头设置。具体设置见 [core/base.lua](pix/lua/core/base.lua)，键位见 [macro.lua](pix/lua/macro.lua)。

### 3. 启动截图与循环

安装完成后，继续使用已打开的桌面程序；如果采用手动安装且尚未启动程序，先运行 `C:\python\pythonw.exe -m pix`。

1. 进入游戏，保持插件像素区域在桌面上可见、不被遮挡。
2. 点击桌面程序的 **启动截图**，查看定位状态。
3. 确认游戏内插件处于 **已启动** 状态，再点击桌面程序的 **启动循环**。
4. 进入战斗并选择可攻击目标，循环按当前状态执行技能。

点击 **停止循环** 可以保留截图观察；点击 **停止截图** 会先停止循环。重新启动截图后，需要手动再次启动循环。

## 配置与控制

### 桌面端

| 设置 | 默认值 | 范围 / 行为 |
| --- | --- | --- |
| 截图 FPS | 25 | 15–35 |
| Action 基础 FPS | 10 | 8–16；普通循环间隔在基础间隔的 ±50% 范围内随机浮动 |
| 游戏进程 | 自动发现 | 选择第一个 `wow.exe`，进程退出后重新查找 |
| 配置保存 | 当前运行期间 | 重启桌面程序后恢复默认值 |

### 游戏内

插件控制面板提供启停按钮和“配置”入口，可调整输出模式、四件套和爆发药水开关。**爆发药水**默认关闭，独立控制爆发药水的使用，按271886→271887→241308→241309尝试，不与爆发计时联动。**打断黑名单**按法术 ID 配置，按 ID 升序取前 15 项参与图标匹配。

打断与保命选项也在游戏内“配置”面板设置，并在重载后保留：

| 设置 | 默认值 | 范围 / 行为 |
| --- | --- | --- |
| 打断进度（%） | 30 | 10–90，步长1；施法／引导已经过进度严格超过阈值才打断，不是毫秒延迟 |
| 目标打断 | 否 | 可开启；焦点不设开关且优先，两者仍要求有效的当前目标 |
| 圣疗术血量（%） | 20 | 0–100，步长1；0关闭此项自动使用 |
| 圣盾术血量（%） | 15 | 同上 |
| 荣耀圣令血量（%） | 60 | 同上，仍要求圣能至少3点 |
| 治疗石血量（%） | 30 | 同上 |
| 生命药水血量（%） | 30 | 同上，与治疗石独立配置 |

保命判断使用自身预测生命百分比，不高于对应非零阈值时触发，并保留技能就绪／物品可用等条件。优先级仍为打断、圣疗术、圣盾术、荣耀圣令、治疗石、生命药水。

这些配置通过 WoW 的 `PixRetributionDB` 保存；输出模式每次加载和脱战恢复自动，按钮位置单独保存。插件启停、爆发与延迟计时属于运行时状态。

输出模式按钮为66×66，左击按自动→仅单体→仅AOE循环，Shift+左键拖动，模式变化在聊天框提示。自动按制裁之锤射程内可观察、已入战敌人数≥2选择AOE，否则单体；强制模式均保留四件套反向消耗。图标与交互沿用兽王，配置面板同步同一状态。

| 命令 | 作用 |
| --- | --- |
| `/pix` | 显示命令帮助 |
| `/pix auto` | 自动选择单体/AOE |
| `/pix single` | 仅单体循环，保留四件套特殊风暴 |
| `/pix aoe` | 仅AOE循环，保留四件套特殊最终审判 |
| `/pix toggle` | 切换插件启停状态 |
| `/pix disable` | 关闭插件，循环返回空闲动作 |
| `/pix burst` | 开启 15 秒爆发窗口 |
| `/pix burst 30` | 设置 30 秒爆发窗口 |
| `/pix burst 0` | 结束爆发窗口 |
| `/pix delay 0.4` | 暂停全部自动动作 0.4 秒；省略秒数也是 0.4 秒 |

职业与专精匹配时，插件加载后默认启用，并初始化 60 秒爆发窗口。复仇之怒受爆发窗口控制；处决宣判和圣洁鸣钟按复仇之怒增益判断，高优先级审判分支也要求复仇之怒增益（审判20271在此期间变为愤怒之锤24275），继续读取原审判充能。自动饰品须同时满足爆发窗口和复仇之怒增益。具体技能是否使用仍取决于循环条件。

## 工作原理

```mermaid
flowchart LR
    A[WoW Lua 插件] -->|色块、进度条、图标| B[GDI 截图与定位]
    B --> C[Matrix 像素解码]
    C --> D[Context 状态对象]
    D --> E[Rotation 优先级决策]
    E --> F[Action 顺序执行]
    F -->|按键消息| G[游戏窗口与技能宏]
    G --> A
```

截图线程发布最新帧，Action 线程顺序完成解码、决策和执行。循环按规则顺序首次命中返回一个动作；没有满足条件的规则时返回 `Idle`。截图失败或帧龄超过 0.5 秒时，不执行该帧对应的按键动作。

当前解码器匹配 Lua 正式模式的 **4 px Cell、12 px 高基板**。像素位置和字段含义见 [.context/layout.md](.context/layout.md)，第007格现为0/10/20三态模式编码，请配套更新插件与 Python，不能混用旧布尔版本。

## 文档导航

| 文档 | 内容 |
| --- | --- |
| [layout.md](.context/layout.md) | 像素布局、字段与编码 |
| [keymap.md](.context/keymap.md) | 完整键位与宏目标 |
| [rotation.md](.context/rotation.md) | 循环优先级、条件与设计约定 |
| [CHANGELOG.md](CHANGELOG.md) | 后续更新记录 |
| [banner.prompt.md](.context/banner.prompt.md) | 横幅提示词与来源说明 |

修改项目时遵循 [根 AGENTS.md](../AGENTS.md)。详细键位和循环规则集中维护在 `.context`。

## 开发与检查

| 模块 | 职责 |
| --- | --- |
| [pix/lua/](pix/lua/) | 游戏内状态显示、控制面板与技能宏 |
| [pix/capture.py](pix/capture.py) | GDI 截图、像素区域定位与截图线程 |
| [pix/matrix.py](pix/matrix.py) | 色块、进度条和图标解码 |
| [pix/context.py](pix/context.py) | 将解码结果转换为循环使用的状态属性 |
| [pix/rotation.py](pix/rotation.py) | 唯一的手写循环与键位映射 |
| [pix/action.py](pix/action.py) | 动作类型与顺序执行线程 |
| [pix/keyboard.py](pix/keyboard.py) | 向指定游戏进程窗口发送按键消息 |
| [pix/ui.py](pix/ui.py) | PySide6 界面、进程发现与线程生命周期 |
| [pix/__main__.py](pix/__main__.py) | 应用入口 |

修改循环时，从 `Rotation.main_rotation(ctx)` 入手。返回值为 `Cast(name, note=None)`、`Use(name, note=None)`、`Idle(reason)` 或 `Sleep(reason, seconds=1)`；`Cast` 和 `Use` 的名称必须存在于 `keymap` 中。需要等待时返回 `Sleep`，实际等待时间限制为 1–15 秒，避免在循环函数中阻塞线程。

每次启动循环都会创建一个 `Rotation` 实例。运行错误或游戏进程重开不会重建该实例；修改代码后请重启桌面程序。修改像素布局时，同步更新 Lua 显示端、Python 解码端和 `.context/layout.md`，并保留 TOC 的加载顺序。

### 本地检查

```powershell
C:\python\python.exe -m pyright pix
C:\python\python.exe -m compileall -q pix
git diff --check
```

仓库目前没有自动化测试框架。Lua 显示、布局和状态切换需要在游戏内 `/reload` 后验证。

## 常见问题

**为什么提示重载，或重载后插件不见了？**

加载后的下一帧检查发现职业或专精不匹配时，插件会禁用自身并提示重载；切换专精时立即检查并提示重载，切换到不匹配的专精时也会禁用自身。每个插件每次界面加载最多提示一次，等待重载期间循环保持关闭。点击“重载界面”完成重载；切回对应专精后，需要在游戏插件列表中手动重新启用对应插件，再执行 `/reload`。插件不会自动启用其他 Pix 插件。

**截图定位失败？**

确认插件已经加载、像素区域完整可见，且 `pix/lua/core/base.lua` 中 `debug = false`。调试模式会放大像素区域，不符合当前解码器的尺寸要求。可以先运行一次只截图、不发送按键的诊断：

```powershell
C:\python\python.exe -m pix.test_captura
```

诊断会输出定位坐标和区域宽高，或具体失败原因。

**截图正常，但循环没有动作？**

确认已单独点击“启动循环”，游戏内插件已启用，角色处于战斗并选中了存活、可攻击的目标。查看日志中的 `Idle` 原因；正在施法、引导、蓄力或没有满足技能条件时，循环会等待。

**有动作日志，但技能没有施放？**

检查游戏进程、客户端语言和宏绑定是否匹配。技能还受射程、资源与冷却限制；动作日志表示程序选择了该动作，不表示游戏已确认施法成功。

**能否用于其他职业、怀旧服或非中文客户端？**

当前实现只围绕正式服烈日惩戒骑的一套循环维护。其他职业和版本没有适配；非中文客户端需要调整宏中的技能名称。

## 共用环境与构建

本项目共用 [PixWOW 根目录](../README.md) 的 Python 3.13 与根 `requirements.txt`。安装依赖在根目录运行 `C:\python\python.exe -m pip install -r requirements.txt`；运行与检查命令在 `PixRetribution` 子目录执行，工作目录决定加载哪份 `pix`。

在仓库根目录运行 `./build.ps1` 统一打包，产物位于根目录的 `dist/PixRetribution/`，分发时保留整个目录。构建要求与自动发现规则见[根目录构建说明](../README.md#构建全部项目)。

## 许可与配图

本项目采用 [GNU GPLv3](LICENSE)。横幅位于 [banner.png](banner.png)，提示词与来源说明见 [.context/banner.prompt.md](.context/banner.prompt.md)。
