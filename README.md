![讲到你懂](docs/images/hero.png)

# 讲到你懂：看不懂的论文和源码，拖一拖就明白

**把论文、审稿意见、源码，讲成一页能动手玩的图解。** 用于 Claude、Codex 和 DeepSeek Harness 的 skill，讲解用中文。

[看效果](#看效果) · [安装](#安装) · [怎么用](#怎么用)

## 看效果

### 源码：每一行都代入真数字

![逐步走读代码，数字代入当前行](docs/images/code.gif)

### 论文：拖一下，看结论在哪里翻转

![拖动成本滑块，两个检验数给出不同结论](docs/images/paper.gif)

### 新概念：先看图，再看公式

![两个检验数看的深度不同](docs/images/concept.png)

完整示例在 [`examples/`](examples)，下载后用浏览器打开：[`paper.html`](examples/paper.html) 讲一篇运筹学论文，[`code.html`](examples/code.html) 讲 [`pricing_demo.py`](examples/pricing_demo.py)。

## 安装

### Claude 网页版、桌面版

1. 下载 [`illustrated-explainer.zip`](https://github.com/WangZH18/illustrated-explainer/raw/main/dist/illustrated-explainer.zip)，不要解压。
2. 打开 **Settings > Capabilities**，开启 **Code execution and file creation**（新版设置里叫 **Create and edit files**）。团队版和企业版由管理员开启。
3. 点侧栏的 **Plugins**，再点 **Add > Upload plugin**，选这个 ZIP。侧栏显示的是 **Customize** 时，走 **Customize > Skills > + > Create skill > Upload a skill**。

卸载：在 [skill 列表](https://claude.ai/customize/skills/yours)点开它，关掉右上角的开关，再点 **... > Delete**。更新：先卸载，再上传新的 ZIP。

### Claude Code

macOS、Linux 终端和 Windows PowerShell 通用，需要 Git：

```
git clone https://github.com/WangZH18/illustrated-explainer.git "$HOME/.claude/skills/illustrated-explainer"
```

输入 `/illustrated-explainer`，能看到它就装好了；看不到就运行 `/reload-skills`。

只给一个项目用，在项目根目录运行：

```
git clone https://github.com/WangZH18/illustrated-explainer.git .claude/skills/illustrated-explainer
```

### Codex 和 DeepSeek Harness

两家读同一个文件夹，装一次都能用：

```
git clone https://github.com/WangZH18/illustrated-explainer.git "$HOME/.agents/skills/illustrated-explainer"
```

- **Codex**：输入 `/skills`，能看到它就装好了；看不到就重启 Codex。
- **DeepSeek Harness**：不用重启，在对话里输入 `/`，菜单里有 `illustrated-explainer` 就装好了。

只给一个项目用，在项目根目录运行：

```
git clone https://github.com/WangZH18/illustrated-explainer.git .agents/skills/illustrated-explainer
```

### 用 Git 装的，这样更新和卸载

更新，装在哪里就运行哪一条：

```
git -C "$HOME/.claude/skills/illustrated-explainer" pull
git -C "$HOME/.agents/skills/illustrated-explainer" pull
```

卸载：删掉 `illustrated-explainer` 文件夹。

### 可选：让页面检查更完整

`scripts/check_page.py` 只需 Python 3。装上 Playwright 后，还会检查脚本报错和手机显示：

```
python -m pip install playwright
python -m playwright install chromium
```

## 怎么用

给它论文 PDF、代码文件夹或审稿意见，直接说要讲什么：

```
用图解带我读懂这篇论文，我是小白
把 src/solver.py 的主流程讲给我听，拿一份具体数据走一遍
带我逐条过一遍这份审稿意见，每条让我自己判断
```

也可以点名调用：Claude Code 和 DeepSeek Harness 用 `/illustrated-explainer`，Codex 用 `$illustrated-explainer`。

1. 它先列出要讲的难点。
2. 一次只做一页，做完停下等你。
3. 没看懂就问，它会回答，并把缺的内容补进页面。
4. 你看懂了、定下来了，它再做下一页。

加一句你的背景，讲法会跟着变，例如“我懂线性规划，对偶值不用解释”。

> 替期刊审稿时，先查期刊规定：许多期刊不允许把未公开的稿件交给 AI。

## 改成你自己的讲法

| 想改什么 | 改哪个文件 |
|---|---|
| 工作流程 | [`SKILL.md`](SKILL.md) |
| 论文、审稿、代码页各讲哪几块 | [`references/outline.md`](references/outline.md) |
| 用词、数字、图的规则 | [`references/writing.md`](references/writing.md) |
| 页面样式 | [`assets/page-template.html`](assets/page-template.html) |

## 许可证

[MIT](LICENSE)
