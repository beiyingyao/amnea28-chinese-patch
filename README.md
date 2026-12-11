# 【Amnea28：Two Eternities】Steam 简体中文汉化包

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

## 致谢与版权

- 汉化制作：**北樱妖**（使用 大肥鱼 deepseek-v4.1-flash 自制）
- 字体：Noto Sans SC（SIL Open Font License 1.1）

本汉化仅供学习交流使用，**请勿用于商业用途**。
游戏版权归原作者所有，请支持正版。

有问题可联系 QQ：402585280

---

⭐ 如果这个汉化对你有帮助，欢迎点个 Star！
