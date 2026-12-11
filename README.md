# 【Amnea28：Two Eternities】Steam 简体中文汉化包

<p align="center">
  <a href="https://creativecommons.org/licenses/by-sa/4.0/"><img src="https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg" alt="License: CC BY-SA 4.0"></a>
  <img src="https://img.shields.io/badge/Platform-Steam-blue" alt="Steam">
  <img src="https://img.shields.io/badge/Ren'Py-8.1.1-green" alt="Ren'Py">
</p>

> **Amnea 28: Two Eternities** 简体中文汉化补丁
> 适用版本：Steam 版 1.0（Ren'Py 8.1.1）

---

## 简介

本补丁为俄罗斯视觉小说 **《Amnea 28: Two Eternities》（失忆症28：双重永恒）** 的简体中文汉化。

汉化覆盖全部游戏剧情与界面，安装后启动即为中文，无需任何额外设置。

---

## 汉化内容

| 类别 | 内容 |
| --- | --- |
| 剧情文本 | 共通线 + 全部角色线（Josh / Kord / Debra / Vince / Li）+ 真结局 + 全部结局 + 后日谈 + 小剧场 |
| 界面 | 主菜单、游戏内菜单、设置菜单、存档 / 读档界面 |
| 系统 | 手机聊天界面、短信、词典、成就、流程图、压力条 |
| 引擎 | 字体层替换，解决中文显示为方块 / 空白的问题 |

---

## 安装方法

1. **完全退出游戏**（Steam 中右键 → 管理 → 退出，或确认任务管理器中无 `Amnea28.exe` 进程）
2. 把本仓库中的 `game` 文件夹拖到**游戏根目录**覆盖

   游戏根目录一般位于：
   ```
   ...\steamapps\common\Amnea 28 Two Eternities\
   ```
3. 覆盖后目录结构应为：
   ```
   ...\Amnea 28 Two Eternities\game\tl\Chinese\        （74 个 .rpy 文件）
   ...\Amnea 28 Two Eternities\game\fonts\NotoSansSC-Regular.otf
   ```
4. 启动游戏，即为中文

> 首次启动时游戏会重新编译脚本，请稍等片刻。

---

## 卸载方法

删除游戏目录下的 `game\tl\Chinese` 整个文件夹即可恢复原文。

`game\fonts\NotoSansSC-Regular.otf` 可一并删除，不影响原版运行。

---

## 常见问题

<details>
<summary><b>Q: 界面文字显示成一排方框 □□□ 或完全空白？</b></summary>

说明中文字体没有生效。请确认：

- `game\fonts\NotoSansSC-Regular.otf` 存在，且大小约 **15.7 MB**
- `game\tl\Chinese\zz_apply.rpy` 存在
- 安装时游戏**完全退出**，否则文件会覆盖失败
</details>

<details>
<summary><b>Q: 装完还是俄文？</b></summary>

检查 `game\tl\Chinese` 目录下是否有 **74 个** `.rpy` 文件。

首次启动游戏会重新编译，稍等片刻即可。
</details>

<details>
<summary><b>Q: 想改回原版语言？</b></summary>

删除 `game\tl\Chinese` 文件夹即可。
</details>

<details>
<summary><b>Q: 字体太大或太小？</b></summary>

本汉化包**不改变**原版字号与布局，只替换字体文件。
</details>

---

## 技术说明

原版界面字体（Underdog、Neucha、PT Sans 等）只有西里尔与拉丁字形，没有简体汉字，
中文渲染后会变成方格或空白。

本补丁通过 Ren'Py 的 `config.font_replacement_map` 在引擎层把这些字体统一替换为
**Noto Sans SC**，因此不影响排版与字号。

> ⚠️ **关键细节**：映射表的值必须是 `(字体, 粗体, 斜体)` **三元组**。
> 写成纯字符串会让 Ren'Py 在渲染时按字符解包而崩溃
> （`ValueError: too many values to unpack (expected 3)`），
> 这是早期版本菜单空白的根本原因。

---

## 文件清单

```
game/
├── fonts/
│   └── NotoSansSC-Regular.otf      # 中文字体（15.7 MB）
└── tl/Chinese/                     # 74 个翻译脚本
    ├── zz_apply.rpy                # 字体映射 + 语言强制
    ├── script.rpy                  # 主线
    ├── screens.rpy / common.rpy    # 界面
    ├── options.rpy                 # 设置
    ├── code__full__*.rpy           # 各角色线剧情
    └── ...
```

---

## 授权 / License

本汉化包采用**分层授权**，不同部分适用不同协议。完整声明见 [`LICENSE.txt`](LICENSE.txt)。

| 内容 | 授权 | 权利人 |
| --- | --- | --- |
| 🀄 **汉化翻译文本**（字幕、界面、名词译法） | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | 北樱妖 |
| 💻 **汉化脚本代码**（字体映射、语言强制启用） | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | 北樱妖 |
| 🔤 **Noto Sans SC 字体** | [SIL OFL 1.1](https://scripts.sil.org/OFL) | Google / Adobe |
| 🎮 **游戏原作内容**（剧情 / 美术 / 音乐 / 程序） | **不属于本声明范围** | 原作者及发行方 |

协议全文：[简体中文](LICENSE-CC-BY-SA-4.0-zh.txt) · [English](LICENSE-CC-BY-SA-4.0.txt)

### 您可以

- **共享** — 以任何媒介或格式复制、发行本汉化文本
- **演绎** — 修改、转换或以本汉化文本为基础进行创作
- 用于任何目的，包括商业目的

### 但必须遵守

- **署名（BY）** — 给出适当署名，提供协议链接，并说明是否作出修改
- **相同方式共享（SA）** — 若再创作，必须以相同协议分发您的贡献
- **不得增加限制** — 不得以法律或技术手段限制他人行使协议允许的权利

### 重要限制

> ⚠️ 本授权**仅覆盖汉化者自行创作的翻译文本与脚本代码**。
> 汉化者对游戏原作内容不享有任何权利，也无权就此作出授权。
>
> 本汉化包是原游戏的衍生作品，使用它仍须以**合法持有正版游戏**为前提。
> CC BY-SA 的"相同方式共享"条款仅约束对本汉化文本的再分发，不约束游戏原作。

### 转载署名格式

```
《Amnea 28: Two Eternities》简体中文汉化包
原作汉化：北樱妖
来源：https://github.com/beiyingyao/amnea28-chinese-patch
授权：CC BY-SA 4.0
```

---

## 致谢与版权

- 汉化制作：**北樱妖**（使用 大肥鱼 deepseek-v4.1-flash 自制）
- 字体：Noto Sans SC（SIL Open Font License 1.1）

汉化文本与脚本采用 **CC BY-SA 4.0** 授权，详见 [LICENSE.txt](LICENSE.txt)。
游戏版权归原作者所有，请支持正版。

有问题可联系 QQ：402585280

---

⭐ 如果这个汉化对你有帮助，欢迎点个 Star！

