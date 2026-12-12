# PixWOW

六个独立的魔兽世界像素项目，共用 Python 3.13 开发环境与仓库规范。各项目的 Python、Lua、配图和使用说明保留在自己的目录内。

| 项目 | 专精 | 像素布局 |
| --- | --- | --- |
| [PixForeverWarriorTank](PixForeverWarriorTank/README.md) | Forever 防战 | [layout](PixForeverWarriorTank/.context/layout.md) |
| [PixBlood](PixBlood/README.md) | 鲜血死亡骑士 | [layout](PixBlood/.context/layout.md) |
| [PixBeastMastery](PixBeastMastery/README.md) | 兽王猎人 · 群兽领袖 | [layout](PixBeastMastery/.context/layout.md) |
| [PixHoly](PixHoly/README.md) | 神圣圣骑士 · 烈日先驱 | [layout](PixHoly/.context/layout.md) |
| [PixProtection](PixProtection/README.md) | 防护圣骑士 · 铸光者 | [layout](PixProtection/.context/layout.md) |
| [PixRetribution](PixRetribution/README.md) | 惩戒圣骑士 · 烈日先驱 | [layout](PixRetribution/.context/layout.md) |

## 环境与运行

在 Windows 上将 64 位 CPython 3.13 安装到 `C:\python`，然后在 PowerShell 中安装依赖：

```powershell
git clone https://github.com/liantian-cn/PixWOW.git
cd PixWOW
C:\python\python.exe -m pip install -r requirements.txt
```

六个应用共用 `C:\python` 中的包。根目录的 `requirements.txt` 只列运行、静态检查和打包的直接依赖。清单变更后重新执行安装命令，使用 `C:\python\python.exe -m pip check` 检查依赖冲突。`pyproject.toml` 只配置 Pyright。

进入对应子目录运行，例如：

```powershell
cd PixBlood
C:\python\pythonw.exe -m pix
```

六个项目的 Python 包都叫 `pix`，工作目录决定运行哪个项目。不要直接在仓库根目录执行 `pythonw -m pix`。游戏插件安装、专精设置和截图诊断见各项目 README。

### BAT 与桌面快捷方式

`scripts/` 目录为六个应用分别提供同名 BAT，例如 `scripts/PixBlood.bat`。

安装依赖后，右键对应 BAT，选择“以管理员身份运行”。脚本根据自身位置定位应用目录，在该目录运行 `C:\python\pythonw.exe -m pix`，随后关闭启动控制台。目录定位、解释器检查或进程创建失败时显示错误并暂停；应用启动后的运行错误不会在 BAT 窗口中展示。

可为 BAT 创建桌面快捷方式，在快捷方式的“属性 → 高级”中勾选“用管理员身份运行”，将“运行方式”设为“最小化”，并使用对应应用的 `pix/assets/app.ico` 图标。应用本身要求管理员权限。快捷方式绑定创建时的仓库位置，移动仓库后需更新目标和起始位置。

## 文档与检查

- 共用经验：[字形覆盖](.context/cell-glyph-coverage.md)、[宏快捷键顺序](.context/macro-key-order.md)。
- 专属文档：各项目 `.context/layout.md`（布局）、`keymap.md`（键位）、`rotation.md`（循环与思路），以及 `banner.prompt.md`（配图提示词）。
- 开发约定：统一由根 [AGENTS.md](AGENTS.md) 管理，包含各专精约束和按任务读取文档的规则。
- 各项目根目录保留 LICENSE、README、banner.png 和 CHANGELOG.md。导入时保留的本地提示、布局表和 JSON 资料继续受原忽略规则管理，不随 Git 克隆分发。

在根目录对指定项目执行现有检查：

```powershell
C:\python\python.exe -m pyright PixBlood/pix
C:\python\python.exe -m compileall -q PixBlood/pix
git diff --check
```

替换目录名即可检查其他项目。根 Pyright 配置为六份 `pix` 设置了独立的导入根。

## 构建全部项目

构建需要 Windows x64、CPython 3.13，以及带 Windows SDK 的 Visual Studio C++ 构建工具。安装上述依赖后，在根目录执行：

```powershell
.\build.ps1
# 或直接执行 Python 入口
C:\python\python.exe build.py
```

脚本根据自身位置定位仓库，也可以从其他工作目录通过脚本路径调用。它只扫描根目录的直接子目录：目录名以 `Pix` 开头（区分大小写），且存在 `pix/__main__.py`，就按名称排序逐个打包。未来新增项目满足这两个条件即可，无需修改项目清单；入口按 `python -m pix` 的语义执行，不要求定义 `main()`。没有匹配项目时返回失败。

构建直接使用当前解释器已安装的运行依赖和 Nuitka，不自动安装或更新 Python 包。各项目独立编译，中间文件与编译报告位于 `build/nuitka/<项目名>/`。首次构建可能下载编译辅助工具，耗时较长。

产物位于 `dist/<项目名>/<项目名>.exe`，分发时需要复制整个 `dist/<项目名>/` 目录。EXE 使用目录名命名，保留管理员权限及无控制台设置。不写产品版本，也不写依赖版本号的 Windows 产品名和文件描述元数据。运行日志位于 `%LOCALAPPDATA%/<项目名>.stdout.log` 和对应的 `.stderr.log`。项目的 `pix/assets/app.ico`、`pix/assets/`、`pix/lua/` 存在时纳入打包，不要求固定业务模块或 Lua TOC。

每个项目在 EXE、入口编译结果和资源校验通过后才替换旧产物，替换失败时回滚。单个项目失败会保留旧产物并继续其余项目；最后汇总结果，任一失败返回非零退出码。缺少运行依赖或 Nuitka 时，在编译前整体退出。脚本不会清空整个 `dist` 或删除其他项目的产物。
