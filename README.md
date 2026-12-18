<div align="center">

<img src="docs/images/hero.png" alt="讲到你懂：论文、审稿意见、源码，讲成一页能动手玩的图解">

# 讲到你懂

**看不懂的论文和源码，拖一拖就明白**

把论文、审稿意见、源码，讲成一页能动手玩的中文图解

<a href="#claude"><img src="docs/images/chip-claude.png" width="23%" alt="Claude"></a>
<a href="#claude-code"><img src="docs/images/chip-claude-code.png" width="23%" alt="Claude Code"></a>
<a href="#codex"><img src="docs/images/chip-codex.png" width="23%" alt="Codex"></a>
<a href="#deepseek-harness"><img src="docs/images/chip-deepseek.png" width="23%" alt="DeepSeek Harness"></a>

[**看效果**](#看效果) · [**安装**](#安装) · [**怎么用**](#怎么用) · [**改成自己的讲法**](#改成自己的讲法)

</div>

## 看效果

### 源码：每一行都代入真数字

<img src="docs/images/code.gif" width="100%" alt="逐步走读代码，数字代入当前行">

### 论文：拖一下，看结论在哪里翻转

<img src="docs/images/paper.gif" width="100%" alt="拖动成本滑块，两个检验数给出不同结论">

### 新概念：先看图，再看公式

<img src="docs/images/concept.png" alt="两个检验数看的深度不同">

完整页面下载后用浏览器打开：[`paper.html`](examples/paper.html) 讲一篇运筹学论文，[`code.html`](examples/code.html) 讲 [`pricing_demo.py`](examples/pricing_demo.py)。

## 安装

选你用的那一个。命令在 macOS、Linux 终端和 Windows PowerShell 里都能用，需要先装 Git。

<a id="claude"></a>

<img src="docs/images/install-claude.png" alt="Claude 网页版、桌面版">

1. 下载 [**illustrated-explainer.zip**](https://github.com/WangZH18/illustrated-explainer/raw/main/dist/illustrated-explainer.zip)，不要解压。
2. 打开 **Settings > Capabilities**，开启 **Code execution and file creation**（新版设置里叫 **Create and edit files**）。团队版和企业版由管理员开启。
3. 点侧栏的 **Plugins**，再点 **Add > Upload plugin**，选这个 ZIP。侧栏显示的是 **Customize** 时，走 **Customize > Skills > + > Create skill > Upload a skill**。

<details>
<summary><b>更新和卸载</b></summary>

- **卸载**：在 [skill 列表](https://claude.ai/customize/skills/yours)点开它，关掉右上角的开关，再点 **... > Delete**。
- **更新**：先卸载，再上传新的 ZIP。

</details>

<a id="claude-code"></a>

<img src="docs/images/install-claude-code.png" alt="Claude Code">

```bash
git clone https://github.com/WangZH18/illustrated-explainer.git "$HOME/.claude/skills/illustrated-explainer"
```

检查：输入 **`/illustrated-explainer`**，能看到它就装好了。看不到就运行 **`/reload-skills`**。

<details>
<summary><b>只给一个项目用、更新、卸载</b></summary>

- **只给一个项目用**：在项目根目录运行

  ```bash
  git clone https://github.com/WangZH18/illustrated-explainer.git .claude/skills/illustrated-explainer
  ```

- **更新**：`git -C "$HOME/.claude/skills/illustrated-explainer" pull`
- **卸载**：删掉 `illustrated-explainer` 文件夹。

</details>

<a id="codex"></a>

<img src="docs/images/install-codex.png" alt="Codex">

```bash
git clone https://github.com/WangZH18/illustrated-explainer.git "$HOME/.agents/skills/illustrated-explainer"
```

检查：输入 **`/skills`**，能看到它就装好了。看不到就重启 Codex。

<details>
<summary><b>只给一个项目用、更新、卸载</b></summary>

- **只给一个项目用**：在项目根目录运行

  ```bash
  git clone https://github.com/WangZH18/illustrated-explainer.git .agents/skills/illustrated-explainer
  ```

- **更新**：`git -C "$HOME/.agents/skills/illustrated-explainer" pull`
- **卸载**：删掉 `illustrated-explainer` 文件夹。

</details>

<a id="deepseek-harness"></a>

<img src="docs/images/install-deepseek.png" alt="DeepSeek Harness">

它和 Codex 读同一个文件夹。**给 Codex 装过的，这里不用再装。**

```bash
git clone https://github.com/WangZH18/illustrated-explainer.git "$HOME/.agents/skills/illustrated-explainer"
```

检查：不用重启。在对话里输入 **`/`**，菜单里有 **`illustrated-explainer`** 就装好了。

只给一个项目用、更新、卸载，和 [Codex](#codex) 一样。

### 可选：更好看，检查更完整

不装也能用。**fonttools** 把宋体标题和代码字体装进页面，没有它就用系统字体；**Playwright** 多查脚本报错和手机显示：

```bash
python -m pip install fonttools playwright
python -m playwright install chromium
```

## 怎么用

给它论文 PDF、代码文件夹或审稿意见，**直接说要讲什么**：

```text
用图解带我读懂这篇论文，我是小白
把 src/solver.py 的主流程讲给我听，拿一份具体数据走一遍
带我逐条过一遍这份审稿意见，每条让我自己判断
```

也可以点名调用：

| 在哪里用 | 输入 |
|---|---|
| **Claude Code**、**DeepSeek Harness** | `/illustrated-explainer` |
| **Codex** | `$illustrated-explainer` |

然后它会这样带你走：

1. **列难点**：先告诉你要讲哪几处。
2. **一次一页**：做完一页就停下等你。
3. **随时追问**：没看懂就问，缺的内容会补进页面。
4. **你来定**：看懂了、定下来了，再做下一页。

**加一句你的背景，讲法会跟着变**，例如“我懂线性规划，对偶值不用解释”。

> 替期刊审稿时，先查期刊规定：许多期刊不允许把未公开的稿件交给 AI。

## 改成自己的讲法

| 想改什么 | 改哪个文件 |
|---|---|
| **工作流程** | [`SKILL.md`](SKILL.md) |
| **论文、审稿、代码页各讲哪几块** | [`references/outline.md`](references/outline.md) |
| **用词、数字、重点、图的规则** | [`references/writing.md`](references/writing.md) |
| **页面样式** | [`assets/page-template.html`](assets/page-template.html) |

## 许可证

[MIT](LICENSE)。字体取自 [Noto Serif CJK](https://github.com/notofonts/noto-cjk)、[Inter](https://github.com/rsms/inter) 和 [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono)（[OFL 1.1](assets/fonts/OFL.txt)）。软件图标取自 [Lobe Icons](https://github.com/lobehub/lobe-icons)（MIT），商标归各自公司所有。
