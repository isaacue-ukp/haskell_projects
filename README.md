# haskell_projects

Haskell 与 Agda 的课程学习仓库，包含课程讲义、课后作业、练习程序和几个可独立构建的 Stack 项目。

## 目录

| 目录 | 内容 |
| --- | --- |
| [FPslides/](FPslides/) | 课程讲义。`2025/slides/` 为往年资料，`2026/slides/_agda/` 为 2026 年 Agda/BMF 相关原始 PDF（ch16–Ch28，含补齐的 Ch25），`2026/slides/_haskell/` 为 Haskell 课件源文件；`2026/handout/` 是整合翻译后的 Ch16–Ch28 中文合订讲义（Markdown、PDF、LaTeX）及其生成脚本。 |
| [Homework/](Homework/) | 按 Lesson 编号的课后作业。`HWn.hs` 是正式作业，`NN-M.hs` 是课堂或课后练习。 |
| [gpt-problems/](gpt-problems/) | 额外的 GPT 出题练习，文件名使用月日（如 `1023.hs`）。 |
| [TestPrograms/](TestPrograms/) | 课堂演示和实验代码，例如 `Countdown.hs`、`MonadicParser/` 以及 Functor/Applicative/Monad 相关示例。 |
| [stackwork/](stackwork/) | 可独立构建的 Stack 项目：`guess`、`qsort`、`random-num`。 |
| [examples/](examples/) | 最小示范文件：`main.hs` 和 `Hello.agda`，不属于作业或练习。 |

根目录只放仓库级文件（README、忽略规则等），新的程序放进对应目录。

## 运行方式

### 单个 Haskell 文件

只有模块、没有 `main` 的文件用 GHCi 加载：

```bash
ghci Homework/Lesson16/HW11.hs
```

带 `main` 的程序可以直接运行：

```bash
runghc examples/main.hs
```

只做类型检查、不生成 `.hi`/`.o`：

```bash
ghc -fno-code -fno-write-interface Homework/Lesson16/HW11.hs
```

### Stack 项目

三个项目各自包含 `stack.yaml`，都使用 lts-24.59 快照和 USTC 镜像：

```bash
cd stackwork/guess
stack build
stack exec guess-exe
```

其他可执行文件分别是 `qsort-exe` 和 `random-num-exe`。

### Agda

```bash
agda Homework/Lesson17/HW11.agda
```

需要 Agda 2.8.0.2 和 agda-stdlib 2.4。stdlib 通过 `%APPDATA%\agda\libraries` 注册；换机器时需要重新配置。

### 讲义生成脚本

脚本用 `reportlab` 生成 PDF，建议用 Python 3.12 环境运行：

```bash
uv run --python 3.12 --with reportlab python FPslides/2026/work/build_haskell_reference.py
uv run --python 3.12 --with reportlab python FPslides/2026/work/build_haskell_one_page.py
```

输出在 `FPslides/2026/output/pdf/`（部分旧生成脚本已不在当前工作区，上述命令仅供参考历史版本）。

### Agda / BMF 中文合订讲义（Ch16–Ch28）

[FPslides/2026/handout/](FPslides/2026/handout/) 收录了 2026 年 Ch16–Ch28 共 13 份课件的整合讲义：

- [Agda_Handout_2026_Ch16-Ch28_zh.pdf](FPslides/2026/handout/Agda_Handout_2026_Ch16-Ch28_zh.pdf)：A4 排版合订 PDF（带目录与书签）。
- [Agda_Handout_2026_Ch16-Ch28_zh.md](FPslides/2026/handout/Agda_Handout_2026_Ch16-Ch28_zh.md)：Markdown 源文件，引用的图片位于同目录 `assets/`（移动 `.md` 时需一并移动）。
- `Agda_Handout_2026_Ch16-Ch28_zh.tex`：XeLaTeX 源文件，使用相对路径引用 `assets/`。

英文标题与讲解译为中文；数学公式与推导写成 LaTeX 数学文本（`aligned` 对齐），Agda/Haskell 代码逐字符恢复为可选中、可复制的 Unicode 代码文本（Markdown 中为 ` ```agda ` 代码块）；仅网页截图、封面、Logo 与极少量复杂矢量图保留原图。同一帧的逐步显示动画已合并，替换型推导步骤按序保留，连续同标题 PPT 页合并去重。

如需从原始 PDF 重新生成（依赖 `pymupdf`、`pypdf`、`Pillow`、DeepSeek API 与 XeLaTeX 的 `ctex`、`unicode-math`、`tcolorbox` 宏包）：

```bash
python FPslides/2026/handout/work/extract.py
python FPslides/2026/handout/work/translate.py   # 已有 raw_translations.json 缓存；新句子需要环境变量 DEEPSEEK_API_KEY
python FPslides/2026/handout/work/build_handout.py
cd FPslides/2026/handout
xelatex -interaction=nonstopmode -output-directory=work Agda_Handout_2026_Ch16-Ch28_zh.tex
xelatex -interaction=nonstopmode -output-directory=work Agda_Handout_2026_Ch16-Ch28_zh.tex
cp work/Agda_Handout_2026_Ch16-Ch28_zh.pdf .
```

## 环境版本

| 工具 | 版本 |
| --- | --- |
| GHC | 9.10.3 |
| Stack | 3.11.1 |
| Stackage 快照 | lts-24.59 |
| Agda | 2.8.0.2 |
| agda-stdlib | 2.4 |
| Python（讲义脚本） | 3.12 + reportlab（历史脚本）；当前合订讲义脚本使用 3.14 + pymupdf / pypdf / Pillow |
| XeLaTeX（合订讲义） | TeX Live 2026（`ctex`、`unicode-math`、`tcolorbox`、`fvextra`） |

## 约定

- 作业放在 `Homework/LessonNN/`：正式作业用 `HWn.hs`，练习用 `NN-M.hs`。
- 新增练习/实验放 `TestPrograms/` 或 `gpt-problems/`；最小示范放 `examples/`。
- 不提交生成物：`*.agdai`、`__pycache__/`、`.stack-work/`、`*.hi`、`*.o` 等已在 `.gitignore` 中忽略。
