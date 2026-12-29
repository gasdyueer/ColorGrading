# 色彩分级（AviUtl2）简体中文版

色彩分级是用于 AviUtl ExEdit2 的视频调色插件。它提供独立的调色画面，可以在其中完成色轮、曲线、节点、局部限定、LUT、降噪、效果和示波器等工作。

本仓库是 [10ri3N/ColorGrading](https://github.com/10ri3N/ColorGrading) 的简体中文分支，当前基于上游 v1.9，提供中文界面和中文参数名。

![界面截图](images/screen.png)

## 功能

- **自动调色**：根据当前帧生成 10 种调色预览，选择后写入当前节点的参数。
- **色轮与曲线**：按明暗区域调整色偏，支持 RGB 曲线以及按色相、饱和度调整。
- **节点**：把调整拆分为多个节点，可按串行或分支方式连接。
- **局部调整**：使用窗口面板按形状（带自动跟踪）限定范围，或使用限定器按颜色限定范围。
- **LUT**：读取 `.cube` 文件，也可把当前调色结果导出为 LUT。
- **降噪与 16 种效果**：包括辉光、镜头光晕、模糊、马赛克、胶片颗粒、移除对象等。
- **示波器**：波形、分量图、矢量和直方图。

## 环境要求

- Windows 10 / 11（64 位）
- AviUtl ExEdit2 2.1.23 或更高版本
- 不需要其他软件

上游说明中记录的实际运行验证环境为 Windows 11（GeForce RTX 5070 Ti）。

## 下载与安装

简体中文版安装包见 [Releases](https://github.com/gasdyueer/ColorGrading/releases)，当前版本为 `v1.9-zh`，资产包括：

- `ColorGrading_v1.9-zh.au2pkg.zip`
- `SHA256SUMS.txt`

### 方式一：拖放安装

1. 先退出 AviUtl2。
2. 将 `ColorGrading_v1.9-zh.au2pkg.zip` 拖到 AviUtl2 的预览画面上。
3. 按提示完成安装。

### 方式二：手动安装

1. 退出 AviUtl2。
2. 解压 `ColorGrading_v1.9-zh.au2pkg.zip`。
3. 把其中的 `Plugin`、`Script`、`Language` 三个文件夹放入 `C:\ProgramData\aviutl2`。
4. 启动 AviUtl2；如果出现脚本或插件加载确认画面，请确认来源后允许加载。

更新版本时，请先退出 AviUtl2，再覆盖对应文件。安装包包含：

- `Plugin/ColorGradePanel.aux2`：面板插件本体
- `Script/カラーグレーディング.anm2`：效果脚本
- `Language/zh.ColorGradePanel.aul2`：面板界面简体中文
- `Language/zh.カラーグレーディング.aul2`：效果与参数简体中文
- `licenses/`：MIT License 与 AviUtl2 SDK License

## 简体中文支持

面板插件已接入 AviUtl2 的语言接口（`InitializeConfig` / `config->translate`），当 AviUtl2 的语言设置为「简体中文」时，面板、窗口名、布局名、菜单和效果参数会自动显示为中文。

语言文件：

- `Language/zh.ColorGradePanel.aul2`：面板界面（色轮、曲线、节点编辑器、窗口面板、限定器、示波器、菜单、提示语等）
- `Language/zh.カラーグレーディング.aul2`：效果脚本的滤镜名、参数名和下拉选项

如需修改译文，可直接编辑这两个 `.aul2` 文件中等号右侧的文字。相同的词在面板和脚本两份文件中应保持一致，界面名称才能与本体菜单对应。

## 使用方法

1. 在时间线上右键视频，选择「切换到调色画面」。返回编辑画面时，右键选择「返回编辑画面」。
2. 选中视频，点击左下角的「＋添加效果」。
3. 拖动圆形色轮调整颜色。

如果不确定如何调色，可在第 2 步点击「自动调色」，从并排的预览中选择一个；应用后仍可通过色轮等控件继续修改。

| 想做的事 | 操作 |
|---|---|
| 自动确定色调 | 点击上方的「自动」（画面较窄时在右上角的「▾」中）。强度有 3 档。不会修改手动调整过的节点，而是在其后添加新节点 |
| 分开调整 | 在节点编辑器中点击「＋节点」；右键还可选择分支等节点类型 |
| 只调整局部 | 使用「窗口面板」按形状限定，或使用「限定器」按颜色限定 |
| 复制到其他视频 | 右键视频选择「复制调色」，再右键目标视频选择「粘贴调色」（支持多选） |
| 只复制节点 | 在节点编辑器中用 `Ctrl+C` 复制、`Ctrl+V` 替换所选节点的调整、`Ctrl+Shift+V` 作为新节点添加 |
| 添加效果 | 在节点编辑器的「效果」中点击或拖动 |
| 移除物体 | 在列表中点击「移除对象」，用出现的圆形包围要移除的物体 |

## 限制

- 4K 视频中，分支节点的颜色显示不正确（画面会出现警告）。请改为串行连接，或在全高清下使用。
- 4K 视频中不能使用降噪的「时间」方式（「空间」方式可用）。
- 降噪计算量较大。播放卡顿时，可减少「前后的帧数」。
- 去尘功能仅支持视频文件，且对首帧和末帧无效。
- 「自动」按点击时的帧计算数值，播放过程中不会自动变化；场景变化较多的视频请分段使用。
- 导出的 LUT 只包含颜色变换，不包含窗口、模糊、降噪和效果。
- 自动跟踪的运动不会复制到其他视频。
- 请先备份重要工程再试用。

## 卸载

先返回普通编辑画面并退出 AviUtl2，然后删除 `C:\ProgramData\aviutl2` 下的以下文件。删除后，使用了该效果的项目将无法继续应用调色。

- `Plugin\ColorGradePanel.aux2`、`Plugin\ColorGradePanel.ini`
- `Script\カラーグレーディング.anm2`
- `Default\カラーグレーディング.layout`（中文界面下为 `Default\色彩分级.layout`）
- `Default\カラグレ前の画面.layout`（中文界面下为 `Default\调色前画面.layout`）

## 构建与发布

本仓库包含面板插件的 C++ 源码、效果脚本、语言文件和发布脚本。

### 构建面板插件

需要安装 Visual Studio（C++ 工具链）和 Windows SDK。

```bat
panel\build.bat dll
```

产物位于 `panel/build/ColorGradePanel.aux2`。不传参数运行 `panel\build.bat` 会额外编译测试程序（`node`、`window`、`track`、`panel`）。

### 运行检查

```bat
python test_compile.py
```

检查效果脚本内嵌 HLSL 的编译（与本体一致启用“警告视为错误”）、Lua 语法和局部变量余量。`test_grade.py` 是数值验证脚本，需要 Python、ctypes、NumPy 和可用的图形环境。

### 打包发布

先完成面板插件构建，再运行：

```bat
python build_release.py
```

脚本会：

1. 校验效果脚本版本与 DLL 内的版本字符串是否与 `VER` 一致；
2. 在 `配布/` 下生成 `ColorGrading_v{TAG}.au2pkg.zip`（当前为 `ColorGrading_v1.9-zh.au2pkg.zip`）；
3. 生成配套的 `配布/SHA256SUMS.txt`；
4. 将 `Plugin`、`Script`、`Language`、许可证及 `package.ini` / `package.txt` 打包进安装包。

发布时按仓库约定创建对应 tag（例如 `v1.9-zh`），并将安装包与 `SHA256SUMS.txt` 一并上传到 GitHub Release。

## 目录结构

- `panel/`：面板插件 C++ 源码、`build.bat`、SDK 头文件与测试
- `Language/`：简体中文 `.aul2` 语言文件
- `カラーグレーディング.anm2`：AviUtl2 效果脚本（Lua + HLSL）
- `build_release.py`：生成 `.au2pkg.zip` 与 `SHA256SUMS.txt`
- `test_compile.py` / `test_grade.py`：脚本编译检查与数值验证
- `配布/`：本地生成的发布产物（不纳入版本控制）
- `CHANGELOG.md`：版本变更记录

## 变更记录

各版本更新内容见 [CHANGELOG.md](CHANGELOG.md)。当前记录的简体中文版本为 `v1.9-zh` 与 `v1.7-zh`。

## 许可证与致谢

- 原版作者：10ri3N（[10ri3N/ColorGrading](https://github.com/10ri3N/ColorGrading)）
- 简体中文翻译与面板语言支持：gasdyueer

本项目采用 MIT License，详见 [LICENSE](LICENSE)。插件不会将视频或设置发送到外部，也与其它视频编辑软件的官方无关。
