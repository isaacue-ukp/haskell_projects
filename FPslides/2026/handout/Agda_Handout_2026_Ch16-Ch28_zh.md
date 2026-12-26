**2026 函数式编程与 Agda 课程讲义合订本（第 16–28 章）**

原作者：胡振江、张伟（北京大学计算机学院）

## 编制说明

- 本讲义整合自 2026 年课程官方发布的 Ch16–Ch28 共 13 份 Agda/函数式编程相关幻灯片 PDF（`FPslides/2026/slides/_agda`）。其中 Ch25《Fusion and Tupling》依据课程官网讲义页链接补齐，其余 12 份经核对与官网文件完全一致。
- 英文标题、正文讲解、例题与作业说明均翻译为中文；数学公式与推导步骤转写为 LaTeX 数学文本，Agda/Haskell 代码逐字符恢复为可选中、可复制的 Unicode 代码文本；仅网页截图、教材封面、Logo 与极少量复杂矢量图保留高清原图。
- 原 Beamer 课件同一页逐步显示动画已合并（最终完整状态保留；`\only` 替换的推导步骤按顺序完整保留），重复的大纲页合并；连续同名 PPT 页合并为同一节并去除重复出现的代码框。每个主题处标注了对应的原课件页码以便对照。
- 中文翻译仅为准确传达英文讲解，代码、标识符、数学推导与原始版式元素保持原文不变。

## 目录

- 第 16 章 计算式编程导论（原课件 `ch16_intro.pdf`，共 64 页）
- 第 17 章 Agda 基础（原课件 `ch17_agda_basics.pdf`，共 19 页）
- 第 18 章 Agda 中的自然数（原课件 `ch18_agda_nat.pdf`，共 23 页）
- 第 19 章 Agda 中的列表（原课件 `ch19_agda_list.pdf`，共 8 页）
- 第 20 章 内部验证（原课件 `ch20_internal.pdf`，共 18 页）
- 第 21 章 等式理论（原课件 `ch21_equality.pdf`，共 10 页）
- 第 22 章 Bird–Meertens 形式化（BMF）（原课件 `Ch22.pdf`，共 63 页）
- 第 23 章 序列理论概述（in Agda）（原课件 `Ch23_BMF_agda.pdf`，共 33 页）
- 第 24 章 同态（原课件 `Ch24.pdf`，共 65 页）
- 第 25 章 融合与元组化（原课件 `Ch25.pdf`，共 37 页）
- 第 26 章 展开（unfold）（原课件 `Ch26.pdf`，共 22 页）
- 第 27 章 自动并行化（原课件 `Ch27.pdf`，共 42 页）
- 第 28 章 最大标记问题（原课件 `Ch28.pdf`，共 29 页）

# 第 16 章 计算式编程导论

> 原课件：`ch16_intro.pdf`（共 64 页）｜授课日期：2026年11月11日｜原作者：胡振江、张伟

## 规约与实现

#### 大纲
<!-- 原课件页码：2 -->

1 规约与实现

2 问题求解

3 程序演算

#### 规约与实现
<!-- 原课件页码：5 -->

规约描述算法要完成什么任务，表达程序员的意图，应尽可能清晰。

实现描述任务如何完成，表达一个算法（一次执行），应在可用的时间和空间内高效完成。

二者的联系在于：应证明实现满足规约。

#### 如何编写规约？
<!-- 原课件页码：7 -->

用谓词：描述算法输入与输出之间的预期关系。

用函数：描述算法从输入到输出的直接函数映射，该映射可执行，但可能效率极低。

#### 用谓词规约算法（1/3）
<!-- 原课件页码：9 -->

规约：描述算法输入与输出之间的预期关系。

> **例：increase**
>
> 该规约
>
> $$
> \begin{aligned}&\mathit{increase} :: \mathit{Int} \to \mathit{Int} \\ &\mathit{increase}\ x > \mathit{square}\ x\end{aligned}
> $$
>
> 表明 increase 的结果应严格大于其输入的平方，其中 square $x = x * x.$

#### 用谓词规约算法（2/3）
<!-- 原课件页码：12 -->

在这种情况下，先给出一个实现，然后证明它满足规约。

> **例：increase（续）**
>
> 一个实现是
>
> $$
> \mathit{increase}\ x = \mathit{square}\ x + 1
> $$
>
> 可通过如下简单演算证明。
>
> $$
> \begin{aligned}&\mathit{increase}\ x \\ &=\quad \{\, \text{increase 的定义} \,\} \\ &\mathit{square}\ x + 1 \\ &>\quad \{\, \text{算术性质} \,\} \\ &\mathit{square}\ x\end{aligned}
> $$

#### 用谓词规约算法（3/3）
<!-- 原课件页码：13 -->

> **练习**
>
> 给出 increase 的另一个实现，并证明你的实现满足其规约。

#### 用函数规约算法（1/3）
<!-- 原课件页码：15 -->

规约：描述算法从输入到输出的直接函数映射，该映射可执行，但可能效率极低。

> **例：quad**
>
> 计算一个数的四倍的规约可以直截了当地描述为
>
> $$
> \mathit{quad}\ x = x * x * x * x
> $$
>
> 该规约效率不高，因为乘法被使用了三次。

#### 用函数规约算法（2/3）
<!-- 原课件页码：17 -->

有了函数式规约，我们无需发明实现，只需通过演算改进规约。

> **例：quad（续）**
>
> 我们通过以下演算推导（开发）出一个只需两次乘法的有效算法。
>
> $$
> \begin{aligned}&\quad \mathit{quad}\ x \\ &= \{\, \text{规约} \,\} \\ &\quad x * x * x * x \\ &= \{\, \text{since}\, *\, \text{is associative} \,\} \\ &\quad (x * x) * (x * x) \\ &= \{\, \text{square 的定义} \,\} \\ &\quad \mathit{square}\ x * \mathit{square}\ x \\ &= \{\, \text{square 的定义} \,\} \\ &\quad \mathit{square}\ (\mathit{aquare}\ x)\end{aligned}
> $$

#### 用函数规约算法（3/3）
<!-- 原课件页码：18 -->

> **练习**
>
> 扩展有效 quad 推导中的思路，为计算由下式定义的 exp 开发一个有效算法
>
> $$
> \mathit{exp}\ (x,\ n) = x^{n}.
> $$

#### 函数式规约的优点
<!-- 原课件页码：22 -->

函数式规约是可执行的。

函数式规约能够直接通过函数或函数的复合来表达预期的映射，表达能力强。

当所使用的函数结构良好且具有良好的代数性质时，函数式规约适合用于推理。

在本课程中，我们考虑函数式规约。

## 问题求解

#### 鹤龟算
<!-- 原课件页码：24 -->

> **鹤龟问题**
>
> 笼子里混养着一些鹤（tsuru）和龟（kame）。已知共有 6 个头和 20 条腿。求鹤和龟的数量。

#### 幼儿园式方法
<!-- 原课件页码：27 -->

简单枚举

#### 小学
<!-- 原课件页码：33 -->

推理：如果 6 只动物全是鹤，则应有 6 $\times$ 2 = 12 条腿。

然而实际上有 20 条腿，多出的 20 $-$ 12 = 8 条腿必定属于某些龟。

由于一只龟可多出 2 条腿，故有 8 $/$2 = 4 只龟。

因此必有 6 $-$ 4 = 2 只鹤。

#### 中学
<!-- 原课件页码：37 -->

代数（方程理论）

$$
\begin{aligned}x + y &= 6 \\ 2\ x + 4\ y &= 20\end{aligned}
$$

$$
\begin{aligned}\mathrm{which}\ \mathrm{gives} & \\ x &= 2 \\ y &= 4\end{aligned}
$$

同一个问题可能因我们手中所持的工具不同而具有不同的难度。

如果使用方程理论，许多算术问题都能轻松解决。

解决编程问题的工具是什么？我们是否拥有一种用于构造正确且高效程序的“方程理论”？

$$
\Downarrow
$$

计算式编程

#### 一个编程问题
<!-- 原课件页码：41 -->

你能为求解以下问题开发一个正确的线性时间程序吗？

> **最大段和问题**
>
> 给定一个数字列表，求所有连续子列表之和的最大值。
>
> $$
> \begin{aligned}[- 1,\ 3,\ 3, - 4, - 1,\ 4,\ 2, - 1] &= \Rightarrow\ 7 \\ [- 1,\ 3,\ 1, - 4, - 1,\ 4,\ 2, - 1] &= \Rightarrow\ 6 \\ [- 1,\ 3,\ 1, - 4, - 1,\ 1,\ 2, - 1] &= \Rightarrow\ 4\end{aligned}
> $$

#### 一个简单解法
<!-- 原课件页码：47 -->

1 枚举所有段（segs）；

2 计算每个段的和（sums）；

3 计算所有和中的最大值（max）。

> **练习**

长度为 n 的列表有多少个段？


这个简单解法的时间复杂度是多少？

#### 确实存在一个巧妙的解法！
<!-- 原课件页码：48 -->

```agda
mss=0; s=0;
for(i=0;i<n;i++){
s += x[i];
if(s<0) s=0;
if(mss<s) mss= s;
}
```

$$
\begin{aligned}&x\ [i]\ 3\ 1 - 4 - 1\ 1\ 2 - 1 \\ &s\ 0\ 3\ 4\ 0\ 0\ 1\ 3\ 2 \\ &\mathit{mss}\ 0\ 3\ 4\ 4\ 4\ 4\ 4\ 4\end{aligned}
$$

简单解法与巧妙解法之间存在巨大差距！

我们能否从简单解法演算出巧妙解法？

为此需要哪些规则和定理？

如何应用这些规则和定理来完成演算？

我们能否复用这一推导过程来求解类似问题，比如最大递增段和问题？

## 程序演算

#### 变换式编程
<!-- 原课件页码：55 -->

首先编写清晰且正确的程序，然后使用程序变换技术逐步将其变换为更高效的等价程序。

规约：清晰且正确的程序

$$
\Downarrow
$$

折叠/展开程序变换

高效程序

#### 程序演算
<!-- 原课件页码：57 -->

程序演算是一种基于构造式算法学的程序变换，构造式算法学是一个用于建立操作程序的定律/规则/理论的框架。

规约：清晰且正确的程序

$$
\Downarrow
$$

无折叠程序变换

高效程序

#### 程序演算方面的工作
<!-- 原课件页码：59 -->

$$
\begin{aligned}&\mathrm{Algorithm}\ \mathrm{Derivation} \\ &\mathrm{Fold}/\mathrm{Unfold}-\mathrm{based}\ \mathrm{Transformational}\ \mathrm{Programming}\end{aligned}
$$

（Darlington&amp;Burstall:77）

Bird–Meertens 形式化（BMF）（Bird:87） 程序设计代数（Bird&amp;de Moor:96） 我们在计算式程序变换方面的工作 融合（ICFP’96） 元组化（ICFP’97） 累积（NGC’99） 求逆/双向化（MPC’04, PEPM’07, ICFP’07, MPC’10, ICFP’10） 动态规划（ICFP’00, ICFP’03, ICFP’08） 并行化（POPL’98, ESOP’02, PLDI’07, POPL’09, ESOP’12）

#### 本课程将讲授什么？
<!-- 原课件页码：61 -->

$$
\begin{aligned}&\mathrm{Algorithm}\ \mathrm{Derivation} \\ &\mathrm{Fold}/\mathrm{Unfold}-\mathrm{based}\ \mathrm{Transformational}\ \mathrm{Programming}\end{aligned}
$$

（Darlington&amp;Burstall:77）

Bird–Meertens 形式化（BMF）（Bird:87） 程序设计代数（Bird&amp;de Moor:96） 我们在计算式程序变换方面的工作 融合（ICFP’96） 元组化（ICFP’97） 累积（NGC’99） 求逆/双向化（MPC’04, PEPM’07, ICFP’07, MPC’10, ICFP’10） 动态规划（ICFP’00, ICFP’03, ICFP’08） 并行化（POPL’98, ESOP’02, PLDI’07, POPL’09, ESOP’12）

$\Uparrow$ 函数式编程（算法语言的基本概念、程序规约与推理）

#### 计划
<!-- 原课件页码：62 -->

1 演算工具：Agda（约 3 讲）

在 Agda 中学习函数式编程 在 Agda 中学习程序推理 2 程序演算：BMF（约 4 讲）

学习从问题规约出发计算程序的基本编程理论 学习计算程序的基本技术 3 计算式编程的应用（约 1 讲）

学习如何求解一大类优化问题 学习如何自动并行化顺序程序

#### 参考文献
<!-- 原课件页码：63 -->

Aaron Stump, Verified Functional Programming in Agda. ACM Book, 2016.

Ulf Norell, Dependently Typed Programming in Agda. Advanced Functional Programming 2008: 230-266.

Richard Bird, Lecture Notes on Constructive Functional Programming, Technical Monograph PRG-69, Oxford University, 1988.

Richard Bird and Oege de Moor, The Algebra of Programming, Prentice-Hall, 1996.

Roland Backhouse, Program Construction: Calculating Implementation from Specification, Wiley, 2003.

#### 作业
<!-- 原课件页码：64 -->

16-1 按照幻灯片中的三个步骤，编写一个 Haskell 程序求解最大段和问题。

16-2 使用幻灯片中的巧妙算法，编写一个 Haskell 程序求解最大段和问题。

# 第 17 章 Agda 基础

> 原课件：`ch17_agda_basics.pdf`（共 19 页）｜授课日期：2026年11月11日｜原作者：胡振江、张伟

## 什么是 Agda？
<!-- 原课件页码：2 -->

- 一种依赖类型编程语言
  - 用 Haskell 实现
- 一个证明助手：命题即类型
  - 类型：命题
  - 项（函数式程序）：证明

![原课件图或复杂公式](assets/ch17_fig_0000.png)

## 安装
<!-- 原课件页码：3 -->

- 安装 Agda 有几种方式：
  - 使用 Hackage 上发布的源码包
  - 使用为你的平台准备的二进制包
  - 使用 Git 仓库中的开发版本
- 更多信息请参见 https://agda.readthedocs.io/en/latest/getting- started/installation.html

## 教材
<!-- 原课件页码：4 -->

![原课件图或复杂公式](assets/ch17_fig_0001.png)

https://dl.acm.org/doi/book/10.1145/2841316

Agda 源码：http://svn.divms.uiowa.edu/repos/clc/projects/agda/ial-releases/1.2

## 参考文献
<!-- 原课件页码：5–6 -->

![原课件图或复杂公式](assets/ch17_fig_0002.png)

https://plfa.github.io/

17.1 布尔值的函数式编程

## 声明布尔值的数据类型
<!-- 原课件页码：7 -->

bool.agda

```agda
module bool where
-------------------------------
-- datatypes
-------------------------------
data 𝔹 : Set where
   tt : 𝔹
   ff : 𝔹
```

基本命令

加载：C-c C-l 类型检查：C-c C-d 计算：C-c C-n

## 定义布尔运算
<!-- 原课件页码：8–10 -->

```agda
-- not
~_ : 𝔹 → 𝔹
~ tt = ff
~ ff = tt
-- and
_&&_ : 𝔹 → 𝔹 → 𝔹
tt && b = b
ff && b = ff
-- or
_||_ : 𝔹 → 𝔹 → 𝔹
tt || b = tt
ff || b = b
```

注：类型不可省略。

```agda
if_then_else_ : ∀ {ℓ} {A : Set ℓ}
                 → 𝔹 → A → A → A
if tt then y else z = y
if ff then y else z = z
_xor_ : 𝔹 → 𝔹 → 𝔹
tt xor ff = tt
ff xor tt = tt
tt xor tt = ff
ff xor ff = ff
_nor_ : 𝔹 → 𝔹 → 𝔹
x nor y = ~ (x || y)
```

17.2 构造性证明

## Curry–Howard 同构
<!-- 原课件页码：11 -->

- 公式（性质）即类型

```agda
~ ~ tt ≡ tt
```
- 证明即程序

```agda
~~tt : ~ ~ tt ≡ tt
~~tt = refl
~~ff : ~ ~ ff ≡ ff
~~ff = refl
```

定义相等。

```agda
data _≡_ {ℓ} {A : Set ℓ} (x : A) : A → Set ℓ where
   refl : x ≡ x
```

## 使用模式匹配证明定理
<!-- 原课件页码：12 -->

```agda
~~-elim : ∀ (b : 𝔹) → ~ ~ b ≡ b
~~-elim tt = ~~tt
~~-elim ff = ~~ff
```

```agda
&&-idem : ∀ (b : 𝔹) → b && b ≡ b
&&-idem tt = refl
&&-idem ff = refl
```

## 隐式参数
<!-- 原课件页码：13–14 -->

```agda
&&-idem : ∀ (b : 𝔹) → b && b ≡ b
&&-idem tt = refl
&&-idem ff = refl
```

自动推导 $\mathbb{B}$

```agda
&&-idem : ∀ (b) → b && b ≡ b
&&-idem tt = refl
&&-idem ff = refl
```

隐式参数 b

```agda
&&-idem : ∀ {b} → b && b ≡ b
&&-idem{tt} = refl
&&-idem{ff} = refl
```

```agda
&&-idem-tt : tt && tt ≡ tt
&&-idem-tt = &&-idem
```

```agda
=
```

```agda
&&-idem-tt : tt && tt ≡ tt
&&-idem-tt = &&-idem{tt}
```

## 带假设的定理
<!-- 原课件页码：15 -->

```agda
||≡ff₂ : ∀ {b1 b2} → b1 || b2 ≡ ff → b2 ≡ ff
||≡ff₂ {tt} ()
||≡ff₂ {ff}{tt} ()
||≡ff₂ {ff}{ff} p = refl
```

荒谬模式（）：所考虑的情形不可能发生。

课堂练习：证明下列命题。

```agda
||≡ff₁ : ∀ {b1 b2} → b1 || b2 ≡ ff → ff ≡ b1
```

## 对等式证明进行模式匹配
<!-- 原课件页码：16 -->

```agda
||-cong₁ : ∀ {b1 b1' b2} →
           b1 ≡ b1' → b1 || b2 ≡ b1' || b2
||-cong₁ refl = refl
```

![原课件图或复杂公式](assets/ch17_fig_0003.png)

定义性相等

引入等式

![原课件图或复杂公式](assets/ch17_fig_0004.png)

```agda
=
```

```agda
||-cong₁ : ∀ {b1 b1' b2} →
           b1 ≡ b1' → b1 || b2 ≡ b1' || b2
||-cong₁{b1}{.b1’}{b2} refl = refl
```

点模式

## rewrite 指令
<!-- 原课件页码：17 -->

```agda
||-cong₂ : ∀ {b1 b2 b2’} →
           b2 ≡ b2' → b1 || b2 ≡ b1 || b2'
||-cong₂ p rewrite p = refl
```

rewrite p：允许使用由 p 证明的更复杂的等式

## 其他示例
<!-- 原课件页码：18 -->

多态定理

```agda
ite-same : ∀{ℓ}{A : Set ℓ} →
           ∀(b : 𝔹) (x : A) →
           (if b then x else x) ≡ x
ite-same tt x = refl
ite-same ff x = refl
```

```agda
𝔹-contra : ff ≡ tt → ∀{ℓ} {P : Set ℓ} → P
𝔹-contra ()
```

## 作业
<!-- 原课件页码：19 -->

17.1. 定义一个数据类型 day，它类似于 B 数据类型，但为星期中的每一天各有一个构造子。

17.2. 使用上一题中的 day 数据类型，定义一个类型为 day → day 的函数 nextday，给定一周中的某一天，它将返回一周中的下一天。

17.3. 给出下列公式的证明：

```agda
ite-arg : ∀{ℓ ℓ'}{A : Set ℓ}{B : Set ℓ'}→
          (f : A → B)(b : 𝔹)(x y : A) →
   (f (if b then x else y)) ≡ (if b then f x else f y)
```

# 第 18 章 Agda 中的自然数

> 原课件：`ch18_agda_nat.pdf`（共 23 页）｜授课日期：2026年11月18日｜原作者：胡振江、张伟

## 皮亚诺自然数
<!-- 原课件页码：2 -->

```agda
data ℕ : Set where
   zero : ℕ
   suc : ℕ → ℕ
0 = zero
1= suc zero
2 = suc (suc zero)
3= suc (suc (suc zero))
```

```agda
...
```

## 自然数上的一些运算
<!-- 原课件页码：3 -->

```agda
_+_ : ℕ → ℕ → ℕ
zero + n = n
suc m + n = suc (m + n)
_*_ : ℕ → ℕ → ℕ
zero * n = zero
suc m * n = n + (m * n)
pred : ℕ → ℕ
pred 0 = 0
pred (suc n) = n
```

## 关于加法的两个简单定理
<!-- 原课件页码：4 -->

```agda
0+ : ∀ (x : ℕ) → 0 + x ≡ x
0+ x = refl
```

```agda
+0 : ∀ (x : ℕ) → x + 0 ≡ x
+0 zero = refl
+0 (suc x) rewrite +0 x = refl
```

## 结合律与使用 hole
<!-- 原课件页码：5–7 -->

加法的结合律

```agda
+assoc : ∀ (x y z : ℕ) → x + (y + z) ≡ (x + y) + z
+assoc zero y z = refl
+assoc (suc x) y z rewrite +assoc x y z = refl
```

如何通过“hole”来交互式地开发以上的证明？

步骤1: 通过？引入hole

```agda
+assoc zero y z = ？
```

```agda
Ctrl+cCtrl+l
```

```agda
+assoc zero y z = {! 0!}
```

步骤2: Ctrl+cCtrl+, 观察正规化后的goal和 context

Goal：y+z $\equiv$ y+z

```agda
--------------------------------------------
```

z: N y: N

步骤3：输入解决方法，Ctrl+c Ctrl+r 进行检查（有时可自动推导出解决方法）

```agda
+assoc zero y z = refl
```

练习：证明 +assoc 的第二种情形。

## 加法的交换律与辅助引理
<!-- 原课件页码：8–12 -->

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y = ?
+comm (suc x) y = ?
```

加载文件（Ctrl+c Ctrl+l）

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y = { }0
+comm (suc x) y = { }1
```

```agda
---------------------------------------------------------
```

```text
?0 : zero + y ≡y + zero
?1 : suc x + y ≡y + suc x
```

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y = { }0
```

观察 hole（Ctrl+c Ctrl+,）

Goal：y $\equiv$ y+0

```agda
--------------------------------------------------
```

y: N

因此，

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y rewrite +0 y = refl
```

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y rewrite +0 y = refl
+comm (suc x) y = { }0
```

目标：suc (x + y) $\equiv$ y + suc x

y: N x: N

我们可以利用归纳假设 x + y $\equiv$ y + x 来重写上面的goal

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y rewrite +0 y = refl
+comm (suc x) y rewrite +comm x y = { }0
```

目标：suc (y + x) $\equiv$ y + suc x

证明辅助引理： suc (y + x) $\equiv$ y + suc x？

```text
+suc : ∀(x y : N) →x + (suc y) ≡suc (x + y)
+suc zero y = refl
+suc (suc x) y rewrite +suc x y = refl
```

使用辅助引理

```text
+comm : ∀(x y : N) →x + y ≡y + x
+comm zero y rewrite +0 y = refl
+comm (suc x) y rewrite +suc y x | +comm x y = refl
```

## 乘法的分配律与归纳变量的选择
<!-- 原课件页码：13–15 -->

```text
*distribr : ∀(x y z : N) →(x + y) * z ≡x * z + y * z
*distribr x y z = {  }0
```

选择递归变量 Ctrl+cCtrl+l

```text
*distribr : ∀(x y z : N) →(x + y) * z ≡x * z + y * z
*distribr zero y z = {  }0
*distribr (suc x) y z = {  }1
```

选择递归变量 Ctrl+cCtrl+, y \* z $\equiv$ y \* z

```agda
Ctrl+cCtrl+r
*distribr zero y z = refl
*distribr (suc x) y z = {  }1
*distribr (suc x) y z = {  }0
```

观察goal和context Ctrl+cCtrl+, z + (x + y) \* z $\equiv$ z + x \* z + y \* z 即：z + ((x + y) \* z) $\equiv$ (z + x \* z) + y \* z

```text
*distribr : ∀(x y z : N) →(x + y) * z ≡x * z + y * z
*distribr zero y z = refl
*distribr (suc x) y z rewrite *distribr x y z = +assoc z (x * z)  (y * z)
```

## 算术比较
<!-- 原课件页码：16–17 -->

```agda
_<_ : ℕ → ℕ → 𝔹
0 < 0 = ff
0 < (suc y) = tt
(suc x) < (suc y) = x < y
(suc x) < 0 = ff
_=ℕ_ : ℕ → ℕ → 𝔹
0 =ℕ 0 = tt
suc x =ℕ suc y = x =ℕ y
_=ℕ_ = ff
_≤_ : ℕ → ℕ → 𝔹
x ≤ y = (x < y) || x =ℕ y
_>_ : ℕ → ℕ → 𝔹
a > b = b < a
_≥_ : ℕ → ℕ → 𝔹
a ≥ b = b ≤ a
```

自然数不可能小于0

```agda
<-0 : ∀ (x : ℕ) → x < 0 ≡ ff
<-0 0 = refl
<-0 (suc y) = refl
```

传递性

```agda
<-trans : ∀ {x y z : ℕ} → x < y ≡ tt → y < z ≡ tt → x < z ≡ tt
<-trans {x} {0} p1 p2 rewrite <-0 x = 𝔹-contra p1
<-trans {0} {suc y} {0} p1 ()
<-trans {0} {suc y} {suc z} p1 p2 = refl
<-trans {suc x} {suc y} {0} p1 ()
<-trans {suc x} {suc y} {suc z} p1 p2 = <-trans {x} {y} {z} p1 p2
```

```agda
𝔹-contra : ff ≡ tt → ∀{ℓ} {P : Set ℓ} → P
```

## 带点变量
<!-- 原课件页码：18–19 -->

&lt;-trans: $\forall$ {x y z: N} →

```agda
x<y≡ tt→y< z≡tt→ x<z≡ tt
<-trans p q = {  }0
```

观察goal和context Ctrl+cCtrl+, Goal: .x &lt; .z $\equiv$ tt

```agda
-------------------------------------------------
```

```text
p : .x < .y ≡tt
q : .y < .z ≡tt
.z : N
.y : N
.x : N
```

&lt;-trans{x}{y}{z} p q = { }0

观察goal和context Ctrl+cCtrl+, Goal: x &lt; z $\equiv$ tt

```text
p : x < y ≡tt
q : y < z ≡tt
z : N
y : N
x : N
```

## 相等性测试
<!-- 原课件页码：20–21 -->

类型为 A → A → B 的函数 f 称为相等测试，当且仅当 f x y 返回 tt 时 x $\equiv$ y 可证。

如何证明 $\_\,=\,\mathbb{N}\,\_$是一个相等测试。

```agda
_=ℕ_ : ℕ → ℕ → 𝔹
0 =ℕ 0 = tt
suc x =ℕ suc y = x =ℕ y
_=ℕ_ = ff
```

```agda
=ℕ-to-≡ : ∀ {x y : ℕ} → x =ℕ y ≡ tt → x ≡ y
=ℕ-to-≡ {0} {0} u = refl
=ℕ-to-≡ {suc x} {0} ()
=ℕ-to-≡ {0} {suc y} ()
=ℕ-to-≡ {suc x} {suc y} u rewrite =ℕ-to-≡ {x} {y} u = refl
```

```agda
=ℕ-from-≡ : ∀ {x y : ℕ} → x ≡ y → x =ℕ y ≡ tt
=ℕ-from-≡ {x} refl = =ℕ-refl x
=ℕ-refl : ∀ (x : ℕ) → (x =ℕ x) ≡ tt
=ℕ-refl 0 = refl
=ℕ-refl (suc x) = =ℕ-refl x
```

## 互递归定义
<!-- 原课件页码：22 -->

相互递归的函数定义

```agda
is-even : ℕ → 𝔹
is-odd : ℕ → 𝔹
is-even zero = tt
is-even (suc x) = is-odd x
is-odd zero = ff
is-odd (suc x) = is-even x
```

相互递归的证明

```agda
even~odd : ∀ (x : ℕ) → is-even x ≡ ~ is-odd x
odd~even : ∀ (x : ℕ) → is-odd x ≡ ~ is-even x
even~odd zero = refl
even~odd (suc x) = odd~even x
odd~even zero = refl
odd~even (suc x) = even~odd x
```

## 作业
<!-- 原课件页码：23 -->

18.1. 证明 _\*_ 满足交换性和结合律。

$\forall$ {x y: N} → x \* y $\equiv$ y \* x

$\forall$ {x y z: N} → x \* (y \* z) $\equiv$ (x \* y) \* z

18.2. 证明下面的性质。

```agda
∀ (n : ℕ) → n < n ≡ ff
∀ {x y : ℕ} → x < y ≡ tt → y < x ≡ ff
∀ (n m : ℕ) → n < m ≡ tt || n =ℕ m || m < n ≡ tt
```

# 第 19 章 Agda 中的列表

> 原课件：`ch19_agda_list.pdf`（共 8 页）｜授课日期：2026年11月18日｜原作者：胡振江、张伟

## 列表数据类型与类型参数
<!-- 原课件页码：2 -->

```agda
data 𝕃 {ℓ} (A : Set ℓ) : Set ℓ where
   [] : 𝕃 A
   _::_ : (x : A) (xs : 𝕃 A) → 𝕃 A
```

```agda
[]
1::2 ::3::[]
tt::tt::ff::ff::[]
```

## 列表上的基本操作
<!-- 原课件页码：3–4 -->

```agda
[_] : ∀ {ℓ} {A : Set ℓ} → A → 𝕃 A
[ x ] = x :: []
is-empty : ∀{ℓ}{A : Set ℓ} → 𝕃 A → 𝔹
is-empty [] = tt
is-empty (_ :: _) = ff
head : ∀{ℓ}{A : Set ℓ} → (l : 𝕃 A) → is-empty l ≡ ff → A
head [] ()
head (x :: xs) _ = x
head2 : ∀{ℓ}{A : Set ℓ} → (l : 𝕃 A) → maybe A
head2 [] = nothing
head2 (a :: _) = just a
```

```agda
length : ∀{ℓ}{A : Set ℓ} → 𝕃 A → ℕ
length [] = 0
length (x :: xs) = suc (length xs)
_++_ : ∀ {ℓ} {A : Set ℓ} → 𝕃 A → 𝕃 A → 𝕃 A
[] ++ ys = ys
(x :: xs) ++ ys = x :: (xs ++ ys)
map : ∀ {ℓ ℓ'} {A : Set ℓ} {B : Set ℓ'}→ (A → B) → 𝕃 A → 𝕃 B
map f [] = []
map f (x :: xs) = f x :: map f xs
filter : ∀{ℓ}{A : Set ℓ} → (A → 𝔹) → 𝕃 A → 𝕃 A
filter p [] = []
filter p (x :: xs) = let r = filter p xs in
                     if p x then x :: r else r
foldr : ∀{ℓ ℓ'}{A : Set ℓ}{B : Set ℓ'}→ (A → B → B) → B → 𝕃 A → B
foldr f b [] = b
foldr f b (a :: as) = f a (foldr f b as)
```

## 关于列表操作的推理
<!-- 原课件页码：5 -->

```agda
length-++ : ∀{ℓ}{A : Set ℓ}(l1 l2 : 𝕃 A) →
             length (l1 ++ l2) ≡ (length l1) + (length l2)
length-++ [] l2 = refl
length-++ (h :: t) l2 rewrite length-++ t l2 = refl
```

```agda
map-append : ∀ {ℓ ℓ'} {A : Set ℓ} {B : Set ℓ'}→
             (f : A → B) (l1 l2 : 𝕃 A) →
             map f (l1 ++ l2) ≡ (map f l1) ++ (map f l2)
map-append f [] l2 = refl
map-append f (x :: xs) l2 rewrite map-append f xs l2 = refl
```

## 过滤后列表的长度，以及 with 构造
<!-- 原课件页码：6 -->

```agda
length-filter : ∀{ℓ}{A : Set ℓ}(p : A → 𝔹)(l : 𝕃 A) →
                 length (filter p l) ≤ length l ≡ tt
length-filter p [] = refl
length-filter p (x :: l) with p x
…| tt = length-filter p l
…| ff = ≤-trans{length (filter p l)}
          (length-filter p l)
          (≤-suc (length l))
```

```agda
postulate
   ≤-trans : ∀ {x y z : ℕ} →
             x ≤ y ≡ tt → y ≤ z ≡ tt → x ≤ z ≡ tt
   ≤-suc : (x : ℕ) → x ≤ suc x ≡ tt
```

## filter 是幂等的
<!-- 原课件页码：7 -->

```agda
filter-idem : ∀{ℓ}{A : Set ℓ}(p : A → 𝔹)(l : 𝕃 A) →
              (filter p (filter p l)) ≡ (filter p l)
filter-idem p [] = refl
filter-idem p (x :: l) with keep (p x)
filter-idem p (x :: l) | tt , p’
       rewrite p' | p' | filter-idem p l = refl
filter-idem p (x :: l) | ff , p’
       rewrite p' = filter-idem p l
```

```agda
keep: ∀{ℓ}{A:Set ℓ}→(x:A)→Σ A (λy→ x≡ y)
keep x =(x,refl)
```

## 作业
<!-- 原课件页码：8 -->

19.1. 定义一个多态函数 takeWhile，它接受类型 A 上的谓词（即类型为 A → B 的函数）和一个 A 的列表，并返回该列表中满足谓词的最长前缀。

19.2. 定义一个函数 repeat，它接受一个数 n 和一个元素 a，并构造一个长度为 n、所有元素均为 a 的列表。19.3. 证明：若值 a 满足谓词 p，则 takeWhile p (repeat n a) 等于 repeat n a，其中 takeWhile 是你在上一题中定义的函数。

# 第 20 章 内部验证

> 原课件：`ch20_internal.pdf`（共 18 页）｜授课日期：2026年11月25日｜原作者：胡振江、张伟

## 外部证明与内部证明
<!-- 原课件页码：2 -->

- 外部验证：证明独立于程序之外。
  - 代数性质通常在外部证明
- 内部验证：编写具有更强语义表达能力的类型的函数。
  - 可用于数据类型的基本不变量
  - 更易于应用于复杂程序
  - 更难阅读

## 向量数据类型
<!-- 原课件页码：3 -->

```agda
data 𝕍 {ℓ} (A : Set ℓ) : ℕ → Set ℓ where
   [] : 𝕍 A 0
   _::_ : {n : ℕ} → A → 𝕍 A n → 𝕍  A (suc n)
```

```agda
test-vector : 𝕍 𝔹 4
test-vector = ff :: tt :: ff :: ff :: []
test-vector2 : 𝕃 (𝕍 𝔹 2)
test-vector2 = (ff :: tt :: []) ::
               (tt :: ff :: []) ::
               (tt :: ff :: []) :: []
test-vector3 : 𝕍 (𝕍 𝔹 3) 2
test-vector3 = (tt :: tt :: tt :: []) ::
               (ff :: ff :: ff :: []) :: []
```

## 向量上的函数
<!-- 原课件页码：4–5 -->

```agda
_++𝕍_ : ∀ {ℓ} {A : Set ℓ}{n m : ℕ} →
        𝕍  A n → 𝕍 A m → 𝕍 A (n + m)
[] ++𝕍 ys = ys
(x :: xs) ++𝕍 ys = x :: xs ++𝕍 ys
head𝕍 : ∀ {ℓ} {A : Set ℓ}{n : ℕ} → 𝕍 A (suc n) → A
head𝕍 (x :: _) = x
tail𝕍 : ∀ {ℓ} {A : Set ℓ}{n : ℕ} → 𝕍 A n → 𝕍 A (pred n)
tail𝕍 [] = []
tail𝕍 (_ :: xs) = xs
map𝕍 : ∀ {ℓ ℓ'} {A : Set ℓ} {B : Set ℓ'}{n : ℕ} →
       (A → B) → 𝕍  A n → 𝕍 B n
map𝕍 f [] = []
map𝕍 f (x :: xs) = f x :: map𝕍 f xs
```

```agda
concat𝕍 : ∀{ℓ}{A : Set ℓ}{n m : ℕ} →
          𝕍 (𝕍 A n) m → 𝕍 A (m * n)
concat𝕍 [] = []
concat𝕍 (x :: xs) = x ++𝕍 (concat𝕍 xs)
nth𝕍 : ∀ {ℓ} {A : Set ℓ}{m : ℕ} →
       (n : ℕ) → n < m ≡ tt → 𝕍 A m → A
nth𝕍 0 _ (x :: _) = x
nth𝕍 (suc n) p (_ :: xs) = nth𝕍 n p xs
nth𝕍 (suc n) () []
nth𝕍 0 () []
repeat𝕍 : ∀ {ℓ} {A : Set ℓ} → (a : A)(n : ℕ) → 𝕍 A n
repeat𝕍 a 0 = []
repeat𝕍 a (suc n) = a :: (repeat𝕍 a n)
```

## 二叉搜索树
<!-- 原课件页码：6 -->

![原课件图或复杂公式](assets/ch20_fig_0000.png)

## 关系
<!-- 原课件页码：7 -->

```agda
module relations {ℓ ℓ' : level}{A : Set ℓ}
                 (_≥A_ : A → A → Set ℓ') where
reflexive : Set (ℓ ⊔ ℓ')
reflexive = ∀ {a : A} → a ≥A a
transitive : Set (ℓ ⊔ ℓ')
transitive = ∀ {a b c : A} → a ≥A b → b ≥A c → a ≥A c
```

## 布尔关系
<!-- 原课件页码：8 -->

```agda
module bool-relations {ℓ : level}{A : Set ℓ} (_≤A_ : A → A → 𝔹) where
open import relations (λ a a' → a' ≤A a ≡ tt) public using
    (reflexive ; transitive)
total : Set ℓ
total = ∀ {a b : A} → a ≤A b ≡ ff → b ≤A a ≡ tt
total-reflexive : total → reflexive
total-reflexive tot {a} with keep (a ≤A a)
total-reflexive tot {a} | tt , p = p
total-reflexive tot {a} | ff , p = tot p
_iso𝔹_ : A → A → 𝔹
d iso𝔹 d' = d ≤A d' && d' ≤A d
iso𝔹-intro : ∀{x y : A} → x ≤A y ≡ tt → y ≤A x ≡ tt → x iso𝔹 y ≡ tt
iso𝔹-intro p1 p2 rewrite p1 | p2 = refl
```

## 二叉搜索树
<!-- 原课件页码：9 -->

```agda
open import bool-relations using (transitive ; total)
module bst (A : Set)
           (_≤A_ : A → A → 𝔹)
           (≤A-trans : transitive _≤A_)
           (≤A-total : total _≤A_) where
data bst : A → A → Set where
  bst-leaf : ∀ {l u : A} → l ≤A u ≡ tt → bst l u
  bst-node : ∀ {l l' u' u : A}(d : A) →
             bst l' d → bst d u' →
             l ≤A l' ≡ tt → u' ≤A u ≡ tt →
             bst l u
```

## 在二叉搜索树中查找元素
<!-- 原课件页码：10 -->

```agda
bst-search : ∀{l u : A}(d : A) →
               bst l u → maybe (Σ A (λ d' → d iso𝔹 d' ≡ tt))
bst-search d (bst-leaf _) = nothing
bst-search d (bst-node d' L R _ _) with keep (d ≤A d')
bst-search d (bst-node d' L R _ _) | tt , p1 with keep (d' ≤A d)
bst-search d (bst-node d' L R _ _)
    | tt , p1 | tt , p2 = just (d' , iso𝔹-intro p1 p2)
bst-search d (bst-node d' L R _ _)
    | tt , p1 | ff , p2 = bst-search d L
bst-search d (bst-node d' L R _ _)
    | ff , p1 = bst-search d R
```

## Sigma 类型
<!-- 原课件页码：11 -->

$\Sigma$ 类型是通常的笛卡尔积类型 A × B 的推广，通常称为依赖和类型。

```agda
data Σ {ℓ ℓ'} (A : Set ℓ) (B : A → Set ℓ'): Set (ℓ ⊔ ℓ') where
    _,_ : (a : A) → (b : B a) → Σ A B
_×_ : ∀ {ℓ ℓ'} (A : Set ℓ) (B : Set ℓ') → Set (ℓ⊔  ℓ')
A × B = Σ A (λ x → B)
```

## Sigma 类型：非零自然数
<!-- 原课件页码：12 -->

```agda
ℕ⁺ : Set
ℕ⁺ = Σ ℕ (λ n → iszero n ≡ ff)
suc⁺ : ℕ⁺ → ℕ⁺
suc⁺ (x , p) = (suc x , refl)
_+⁺_ : ℕ⁺ → ℕ⁺ → ℕ⁺
(x , p) +⁺ (y , q) = x + y , iszerosum2 x y p
_*⁺_ : ℕ⁺ → ℕ⁺ → ℕ⁺
(x , p) *⁺ (y , q) = (x * y , iszeromult x y p q)
```

## 向 BST 中插入元素
<!-- 原课件页码：13 -->

规约：bst-insert: $\forall${lu: A}(d: A) → bst l u → bst (min d l) (max d u)

```agda
min : A → A → A
min = λ x y → if x ≤A y then x else y
max : A → A → A
max = λ x y → if x ≤A y then y else x
```

## 关于 min/max 的一些性质
<!-- 原课件页码：14 -->

![原课件图或复杂公式](assets/ch20_fig_0001.png)

## 两个用于改变边界的辅助函数
<!-- 原课件页码：15 -->

![原课件图或复杂公式](assets/ch20_fig_0002.png)

## 最终实现
<!-- 原课件页码：16 -->

```agda
bst-insert : ∀{l u : A}
               (d : A) → bst l u → bst (min d l) (max d u)
bst-insert d (bst-leaf p) =
    bst-node d (bst-leaf ≤A-refl) (bst-leaf ≤A-refl)
             min-≤1 max-≤1
bst-insert d (bst-node d' L R p1 p2) with keep (d ≤A d')
bst-insert d (bst-node d' L R p1 p2) | tt , p with bst-insert d L
bst-insert d (bst-node d' L R p1 p2) | tt , p | L' rewrite p =
    bst-node d’ L’ (bst-inc-ub R (≤A-trans max-≤2 p2))
             (min2-mono p1) ≤A-refl
bst-insert d (bst-node d' L R p1 p2) | ff , p with bst-insert d R
bst-insert d (bst-node d' L R p1 p2) | ff , p | R' rewrite p =
    bst-node d' (bst-dec-lb L p1) R’
              min-≤2 (max2-mono p2)
```

## 作业
<!-- 原课件页码：17–18 -->

20.1. 以嵌套方式使用向量类型 V，填写下面的洞，定义一个自然数矩阵的类型，其中该类型列出矩阵的维数：_by_matrix: N → N → Set n by m matrix =?

20.2. 使用你在上一题中提出的定义，定义以下矩阵上的基本操作。当然，你应当先确定这些操作的类型，然后为它们编写代码（可能使用辅助函数）。(a) zero-matrix，它接收所需的维度，并生成一个具有这些维度的矩阵，其中矩阵中的每个值都是零。（问题还没结束，下页继续）

(b) matrix-elt，它接收一个 n 乘 m 的矩阵以及处于这些边界内的行索引和列索引，并返回存储在该位置的元素。(c) diagonal-matrix，它接收一个元素 d 和一个维度 n，并返回一个 n 乘 n 的矩阵，该矩阵除对角线上的 d 之外处处为零。用它定义一个函数 identity-matrix，返回对角线为 1 的对角矩阵。(d) transpose，它通过交换行和列，将一个 n 乘 m 的矩阵变为一个 m 乘 n 的矩阵。(e) _._，两个向量的点积。

# 第 21 章 等式理论

> 原课件：`ch21_equality.pdf`（共 10 页）｜授课日期：2026年11月25日｜原作者：胡振江、张伟

## 等式理论
<!-- 原课件页码：2–3 -->

```agda
infix 4 _≡_
data _≡_ {A : Set} (x : A) : A → Set where
   refl : x ≡ x
```

```agda
sym : ∀ {A : Set} {x y : A}
   → x ≡ y
     -----
   → y ≡ x
sym refl = refl
```

```agda
trans : ∀ {A : Set} {x y z : A}
   → x ≡ y
   → y ≡ z
    ------
   → x ≡ z
```

```agda
cong : ∀ {A B : Set} (f : A → B) {x y : A}
   → x ≡ y
     ---------
   → f x ≡ f y
```

```agda
cong-app : ∀ {A B : Set} {f g : A → B}
   → f ≡ g
     ---------------------
   → ∀ (x : A) → f x ≡ g x
```

```agda
subst : ∀ {A : Set} {x y : A} (P : A → Set)
   → x ≡ y
     ---------
   → P x → P y
```

## 等式推理
<!-- 原课件页码：4–7 -->

```agda
infix 1 begin_
Infixr 2 _≡⟨⟩_ _≡⟨_⟩_
infix 3 _∎
```

```agda
begin_ : ∀ {x y : A}
   → x ≡ y
     -----
   → x ≡ y
begin x≡y = x≡y
```

推理开始

```agda
_≡⟨⟩_ : ∀ (x : A) {y : A}
   → x ≡ y
     -----
   → x ≡ y
x ≡⟨⟩ x≡y = x≡y
```

从x新开始 经过等式变换

```agda
_≡⟨_⟩_ : ∀ (x : A) {y z : A}
   → x ≡ y
   → y ≡ z
     -----
   → x ≡ z
x ≡⟨ x≡y ⟩ y≡z = trans x≡y y≡z
```

从x开始经过 等式传递变换

```agda
_∎ : ∀ (x : A)
     -----
   → x ≡ x
x ∎ = refl
```

证明结束

```agda
trans′ : ∀ {A : Set} {x y z : A}
   → x ≡ y
   → y ≡ z
     -----
   → x ≡ z
trans′ {A} {x} {y} {z} x≡y y≡z =
  begin
    x
  ≡⟨ x≡y ⟩
    y
  ≡⟨ y≡z ⟩
    z
  ∎
```

## 自然数上的证明例
<!-- 原课件页码：8–9 -->

```agda
data ℕ : Set where
   zero : ℕ
   suc : ℕ → ℕ
_+_ : ℕ → ℕ → ℕ
zero + n = n
(suc m) + n = suc (m + n)
postulate
   +-identity : ∀ (m : ℕ) → m + zero ≡ m
   +-suc : ∀ (m n : ℕ) → m + suc n ≡ suc (m + n)
```

如何通过等式变换证明加法的交换性？

```agda
+-comm : ∀ (m n : ℕ) → m + n ≡ n + m
```

```agda
+-comm m zero =
 begin
   m + zero
 ≡⟨ +-identity m ⟩
   m
 ≡⟨⟩
   zero + m
 ∎
+-comm m (suc n) =
 begin
   m + suc n
 ≡⟨ +-suc m n ⟩
   suc (m + n)
 ≡⟨ cong suc (+-comm m n) ⟩
   suc (n + m)
 ≡⟨⟩
  suc n + m
 ∎
```

## 作业
<!-- 原课件页码：10 -->

21-1. 利用等式推理证明下面两个性质：

```agda
+-identity : ∀ (m : ℕ) → m + zero ≡ m
+-suc : ∀ (m n : ℕ) → m + suc n ≡ suc (m + n)
```

# 第 22 章 Bird–Meertens 形式化（BMF）

> 原课件：`Ch22.pdf`（共 63 页）｜授课日期：2026年12月2日｜原作者：胡振江、张伟

## 贯穿示例：最大段和问题

#### 大纲
<!-- 原课件页码：2 -->

1 贯穿示例：最大段和问题

2 Bird–Meertens 形式化

#### 贯穿示例：最大段和问题
<!-- 原课件页码：3 -->

我们将通过演示如何开发一个正确的线性时间程序，来解释 BMF 的基本概念。

> **最大段和问题**
>
> 给定一个数字列表，求所有连续子列表之和的最大值。
>
> $$
> \begin{aligned}[- 1,\ 3,\ 3, - 4, - 1,\ 4,\ 2, - 1] &= \Rightarrow\ 7 \\ [- 1,\ 3,\ 1, - 4, - 1,\ 4,\ 2, - 1] &= \Rightarrow\ 6 \\ [- 1,\ 3,\ 1, - 4, - 1,\ 1,\ 2, - 1] &= \Rightarrow\ 4\end{aligned}
> $$

## Bird–Meertens 形式化

#### 引言
<!-- 原课件页码：5 -->

BMF 是一套供人们从规约推导程序的函数演算：包括用于定义函数的一系列概念与记号，以及用于操作函数的一组代数定律。

> **问题**
>
> 考虑如下简单恒等式：
>
> $$
> \begin{aligned}&(a_{1} \times a_{2} \times a_{3}) + (a_{2} \times a_{3}) + a_{3} + 1 \\ &= ((1 \times a_{1} + 1) \times a_{2} + 1) \times a_{3} + 1\end{aligned}
> $$
>
> 该等式以显而易见的方式推广到 n 个变量 a1 $,$ a2 $,...,$ a $n,$，我们将其称为 Horner 法则。
>
> 每一边各使用了多少个 $\times$？
>
> 我们能否把 $\times$ 推广为 $\otimes,$，把 + 推广为 $\oplus$？$\otimes$ 与 $\oplus$ 的本质约束是什么？你是否有合适的记号来简洁地表达 Horner 法则？

### 回顾：函数与列表

#### 回顾：函数
<!-- 原课件页码：10 -->

源类型为 $\alpha$、目标类型为 $\beta$ 的函数 f 记作 $f\ :\ \alpha \to \beta$。我们说 f 接受 $\alpha$ 中的参数并返回 $\beta.$ 中的结果。函数应用不加括号书写；因此 f a 表示 f (a)。函数应用的结合力强于任何其他运算，所以 f a $\otimes b$ 表示 (f a $) \otimes b.$。函数是柯里化的，且应用向左结合，因此 f a b 表示 (f a) b（有时写作 fa b）。

函数复合用居中的点 $(\cdot ).$ 表示。我们有 $(f \cdot g)\ x$ = f (g x)

两个函数 f 与 g 等价当且仅当

$$
\forall\ x.\ f\ x = g\ x
$$

> **练习**
>
> 说明下列等式表明函数复合满足结合律。$(f \cdot) \cdot (g \cdot$) = (($f \cdot g) \cdot)$

二元运算符记作 $\oplus, \otimes, \odot,$ 等。二元运算符可以分节。这意味着 $(\oplus ),$ (a $\oplus)$ 和 $(\oplus$ a) 都表示函数。其定义为：

$$
\begin{aligned}(\oplus)\ a\ b &= a \oplus b \\ (a \oplus)\ b &= a \oplus b \\ (\oplus b)\ a &= a \oplus b\end{aligned}
$$

> **练习**
>
> 若 $\oplus$ 的类型为 $\oplus :\ \alpha \times \beta \to \gamma,$，那么对于所有 $\alpha$ 中的 a 和 $\beta$ 中的 b，$(\oplus ),$ (a $\oplus)$ 与 $(\oplus b)$ 的类型分别是什么？

$\oplus :\ \alpha \times \alpha \to \alpha,$ 的单位元（若存在）记作 id $\oplus.$。因此，

$$
a \oplus \mathit{id}_{\oplus} = \mathit{id}_{\oplus} \oplus a = a
$$

常值函数 $K\ :\ \alpha \to \beta \to \alpha$ 由等式 K a b = a 定义。函数复合的单位元是什么？

> **练习**

#### 回顾：列表
<!-- 原课件页码：17 -->

列表是同一类型值的有限序列。我们用记号 $[\alpha]$ 描述元素类型为 $\alpha.$ 的列表类型。例：[1 $,$ 2 $,$ 1]: [Int] [[1]$,$ [1 $,$ 2]$,$ [1 $,$ 2 $,$ 1]]: [[Int]] [ ]: [$\alpha]$

#### 列表构造子
<!-- 原课件页码：18 -->

\[ ]: [$\alpha]$ 构造一个空列表。

$[.$]:$\alpha \to [\alpha]$ 将 $\alpha$ 的元素映射为单元素列表。

$$
[.]\ a = [a]
$$

列表上的基本运算符是连接（++）。

$$
[1] ++ [2] ++ [1] = [1,\ 2,\ 1]
$$

连接满足结合律：

$$
x ++ (y ++ z) = (x ++ y) ++ z
$$

#### 列表的代数视角
<!-- 原课件页码：19 -->

$([\ \alpha], ++,$ [ ]) 是一个幺半群。

$([\ \alpha], ++,$ [ ]) 是由 $\alpha$ 在赋值 $[.$] 下生成的自由幺半群：$\alpha \to [\alpha\ ].$ $([\ \alpha]^{+},$ ++ ) 是一个半群。

#### 列表函数：同态
<!-- 原课件页码：21 -->

以下列形式定义的函数 h 称为同态：

$$
\begin{aligned}h\ [] &= \mathit{id}_{\oplus} \\ h\ [a] &= f\ a \\ h\ (x ++ y) &= h\ x \oplus h\ y\end{aligned}
$$

它定义了从幺半群 $([\ \alpha], ++,$ [ ]) 到幺半群 $(\beta, \oplus :\ \beta \to \beta \to \beta,$ id $_{\oplus}\ :\ \beta\ ).$ 的映射

性质：h 由 f 和 $\oplus.$ 唯一确定

> **例：返回列表长度的函数。**
>
> $$
> \begin{aligned}\#\ [] &= 0 \\ \#\ [a] &= 1 \\ \#\ (x ++ y) &= \#\ x + \#\ y\end{aligned}
> $$
>
> 注意 (Int $, +,$ 0) 是一个幺半群。

#### 包与集合
<!-- 原课件页码：23 -->

包（bag）是忽略元素顺序的列表。包通过添加 ++ 满足交换律（以及结合律）的规则来构造：

$$
x ++ y = y ++ x
$$

集合是忽略元素重复的包。集合通过添加 ++ 满足幂等律（以及交换律和结合律）的规则来构造：

$$
x ++ x = x
$$

### 结构化递归计算模式

#### Map
<!-- 原课件页码：26 -->

运算符 $*$（读作 map）左侧接受一个函数，右侧接受一个列表。非形式地，我们有

$f * [$ a1 $,$ a2 $,...,$ a $n$] = [f a1 $,\ f$ a2 $,...,\ f$ an] 形式地，$(f *)$（有时也简写为 $f *)$）是一个同态：

$$
\begin{aligned}f * [] &= [] \\ f * [a] &= [f\ a] \\ f * (x ++ y) &= (f * x) ++ (f * y)\end{aligned}
$$

> **练习**
>
> 证明以下 map 分配律。
>
> $$
> (f \cdot g) * = (f *) \cdot (g *)
> $$

#### Reduce
<!-- 原课件页码：28 -->

运算符 $/$（读作 reduce）左侧接受一个结合二元运算符，右侧接受一个列表。非形式地，我们有

$\oplus/ [$ a1 $,$ a2 $,...,$ a $n$] = a1 $\oplus$ a2 $\oplus\cdot \cdot \cdot \oplus$ a $n$ 形式地，$\oplus/$ 是一个同态：

$$
\begin{aligned}\oplus/ [] &= \mathit{id}_{\oplus}\quad \{\, \text{if id}\, \oplus\, \text{exists} \,\} \\ \oplus/ [a] &= a \\ \oplus/ (x ++ y) &= (\oplus/ x) \oplus (\oplus/ y)\end{aligned}
$$

#### 例：
<!-- 原课件页码：29 -->

$$
\begin{aligned}&\mathit{max}\ :\ [\mathit{Int}] \to \mathit{Int} \\ &\mathit{max} = \uparrow/ \\ &\text{where}\ a\ \uparrow\ b = \text{if}\ a \le b\ \text{then}\ b\ \text{else}\ a\end{aligned}
$$

$$
\begin{aligned}&\mathit{head}\ :\ [\alpha]^{+} \to \alpha \\ &\mathit{head} = ⋖/ \\ &\text{where}\ a\ ⋖\ b = a\end{aligned}
$$

$$
\begin{aligned}&\mathit{last}\ :\ [\alpha]^{+} \to \alpha \\ &\mathit{last} = ⋗/ \\ &\text{where}\ a\ ⋗\ b = b\end{aligned}
$$

#### 提升
<!-- 原课件页码：30 -->

$f *$ 和 $\oplus/$ 可以表示为函数之间的恒等式。

$$
\begin{aligned}\mathrm{Empty}\ \mathrm{Rules} & \\ f\ *\cdot\ K\ [] &= K\ [] \\ \oplus/ \cdot K\ [] &= K\ \mathit{id}_{\oplus}\end{aligned}
$$

$$
\begin{aligned}\mathrm{One}-\mathrm{Point}\ \mathrm{Rules} & \\ f\ *\cdot\ [\cdot] &= [\cdot] \cdot f \\ \oplus/ \cdot [\cdot] &= \mathit{id}\end{aligned}
$$

$$
\begin{aligned}\mathrm{Join}\ \mathrm{Rules} & \\ f\ *\cdot ++/ &= ++/ \cdot (f *) * \\ \oplus/ \cdot ++/ &= \oplus/.\ (\oplus/) *\end{aligned}
$$

> **练习**
>
> 任何同态 h 都可以按以下形式定义：
>
> $$
> h = \oplus/ \cdot f *
> $$
>
> 其中 $\oplus$ 和 f 为某些函数。

#### 一个演算的例子
<!-- 原课件页码：32 -->

两个特定同态的复合是一个同态。

$$
\begin{aligned}&\quad \oplus/ \cdot f\ *\cdot ++/ \cdot g * \\ &= \{\, \text{map promotion} \,\} \\ &\quad \oplus/ \cdot ++/ \cdot f\ **\cdot\ g * \\ &= \{\, \text{reduce promotion} \,\} \\ &\quad \oplus/ \cdot (\oplus/)\ *\cdot\ f\ **\cdot\ g * \\ &= \{\, \text{map distribution} \,\} \\ &\quad \oplus/ \cdot (\oplus/ \cdot f\ *\cdot\ g) *\end{aligned}
$$

#### 有向归约
<!-- 原课件页码：34 -->

我们引入另外两种计算模式 $\mathrel{\to\mkern-21mu/}$（读作从左到右 reduce）和 $\mathrel{\leftarrow\mkern-17mu/}$（从右到左 reduce），它们与 $/.$ 密切相关。非形式地，我们有

$$
\begin{aligned}\oplus\mathrel{\to\mkern-21mu/}_{e}\ [a_{1},\ a_{2},...,\ a_{n}] &= ((\ e \oplus a_{1}) \oplus\cdot \cdot \cdot) \oplus a_{n} \\ \oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ [a_{1},\ a_{2},...,\ a_{n}] &= a_{1} \oplus (a_{2} \oplus\cdot \cdot \cdot \oplus (a_{n} \oplus e\ ))\end{aligned}
$$

形式地，我们可以用两个方程在列表上定义 $\oplus\mathrel{\to\mkern-21mu/}_{e}$。

$$
\begin{aligned}\oplus\mathrel{\to\mkern-21mu/}_{e}\ [] &= e \\ \oplus\mathrel{\to\mkern-21mu/}_{e}\ (x ++ [a\ ]) &= (\oplus\mathrel{\to\mkern-21mu/}_{e}\ x) \oplus a\end{aligned}
$$

练习：给出 $\oplus\mathrel{\leftarrow\mkern-17mu/}_{e}.$ 的形式定义

#### 无种子有向归约
<!-- 原课件页码：36 -->

$$
\begin{aligned}\oplus\mathrel{\to\mkern-21mu/} [a_{1},\ a_{2},...,\ a_{n}] &= ((\ a_{1} \oplus a_{2}) \oplus\cdot \cdot \cdot) \oplus a_{n} \\ \oplus\mathrel{\leftarrow\mkern-17mu/} [a_{1},\ a_{2},...,\ a_{n}] &= a_{1} \oplus (a_{2} \oplus\cdot \cdot \cdot \oplus (a_{n - 1} \oplus a_{n}\ ))\end{aligned}
$$

$$
\begin{aligned}\mathrm{Properties}\ : & \\ (\oplus\mathrel{\to\mkern-21mu/}) \cdot ([\ a] ++) &= \oplus\mathrel{\to\mkern-21mu/}_{a} \\ (\oplus\mathrel{\leftarrow\mkern-17mu/}) \cdot (++\ [a\ ]) &= \oplus\mathrel{\leftarrow\mkern-17mu/}_{a}\end{aligned}
$$

#### 左归约的一个使用示例
<!-- 原课件页码：39 -->

考虑 Horner 法则的右侧：(((1 $\times$ a1 + 1)$\times$ a2 + 1)$\times \cdot \cdot \cdot$ + 1)$\times$ a $n$ + 1 该表达式可以用左 reduce 来书写：

$$
\begin{aligned}&\odot\mathrel{\to\mkern-21mu/}_{1}\ [a_{1},\ a_{2},...,\ a_{n}] \\ &\text{where}\ a \odot b = (a \times b) + 1\end{aligned}
$$

> **练习**
>
> 给出 $\ominus$ 的定义，使得下述结论成立。
>
> $\ominus\mathrel{\to\mkern-21mu/} [$ a1 $,$ a2 $,...,$ a $n$] = (((a1 $\times$ a2+a2 $) \times$ a3+a3 $) \times\cdot \cdot \cdot +$ a $n -$1 $) \times$ a $n +$ a $n$

> **特别作业题**
>
> 假设 $f = \oplus\mathrel{\to\mkern-21mu/}_{e} = \otimes\mathrel{\leftarrow\mkern-17mu/}_{e}.$ 1 证明 f 是同态，即存在一个结合运算符 $\odot$ 使得
>
> $$
> f\ (x ++ y) = f\ x \odot f\ y.
> $$
>
> 2 用 Haskell 实现一个算法，从 $\oplus$ 和 $\otimes.$ 推导出 $\odot$

#### 累积
<!-- 原课件页码：41 -->

列表上的每一种有向归约形式都对应一种称为累积的计算形式。这些形式用运算符 $\mathrel{\to\mkern-21mu/\mkern-3mu/}$（读作左累积）和 $\mathrel{\leftarrow\mkern-16mu/\mkern-3mu/}$（读作右累积）表示，其非形式定义如下

$$
\begin{aligned}\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ [a_{1},\ a_{2},...,\ a_{n}] &= [e,\ e \oplus a_{1},...,\ ((\ e \oplus a_{1}) \oplus) \cdot \cdot \cdot \oplus a_{n}] \\ \oplus\mathrel{\leftarrow\mkern-16mu/\mkern-3mu/}_{e}\ [a_{1},\ a_{2},...,\ a_{n}] &= [a_{1} \oplus (a_{2} \oplus\cdot \cdot \cdot \oplus (a_{n} \oplus e\ )),...,\ a_{n} \oplus e,\ e]\end{aligned}
$$

形式上，我们可以用两个方程在列表上定义 $\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}$：

$$
\begin{aligned}\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ [] &= [e] \\ \oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ ([\ a] ++ x) &= [e] ++ (\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e \oplus a}\ x),\end{aligned}
$$

$$
\begin{aligned}\mathrm{or} & \\ \oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ [] &= [e] \\ \oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ (x ++ [a\ ]) &= (\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ x) ++ [b \oplus a] \\ \text{where}\ b &= \mathit{last}\ (\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ x).\end{aligned}
$$

#### 累积的效率
<!-- 原课件页码：43 -->

$\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}\ [$ a1 $,$ a2 $,...,$ a $_{n}\ ]:$ 可以用 $n -$ 1 次 $\oplus.$ 的计算求值

> **练习**
>
> 考虑计算前 n + 1 个阶乘数：[0!$,$ 1!$,...,\ n$!]。下面两个程序各需要多少次 $\times$ 的计算？1 $\times\mathrel{\to\mkern-21mu/\mkern-3mu/}$ 1[1 $,$ 2 $,...,\ n]$
>
> $$
> ^{2}\ \mathit{fact} * [0,\ 1,\ 2, \cdot \cdot \cdot,\ n]\ \text{where}\ \mathit{fact}\ n = \mathit{product}\ [1\ ..\ n\ ].
> $$

#### 归约与累积之间的关系
<!-- 原课件页码：44 -->

$$
\oplus\mathrel{\to\mkern-21mu/}_{e} = \mathit{last} \cdot \oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}
$$

$$
\begin{aligned}&\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e} = \otimes\mathrel{\to\mkern-21mu/}_{[ e ]} \\ &\text{where}\ x \otimes a = x ++ [\mathit{last}\ x \oplus a]\end{aligned}
$$

#### 段
<!-- 原课件页码：45 -->

若存在 u 和 v 使得下式成立，则称列表 y 是 x 的一个段

$$
x = u ++ y ++ v.
$$

若 u = []，则称 y 为初始段。若 v = []，则称 y 为末尾段。

例：

$$
\mathit{segs}\ [1,\ 2,\ 3] = [[],\ [1],\ [1,\ 2],\ [2],\ [1,\ 2,\ 3],\ [2,\ 3],\ [3]]
$$

练习：列表 [a1 $,$ a2 $,...,$ a $n$] 有多少个段？

#### inits
<!-- 原课件页码：47 -->

函数 inits 返回一个列表的所有初始段构成的列表，按列表长度递增的顺序排列。

inits [a1 $,$ a2 $,...,$ a $n$] = [[ ]$,\ [$ a1 $],\ [$ a1 $,$ a2 $],...,\ [$ a1 $,$ a2 $,...,$ a $_{n}\ ]]$

$$
\mathit{inits} = (++ \mathrel{\to\mkern-21mu/\mkern-3mu/}_{[]}) \cdot [\cdot] *
$$

#### tails
<!-- 原课件页码：49 -->

函数 tails 返回一个列表的所有末尾段构成的列表，按列表长度递减的顺序排列。

tails [a1 $,$ a2 $,...,$ a $n$] = [[a1 $,$ a2 $,...,$ a $_{n}],\ [$ a2 $,...,$ a $_{n}],...,\ [$ a $_{n}],$ [ ]]

$$
\mathit{tails} = (++ \mathrel{\leftarrow\mkern-16mu/\mkern-3mu/}_{[]}) \cdot [\cdot] *
$$

#### segs
<!-- 原课件页码：50 -->

$$
\mathit{segs} = ++/ \cdot \mathit{tails}\ *\cdot\ \mathit{inits}
$$

练习：给出 segs [1 $,$ 2] 的结果。

#### 累积引理
<!-- 原课件页码：51 -->

$$
\begin{aligned}&(\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}) = (\oplus\mathrel{\to\mkern-21mu/}_{e})\ *\cdot\ \mathit{inits} \\ &(\oplus\mathrel{\to\mkern-21mu/\mkern-3mu/}) = (\oplus\mathrel{\to\mkern-21mu/})\ *\cdot\ \mathit{inits}^{+}\end{aligned}
$$

累积引理在推导关于段的高效算法时经常使用。在长度为 n 的列表上，求值左端需要 O(n) 次涉及 $\oplus,$ 的计算，而右端需要 O(n²) 次计算。

### Horner 法则

#### 问题重述
<!-- 原课件页码：52 -->

考虑如下简单恒等式：(a1 $\times$ a2 $\times$ a3) + (a2 $\times$ a3) + a3 + 1 = ((1 $\times$ a1 + 1)$\times$ a2 + 1)$\times$ a3 + 1 该方程以显而易见的方式推广到 n 个变量 a1 $,$ a2 $,...,$ a2，我们将其称为 Horner 法则。

我们能否把 $\times$ 推广为 $\otimes,$，把 + 推广为 $\oplus$？$\otimes$ 与 $\oplus$ 的本质约束是什么？你是否有合适的记号来简洁地表达 Horner 法则？

#### Horner 法则
<!-- 原课件页码：53 -->

下述方程

$$
\oplus/ \cdot \otimes/ *\cdot\ \mathit{tails} = \odot\mathrel{\to\mkern-21mu/}_{e}
$$

其中

$$
\begin{aligned}&e = \mathit{id}_{\otimes} \\ &a \odot b = (a \otimes b) \oplus e\end{aligned}
$$

成立，前提是 $\otimes$ 对 $\oplus :$ 满足（反向）分配律

(a $\oplus b) \otimes c$ = (a $\otimes c) \oplus (b \otimes c)$ 对所有 a、b 和 c 成立。

> **作业 BMF 1-1**
>
> 证明 Horner 法则的正确性。
>
> $$
> \begin{aligned}&\mathrm{Show}\ \mathrm{that} \\ &(a \oplus b) \otimes c = (a \otimes c) \oplus (b \otimes c)\end{aligned}
> $$
>
> 等价于
>
> $$
> (\otimes c) \cdot \oplus/ = \oplus/ \cdot (\otimes c) *.
> $$
>
> 对所有非空列表成立。
>
> $$
> \begin{aligned}&\mathrm{Show}\ \mathrm{that} \\ &f = \oplus/ \cdot \otimes/ *\cdot\ \mathit{tails}\end{aligned}
> $$
>
> 满足方程
>
> $$
> \begin{aligned}f\ [] &= e \\ f\ (x ++ [a\ ]) &= f\ x \odot a\end{aligned}
> $$

#### Horner 法则的推广
<!-- 原课件页码：56 -->

推广 1：

$$
\oplus/ \cdot \otimes/ *\cdot\ \mathit{tails}^{+} = \odot\mathrel{\to\mkern-21mu/}
$$

其中

$$
a \odot b = (a \otimes b) \oplus b
$$

推广 2：

$$
\oplus/ \cdot (\otimes/ \cdot f *)\ *\cdot\ \mathit{tails} = \odot\mathrel{\to\mkern-21mu/}_{e}
$$

$$
\begin{aligned}&e = \mathit{id}_{\otimes} \\ &a \odot b = (a \otimes f\ b) \oplus e\end{aligned}
$$

### 应用

#### 最大段和（mss）问题
<!-- 原课件页码：57 -->

计算给定数列（元素可正、可负或为零）所有段的和的最大值。

$$
\mathit{mss}\ [3,\ 1, - 4,\ 1,\ 5, - 9,\ 2] = 6
$$

#### 直接解法
<!-- 原课件页码：59 -->

$$
\mathit{mss} = \uparrow/ \cdot +/ *\cdot\ \mathit{segs}
$$

> **练习**

为这一直接解法编写一个 Haskell 程序。

#### 利用 Horner 法则演算线性算法
<!-- 原课件页码：60 -->

$$
\begin{aligned}&\quad \mathit{mss} \\ &= \{\, \text{mss 的定义} \,\} \\ &\quad \uparrow/ \cdot +/ *\cdot\ \mathit{segs} \\ &= \{\, \text{segs 的定义} \,\} \\ &\quad \uparrow/ \cdot +/ *\cdot ++/ \cdot \mathit{tails}\ *\cdot\ \mathit{inits} \\ &= \{\, \text{map 与归约提升律} \,\} \\ &\quad \uparrow/ \cdot (\uparrow/ \cdot +/ *\cdot\ \mathit{tails})\ *\cdot\ \mathit{inits} \\ &= \{\, \text{Horner’s rule with a}\, \odot\, \text{b = (a+b)}\, \uparrow\, \text{0} \,\} \\ &\quad \uparrow/ \cdot \odot\mathrel{\to\mkern-21mu/}_{0}\ *\cdot\ \mathit{inits} \\ &= \{\, \text{累积引理} \,\} \\ &\quad \uparrow/ \cdot \odot\mathrel{\to\mkern-21mu/\mkern-3mu/}_{0}\end{aligned}
$$

#### Haskell 程序
<!-- 原课件页码：61 -->

> **作业 BMF 1-2**

用 Haskell 编写推导出的 mss 线性算法。

#### 段分解
<!-- 原课件页码：62 -->

在 mss 问题的推导中给出的计算步骤序列经常出现。其核心思想可以概括为一个一般定理。

> **定理（段分解）**
>
> 假设 S 和 T 由下式定义
>
> $$
> \begin{aligned}S &= \oplus/ \cdot f\ *\cdot\ \mathit{segs} \\ T &= \oplus/ \cdot f\ *\cdot\ \mathit{tails}\end{aligned}
> $$
>
> 若 T 可以表示为 $T = h \cdot \odot\mathrel{\to\mkern-21mu/}_{e},$ 的形式，则我们有
>
> $$
> S = \oplus/ \cdot h\ *\cdot\odot\mathrel{\to\mkern-21mu/\mkern-3mu/}_{e}
> $$

> **作业 BMF 1-3**

证明段分解定理。

# 第 23 章 序列理论概述（in Agda）

> 原课件：`Ch23_BMF_agda.pdf`（共 33 页）｜授课日期：2026年12月9日｜原作者：胡振江、张伟

## 序列理论（Theory of Lists）
<!-- 原课件页码：2 -->

- BMF（Bird–Meertens 形式化）

![原课件图或复杂公式](assets/ch23_fig_0000.png)

一组组合子

一组规则/定律

（列表上的高阶函数）

（性质）

![原课件图或复杂公式](assets/ch23_fig_0001.png)

计算式函数式编程（构造性函数式编程）

参考资料： Richard Bird, Lecture Notes on Constructive Functional Programming, Technical Monograph PRG-69, Oxford University, 1988.

## 复习
<!-- 原课件页码：3 -->

- 我们已经简单地讨论了在agda上的 – 自然数的定义和性质 – 布尔值的定义和性质 – 等式推理方法 – 简单的序列上的函数定义和推理

```agda
open import Data.Nat.Base as ℕ
         using (ℕ; zero; suc; _+_; _*_ ; _≤_ ; _>_ ; s≤s)
open import Data.Nat.Properties
         using (*-assoc)
open import Data.Bool.Base as Bool
         using (Bool; false; true; not; _∧_; _∨_; if_then_else_)
import Relation.Binary.PropositionalEquality as Eq
open Eq  using (_≡_; refl; trans; sym; cong; cong-app; subst)
open Eq.≡-Reasoning using (begin_; _≡⟨⟩_; step-≡; _∎)
```

## 函数
<!-- 原课件页码：4–8 -->

- 外延相等

```agda
postulate
   extensionality : ∀ {A B : Set} {f g : A → B}
   → (∀ (x : A) → f x ≡ g x)
     -----------------------
   → f ≡ g
```
- 恒等函数是函数合成的左单位元

![原课件图或复杂公式](assets/ch23_fig_0002.png)
- 恒等函数是函数合成的右单位元
- 函数合成是可结合的

![原课件图或复杂公式](assets/ch23_fig_0004.png)

练习：证明下面关于程序合成的性质。

![原课件图或复杂公式](assets/ch23_fig_0005.png)

![原课件图或复杂公式](assets/ch23_fig_0006.png)

## 序列List
<!-- 原课件页码：9 -->

![原课件图或复杂公式](assets/ch23_fig_0007.png)

## 序列上的函数定义
<!-- 原课件页码：10 -->

序列链接函数

![原课件图或复杂公式](assets/ch23_fig_0008.png)

## 序列上的函数定义及其性质
<!-- 原课件页码：11–12 -->

计算序列长度函数

![原课件图或复杂公式](assets/ch23_fig_0009.png)

序列反转函数

![原课件图或复杂公式](assets/ch23_fig_0010.png)

![原课件图或复杂公式](assets/ch23_fig_0011.png)

## 高阶函数map
<!-- 原课件页码：13–15 -->

定义

```agda
map : ∀ {A B : Set} → (A → B) → List A → List B
map f [] = []
map f (x ∷ xs) = f x ∷ map f xs
```

分配律

```agda
map-compose : ∀ {A B C : Set} → (f : A → B) → (g : B → C)
             → map g ∘ map f ≡ map (g ∘ f)
map-compose f g = extensionality (map-compose-p f g)
```

![原课件图或复杂公式](assets/ch23_fig_0012.png)

![原课件图或复杂公式](assets/ch23_fig_0013.png)

## 高阶函数：foldr, foldl
<!-- 原课件页码：16 -->

```agda
foldr : ∀ {A B : Set} → (A → B → B) → B → List A → B
foldr _⊗_ e [] = e
foldr _⊗_ e (x ∷ xs) = x ⊗ foldr _⊗_ e xs
foldl : ∀ {A B : Set} → (B → A → B) → B → List A → B
foldl _⊗_ e [] = e
foldl _⊗_ e (x ∷ xs) = foldl _⊗_ (e ⊗ x) xs
```

## 高阶函数：scanr, scanl
<!-- 原课件页码：17 -->

![原课件图或复杂公式](assets/ch23_fig_0014.png)

## Monoid（幺半群）代数结构
<!-- 原课件页码：18–19 -->

![原课件图或复杂公式](assets/ch23_fig_0015.png)

![原课件图或复杂公式](assets/ch23_fig_0016.png)

![原课件图或复杂公式](assets/ch23_fig_0017.png)

## Maximum Segment Sum 的问题描述
<!-- 原课件页码：20 -->

![原课件图或复杂公式](assets/ch23_fig_0018.png)

## 序列函数的性质证明例1
<!-- 原课件页码：21–23 -->

![原课件图或复杂公式](assets/ch23_fig_0019.png)

![原课件图或复杂公式](assets/ch23_fig_0020.png)

![原课件图或复杂公式](assets/ch23_fig_0021.png)

## 序列函数的性质证明例2
<!-- 原课件页码：24 -->

![原课件图或复杂公式](assets/ch23_fig_0022.png)

## Hom：Map/Reduce
<!-- 原课件页码：25 -->

```agda
reduce : ∀{A : Set} → (_⊕_ : A → A → A) → (e : A)
          → IsMonoid _⊕_ e → List A -> A
reduce _⊕_ e _ [] = e
reduce _⊕_ e p (x ∷ xs) = x ⊕ reduce _⊕_ e p xs
```

```agda
hom : ∀{A B : Set} (_⊕_ : B → B → B) (e : B)
       (p : IsMonoid _⊕_ e) → (A → B)
       → List A -> B
hom _⊕_ e p f = reduce _⊕_ e p ∘ map f
```

## 提升律
<!-- 原课件页码：26 -->

```agda
map-promotion :
   ∀{A B : Set} (f : A → B)
   → map f ∘ flatten ≡ flatten ∘ map (map f)
reduce-promotion :
   ∀{A : Set} (_⊕_ : A → A → A) (e : A)
       (p : IsMonoid _⊕_ e)
   → reduce _⊕_ e p ∘ flatten
       ≡ reduce _⊕_ e p ∘ map (reduce _⊕_ e p)
```

```agda
flatten : ∀{A : Set} → List (List A) → List A
flatten = foldr _++_ []
```

## 同态–同态融合
<!-- 原课件页码：27 -->

```agda
hom-hom : ∀{A B C : Set} (_⊕_ : C → C → C) (e : C)
   (p : IsMonoid _⊕_ e)(g : A → List B) (f : B → C)
   → hom _⊕_ e p f ∘ hom _++_ [] _ g
       ≡ hom _⊕_ e p (hom _⊕_ e p f ∘ g)
```

![原课件图或复杂公式](assets/ch23_fig_0023.png)

```agda
reduce_⊕_e _ = ⊕/
```

记号：

```agda
map f = f*
```

## 累积引理
<!-- 原课件页码：28 -->

```agda
acc-lemma : ∀{A : Set} (_⊕_ : A → A → A) (e : A)
   → scanl _⊕_ e ≡ map (foldl _⊕_ e) ∘ inits
```

O(n²) O(n)

![原课件图或复杂公式](assets/ch23_fig_0024.png)

## Horner 法则
<!-- 原课件页码：29 -->

```agda
R-Dist : ∀{A : Set} (_⊕_ : A → A → A)(_⊗_ : A → A → A) → Set
R-Dist {A} _⊕_ _⊗_ = ∀ (a b c : A)
    → (a ⊕ b) ⊗ c ≡ (a ⊗ c) ⊕ (b ⊗ c)
```

```agda
horner-rule : ∀{A : Set} (_⊕_ : A → A → A) (e-⊕ : A)
               (_⊗_ : A → A → A) (e-⊗ : A)
    → (p : IsMonoid _⊕_ e-⊕)
    → (q : IsMonoid _⊗_ e-⊗)
    → (rdist : R-Dist _⊕_ _⊗_)
     -----------------------------
    → reduce _⊕_ e-⊕ p ∘ map (reduce _⊗_ e-⊗ q) ∘ tails
       ≡ foldl (λ a b → (a ⊗ b) ⊕ e-⊗ ) e-⊗
```

![原课件图或复杂公式](assets/ch23_fig_0025.png)

## 高效mss的程序推导
<!-- 原课件页码：30 -->

![原课件图或复杂公式](assets/ch23_fig_0026.png)

## 作业
<!-- 原课件页码：31–33 -->

23-1.证明_++_满足结合律，而且[]是它的单位元。

++-assoc: $\forall$ {A: Set} (xs ys zs: List A) → (xs ++ ys) ++ zs $\equiv$ xs ++ (ys ++ zs)

++-identityˡ: $\forall$ {A: Set} (xs: List A) → [] ++ xs $\equiv$ xs

++-identityʳ：$\forall$ {A: Set} (xs: List A) → xs ++ [] $\equiv$ xs

23-2. 证明以下性质：foldr-++：$\forall$ {A: Set} (_$\otimes$_: A → A → A) (e: A) (xs ys: List A) → foldr _$\otimes$_ e (xs ++ ys) $\equiv$ foldr _$\otimes$_ (foldr _$\otimes$_ e ys) xs

23-3. 证明 reverse $\circ$ reverse = id，其中 reverse 的定义

如下。reverse：$\forall$ {A: Set} → List A → List A

```agda
reverse [] = []
reverse (x ∷xs)  =  reverse xs ++ (x ∷[])
```

23-4. 利用agda实现mss的程序推导。

# 第 24 章 同态

> 原课件：`Ch24.pdf`（共 65 页）｜授课日期：2026年12月16日｜原作者：胡振江、张伟

> **最长偶数段问题**
>
> 给定谓词 p 和序列 x。要求给出一个高效算法，计算 x 的某个最长段，使得该段的所有元素都满足 p。
>
> $$
> \mathit{lsp}\ \mathit{even}\ [3,\ 1,\ 4,\ 1,\ 5,\ 9,\ 2,\ 6,\ 5] = [2,\ 6]
> $$

#### 列表上的同态
<!-- 原课件页码：3 -->

从幺半群 $(\alpha, \oplus,$ id $\oplus)$ 到幺半群 $(\beta, \otimes,$ id $\otimes)$ 的同态是一个满足以下两个方程的函数 h：

$$
\begin{aligned}h\ \mathit{id}_{\oplus} &= \mathit{id}_{\otimes} \\ h\ (x \oplus y) &= h\ x \otimes h\ y\end{aligned}
$$

#### 非空列表上的同态
<!-- 原课件页码：4 -->

从半群 $(\alpha, \oplus)$ 到半群 $(\beta, \otimes)$ 的同态是一个满足以下方程的函数 h：

$$
h\ (x \oplus y) = h\ x \otimes h\ y
$$

#### Map：一个同态
<!-- 原课件页码：5 -->

$f * [$ a1 $,$ a2 $,...,$ a $n$] = [f a1 $,\ f$ a2 $,...,\ f$ an]

$$
\begin{aligned}f * [] &= [] \\ f * [a] &= [f\ a] \\ f * (x ++ y) &= (f * x) ++ (f * y)\end{aligned}
$$

#### Reduce：一个同态
<!-- 原课件页码：6 -->

$\oplus/ [$ a1 $,$ a2 $,...,$ a $n$] = a1 $\oplus$ a2 $\oplus\cdot \cdot \cdot \oplus$ a $n$

$$
\begin{aligned}\oplus/ [] &= \mathit{id}_{\oplus} \\ \oplus/ [a] &= a \\ \oplus/ (x ++ y) &= (\oplus/ x) \oplus (\oplus/ y)\end{aligned}
$$

> **引理（提升）**
>
> h 是从 $(\alpha, \oplus,$ id $\oplus)$ 到 $(\beta, \otimes,$ id $\otimes)$ 的同态，当且仅当以下条件成立。$h \cdot \oplus/ = \otimes/ \cdot h *$
>
> 证明概要。
>
> $\Leftarrow\ :$ 很简单。
>
> $\Rightarrow\ :$ 通过归纳法。

$$
\begin{aligned}\mathrm{So}\ \mathrm{we}\ \mathrm{have} & \\ f\ *\cdot ++/ &= ++/ \cdot f\ ** \\ \oplus/ \cdot ++/ &= \oplus/ \cdot (\oplus/) *\end{aligned}
$$

#### 同态的刻画
<!-- 原课件页码：11 -->

> **引理（单位元）**

$$
\mathit{id} = ++/ \cdot [\cdot] *
$$

> **引理**
>
> h 是列表幺半群的同态，当且仅当存在 f 和 $\oplus$ 使得 $h = \oplus/ \cdot f *$

#### 证明
<!-- 原课件页码：12 -->

$$
\begin{aligned}\Rightarrow\ : & \\ &\quad h \\ &= \{\, \text{id 的定义} \,\} \\ &\quad h \cdot \mathit{id} \\ &= \{\, \text{恒等引理} \,\} \\ &\quad h \cdot ++/ \cdot [\cdot] * \\ &= \{\, \text{h 是同态} \,\} \\ &\quad \oplus/ \cdot h\ *\cdot\ [\cdot] * \\ &= \{\, \text{map 分配律} \,\} \\ &\quad \oplus/ \cdot (h \cdot [\cdot ]) * \\ &= \{\, \text{h on singleton 的定义} \,\} \\ &\quad \oplus/ \cdot f *\end{aligned}
$$

#### 证明（续）
<!-- 原课件页码：13 -->

$\Leftarrow\ :$ 我们通过计算来论证 $h = \oplus/ \cdot f *$ 是同态

```agda
h · ++ /
={ given form for h }
⊕/ · f ∗· ++ /
={ map and reduce promotion }
⊕/ · (⊕/ · f ∗)∗
={ hypothesis }
⊕/ · h∗
```

#### 同态的例子
<!-- 原课件页码：15 -->

#：计算列表的长度。

$$
\# = +/ \cdot K_{1} *
$$

reverse：反转列表中元素的顺序。

$$
\mathit{reverse} = \widetilde{++}/ \cdot [\cdot] *
$$

$$
\mathrm{Here},\ x \widetilde{\oplus} y = y \oplus x.
$$

sort：将列表中的元素按升序重新排列。

$$
\mathit{sort} = \land\land/ \cdot [\cdot] *
$$

这里，$\land\land$（读作 merge）由以下方程定义：

$$
\begin{aligned}x \land\land [] &= x \\ [] \land\land y &= y \\ ([\ a] ++ x) \land\land ([\ b] ++ y) &= [a] ++ (x \land\land ([\ b] ++ y\ )),\ \text{if}\ a \le b \\ &= [b] ++ (([\ a] ++ x) \land\land y),\ \text{otherwise}\end{aligned}
$$

all p：若输入列表的每个元素都满足谓词 p，则返回 True。all $p = \land/ \cdot p *$ some p：若输入列表中至少有一个元素满足谓词 p，则返回 True。

$$
\mathit{some}\ p = \lor/ \cdot p *
$$

> **作业 BMF 2-1**
>
> 1 证明将非空列表拆分为其最后一个元素和其余部分的函数 split 是一个同态。
>
> $$
> \mathit{split}\ [1,\ 2,\ 3,\ 4] = ([1,\ 2,\ 3],\ 4)
> $$
>
> 2 令 init $= \pi$1 $\cdot$ split，其中 $\pi$1 (a $,\ b$) = a。证明 init 不是同态。

#### 全部应用于
<!-- 原课件页码：20 -->

运算符 o（读作 all applied to）接受一个函数序列和一个值，并返回将每个函数应用于该值所得的结果。

$[f,\ g,...,\ h]^{o}$ a = [f a $,\ g$ a $,...,\ h$ a] 形式上，我们有

$$
\begin{aligned}[]^{o}\ a &= [] \\ [f]^{o}\ a &= [f\ a] \\ (\mathit{fs} ++ \mathit{gs})^{o}\ a &= (\mathit{fs}^{o}\ a) ++ (\mathit{gs}^{o}\ a)\end{aligned}
$$

因此，(o a) 是一个同态。

练习：证明 $[\cdot$] = [id]o。

#### 条件表达式
<!-- 原课件页码：22 -->

条件记号

$$
h\ x = \text{if}\ p\ x\ \text{then}\ f\ x\ \text{else}\ g\ x
$$

将用 McCarthy 条件形式书写：

$$
h = (p \to f,\ g)
$$

条件形式的定律

$$
\begin{aligned}h \cdot (p \to f,\ g) &= (p \to h \cdot f,\ h \cdot g) \\ (p \to f,\ g) \cdot h &= (p \cdot h \to f \cdot h,\ g \cdot h) \\ (p \to f,\ f) &= f\end{aligned}
$$

（注：所有函数均假定为全函数。）

#### Filter
<!-- 原课件页码：25 -->

运算符 $\triangleleft$（读作 filter）接受一个谓词 p 和一个列表 x，并返回 x 的子列表，该子列表按顺序由 x 中所有满足 p 的元素组成。

$$
p\ \triangleleft = ++/ \cdot (p \to [\mathit{id}]^{o},\ []^{o}) *
$$

练习：证明 filter 满足 filter 提升性质：$(p\ \triangleleft) \cdot ++/$ = ++ $/ \cdot (p\ \triangleleft) *$

练习：证明 filter 满足 map-filter 交换性质：$(p\ \triangleleft) \cdot f * = f\ *\cdot\ (p \cdot f)\ \triangleleft$

#### 叉积
<!-- 原课件页码：27 -->

$X_{\oplus}$ 是一个二元运算符，接受两个列表 x 和 y，并返回一个列表，其值为对 x 中所有 a 和 y 中所有 b 形成的 a $\oplus b$。

\[a $,\ b]\ X_{\oplus}\ [c,\ d,\ e$] = [a $\oplus c,\ b \oplus c,$ a $\oplus d,\ b \oplus d,$ a $\oplus e,\ b \oplus e]$ 形式上，我们用三个方程定义 $X_{\oplus}$：

$$
\begin{aligned}\mathit{xX}_{\oplus}\ [] &= [] \\ \mathit{xX}_{\oplus}\ [a] &= (\oplus a) * x \\ \mathit{xX}_{\oplus}\ (y ++ z) &= (\mathit{xX}_{\oplus}\ y) ++ (\mathit{xX}_{\oplus}\ z)\end{aligned}
$$

因此 xX $\oplus$ 是一个同态。

#### 性质
<!-- 原课件页码：28 -->

\[ ] 是 $X_{\oplus}\ :$ 的零元

$$
[]\ X_{\oplus}\ x = \mathit{xX}_{\oplus}\ [] = []
$$

我们有交叉提升规则：

$$
\begin{aligned}f\ **\cdot\ X_{++}/ &= X_{++}/ \cdot f\ *** \\ (\oplus/)\ *\cdot\ X_{++}/ &= X_{\oplus}/ \cdot (\oplus/)\ **\end{aligned}
$$

#### 叉积的示例应用
<!-- 原课件页码：30 -->

cp：接受一个列表的列表，并返回一个列表的列表，其中每个元素分别取自各个分量。

cp [[a $,\ b],\ [c],\ [d,\ e$]] = [[a $,\ c,\ d],\ [b,\ c,\ d],\ [$ a $,\ c,\ e],\ [b,\ c,\ e\ ]]$

$$
\mathit{cp} = X_{++}/ \cdot ([\ \mathit{id}]^{o} *) *
$$

subs：计算一个列表的所有子序列。

subs [a $,\ b,\ c$] = [[]$,\ [$ a $],\ [b],\ [$ a $,\ b],\ [c],\ [$ a $,\ c],\ [b,\ c],\ [$ a $,\ b,\ c\ ]]$

$$
\mathit{subs} = X_{++}/ \cdot [[]^{o},\ [\mathit{id}]^{o}]^{o} *
$$

练习：用 cp 定义 subs。

(all $p)\ \triangleleft\ :$

$$
(\mathit{all}\ \mathit{even})\ \triangleleft\ [[1,\ 3],\ [2,\ 4],\ [1,\ 2,\ 3]] = [[2,\ 4]]
$$

$$
(\mathit{all}\ p)\ \triangleleft = ++/ \cdot (X_{++}/ \cdot (p \to [[\ \mathit{id}]^{o}]^{o},\ []^{o}) *) *
$$

练习：计算表达式 (all even $)\ \triangleleft$ [[1 $,$ 3]$,$ [2 $,$ 4]$,$ [1 $,$ 2 $,$ 3]] 的值。

#### 选择运算符
<!-- 原课件页码：38 -->

假设 f 是一个数值函数。我们希望定义一个算子 $\uparrow_{f}$，使得 1 $\uparrow_{f}$ 满足结合律、交换律和幂等律；

2 $\uparrow_{f}$ 具有选择性，即

$$
x\ \uparrow_{f}\ y = x\ \mathrm{or}\ x\ \uparrow_{f}\ y = y
$$

3 $\uparrow_{f}$ 具有最大化性质，即

$$
f\ (x\ \uparrow_{f}\ y) = f\ x\ \uparrow\ f\ y
$$

条件：f 应当是单射。

#### 一个例子：↑#
<!-- 原课件页码：41 -->

但如果 f 不是单射，那么当 $x \neq y$ 但 f x = f y 时，$x\ \uparrow_{f}\ y$ 未被指定。[1 $,$ 2]$\uparrow$# [3 $,$ 4]

为解决这个问题，我们可以将 f 细化为一个单射函数 $f^{\prime}$，使得 $f\ x < f\ y\ \Rightarrow\ f^{\prime}\ x < f^{\prime}\ y.$ 于是当 #x = #y 时，我们可以选择字典序最小的序列作为 $x\ \uparrow$# y 的值。

在这种情况下，++ 对 $\uparrow$# 满足分配律：

$$
\begin{aligned}x ++ (y\ \uparrow_{\#}\ z) &= (x ++ y)\ \uparrow_{\#}\ (x ++ z) \\ (x\ \uparrow_{\#}\ y) ++ z &= (x ++ z)\ \uparrow_{\#}\ (y ++ z)\end{aligned}
$$

$$
\begin{aligned}\mathrm{That}\ \mathrm{is}, & \\ (x ++) \cdot \uparrow_{\#}/ &= \uparrow_{\#}/ \cdot (x ++) * \\ (++\ x) \cdot \uparrow_{\#}/ &= \uparrow_{\#}/ \cdot (++\ x) *.\end{aligned}
$$

我们假设 $\omega = \uparrow$# $/$[ ]，满足 #$\omega = -\infty.\ (\omega$ 是 ++ 的零元）

#### 一段简短的计算
<!-- 原课件页码：44 -->

证明 $\uparrow$# $/ \cdot ($ all $p)\ \triangleleft$ 是一个同态。

```agda
↑# / · (all p)◁
={ definition before }
↑# / · ++ / · (X++ / · (p →[[id]o]o, [ ]o)∗)∗
={ reduce promotion }
↑# / · (↑# / · X++ / · (p →[[id]o]o, [ ]o)∗)∗
={ ++ distributes over ↑# }
↑# / · (++ / · (↑# /) ∗·(p →[[id]o]o, [ ]o)∗)∗
={ many steps ... }
↑# / · (++ / · (p →[id]o, Kω)∗)∗
```

#### 同态的存在性
<!-- 原课件页码：47 -->

> **存在性引理**
>
> 列表函数 h 是同态，当且仅当蕴含式
>
> $$
> h\ v = h\ x \land h\ w = h\ y\ \Rightarrow\ h\ (v ++ w) = h\ (x ++ y)
> $$
>
> 对所有列表 $v,\ w,\ x,\ y.$ 成立

证明概要。

$\Rightarrow\ :$ 假设 $h = \odot/ \cdot f *.$ 即可得证

$\Leftarrow\ :$ 通过 $t \odot u = h\ (g\ t ++ g\ u).$ 定义 $\odot$，其中 g 满足 $h = h \cdot g \cdot h$（这样的 g 是存在的！）。因此

$$
h\ (x ++ y) = h\ x \odot h\ y.
$$

#### 问题的规约
<!-- 原课件页码：50 -->

回顾计算列表中满足给定性质 p 的最长段的问题。

$$
\mathit{lsp} = \uparrow_{\#}/ \cdot (\mathit{all}\ p)\ \triangleleft \cdot \mathit{segs}
$$

> **性质：lsp 不是同态。**
>
> 这是因为：
>
> $$
> \begin{aligned}\mathit{lsp}\ [2,\ 1] &= \mathit{lsp}\ [2] = [2] \\ \mathit{lsp}\ [4] &= \mathit{lsp}\ [4] = [4]\end{aligned}
> $$
>
> 并不蕴含
>
> $$
> \mathit{lsp}\ ([2,\ 1] ++ [4]) = \mathit{lsp}\ ([2] ++ [4]).
> $$

#### 计算问题的解
<!-- 原课件页码：51 -->

```agda
↑# / · (all p) ◁·segs
={ segment decomposition }
↑# / · (↑# / · (all p) ◁·tails) ∗·inits
={ result before }
↑# / · (↑# / · (++ / · (p →[id]o, Kω)∗) ∗·tails) ∗·inits
={ Horner’s rule with x ⊙a = (x ++ (p a →[a], ω) ↑# [ ] }
↑# / · ⊙→/ [ ] ∗·inits
={ accumulation lemma }
↑# / · ⊙→// [ ]
```

> **作业 BMF 2-2**
>
> 证明 lsp 的最终程序中 p 的计算次数是线性的，并用 Haskell 编写该程序。

> **极小极大问题**
>
> 给定一个由数字列表组成的列表。要求给出一个高效算法，计算每个列表中最大数的最小值。更简洁地说，我们要计算
>
> $$
> \mathit{minimax} = \downarrow/ \cdot \uparrow/ *
> $$
>
> 并尽可能高效地完成计算。

#### 列表的三种视角
<!-- 原课件页码：54 -->

幺半群视角：每个列表要么是 (i) 空列表；要么是 (ii) 单元素列表；要么是 (iii) 两个（非空）列表的连接。Snoc 视角：每个列表要么是 (i) 空列表；要么是 (ii) 形如 x ++ [a] 的列表，其中 x 为某个列表、a 为某个值。Cons 视角：每个列表要么是 (i) 空列表；要么是 (ii) 形如 [a] ++ [x] 的列表，其中 x 为某个列表、a 为某个值。

#### 三种一般计算形式
<!-- 原课件页码：55 -->

幺半群视角：同态

Snoc 视角：左归约（foldl）

$$
\begin{aligned}\oplus\mathrel{\to\mkern-21mu/}_{e}\ [] &= e \\ \oplus\mathrel{\to\mkern-21mu/}_{e}\ (x ++ [a\ ]) &= (\oplus\mathrel{\to\mkern-21mu/}_{e}\ x) \oplus a\end{aligned}
$$

Cons 视角：右归约（foldr）

$$
\begin{aligned}\oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ [] &= e \\ \oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ ([\ a] ++ x) &= a \oplus (\oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ x)\end{aligned}
$$

#### 循环与左归约
<!-- 原课件页码：56 -->

左归约 $\oplus\mathrel{\to\mkern-21mu/}_{e}\ x$ 可以翻译为常规命令式语言中的如下程序。|[ var a; a:= e; for b in x do a:= a oplus b; return a ]|

#### 左零元
<!-- 原课件页码：58 -->

左归约要求完整遍历参数列表。如果我们认识到某个算子可能存在左零元，这种遍历就可以提前终止。$\omega$ 是 $\oplus$ 的左零元，如果对所有 a 都有 $\omega \oplus$ a $= \omega$。

> **练习**
>
> 证明：若 $\omega$ 是 $\oplus$ 的左零元，则
>
> $$
> \oplus\mathrel{\to\mkern-21mu/}_{\omega}\ x = \omega
> $$
>
> 对所有 x 成立。

#### 特化引理
<!-- 原课件页码：60 -->

> **引理（特化）**
>
> 列表上的每个同态都可以表示为左归约（或右归约）。更准确地说，
>
> $$
> \oplus/ \cdot f * = \odot\mathrel{\to\mkern-21mu/}_{e}
> $$
>
> 其中
>
> $$
> \begin{aligned}e &= \mathit{id}_{\oplus} \\ a \odot b &= a \oplus f\ b\end{aligned}
> $$

练习：证明特化引理。

#### 极小极大
<!-- 原课件页码：61 -->

让我们回到计算

$$
\mathit{minimax} = \downarrow/ \cdot \uparrow/ *
$$

的问题，并高效地完成计算。利用特化引理，我们可以写出

$$
\mathit{minimax} = \odot\mathrel{\to\mkern-21mu/}_{\infty}
$$

其中 $\infty$ 是 $\downarrow,$ 的单位元，并且

$$
a \odot x = a\ \downarrow\ (\uparrow/ x)
$$

由于 $\downarrow$ 对 $\uparrow$ 满足分配律，我们有

$$
a \odot x = \uparrow/ ((\ a\ \downarrow) * x)
$$

再次利用特化引理，我们得到

$$
\begin{aligned}&a \odot x = \oplus_{a} \mathrel{\to\mkern-21mu/}_{-\infty}\ x \\ &\text{where}\ b \oplus_{a}\ c = b\ \uparrow\ (a\ \downarrow\ c)\end{aligned}
$$

> **练习**

$\oplus$ a 和 $\odot$ 的左零元是什么？

#### minimax xs 的高效实现
<!-- 原课件页码：64 -->

```agda
|[ var a; a := infinity;
for x in xs while a <> \infinity
do a := a odot x;
return a
]|
where the assignment a := a odot x can be implemented by the
loop:
|[ var b; b := -infinity;
for c in x while b<a
do b := b max (a min c);
a := b
]|
```

> **作业 BMF 2-3**

用 Haskell 编写 minimax 的高效实现。

# 第 25 章 融合与元组化

> 原课件：`Ch25.pdf`（共 37 页）｜授课日期：2026年12月23日｜原作者：胡振江、张伟

## 融合

#### 大纲
<!-- 原课件页码：2 -->

1 融合

2 元组化

> **max**
>
> 考虑计算列表最大值的函数（通过复用 sort）：max: [Int $] \to$ Int max = head $\cdot$ sort，其中 sort 定义为
>
> $$
> \begin{aligned}\mathit{sort} &= \mathit{foldr}\ \mathit{insert}\ [] \\ \mathit{insert}\ a\ [] &= [a] \\ \mathit{insert}\ a\ (b\ :\ x) &= \text{if}\ a \ge b\ \text{then}\ a\ :\ (b\ :\ x) \\ &\quad \text{else}\ b\ :\ \mathit{insert}\ a\ x.\end{aligned}
> $$
>
> 如何在计算 max 时消除所有中间结果？

> **reverse**
>
> 考虑以下反转列表的函数：
>
> $$
> \begin{aligned}\mathit{rev}\ x &= \mathit{fastrev}^{\prime}\ x\ [] \\ \mathit{fastrev}^{\prime}\ x\ y &= \mathit{reverse}\ x ++ y\end{aligned}
> $$
>
> 其中 reverse = foldr $(\lambda$ a r $.\ r$ ++ [a]) [ ] 如何在计算 fastrev $'$ 时消除中间列表？

> **练习**
>
> 展示 rev [1 $,$ 2 $,$ 3 $,$ 4] 的求值步骤，并说明 (rev xs) 是一个平方时间复杂度的程序。

#### Foldr 的融合律
<!-- 原课件页码：8 -->

> **引理（foldr 融合）**
>
> ![原课件图或复杂公式](assets/ch25_p8_fig_00001.png)
>
> ![原课件图或复杂公式](assets/ch25_p8_fig_00002.png)

#### 融合：max
<!-- 原课件页码：10 -->

考虑 max 的融合：

$$
\mathit{max} = \mathit{head} \cdot \mathit{foldr}\ \mathit{insert}\ []
$$

$$
\text{where}\ \mathrm{we}\ \mathrm{assume}\ \mathrm{that}\ \mathit{max}\ [] = -\infty.
$$

为应用 foldr 融合引理，我们考虑 head (insert a r) 的计算。

我们按如下方式计算。

对于 r = [ ] 的情形，我们有：

$$
\begin{aligned}&\quad \mathit{head}\ (\mathit{insert}\ a\ []) \\ &= \{\, \text{insert 的定义} \,\} \\ &\quad \mathit{head}\ [a] \\ &= \{\, \text{head 的定义} \,\} \\ &\quad a\end{aligned}
$$

#### 融合示例：max
<!-- 原课件页码：12 -->

对于 r = b: x 的情形，我们有：

$$
\begin{aligned}&\quad \mathit{head}\ (\mathit{insert}\ a\ (b\ :\ x\ )) \\ &= \{\, \text{insert 的定义} \,\} \\ &\quad \mathit{head}\ (\text{if}\ a \ge b\ \text{then}\ a\ :\ (b\ :\ x)\ \text{else}\ b\ :\ \mathit{insert}\ a\ x) \\ &= \{\, \text{distribute head over if} \,\} \\ &\quad \text{if}\ a \ge b\ \text{then}\ \mathit{head}\ (a\ :\ (b\ :\ x\ ))\ \text{else}\ \mathit{head}\ (b\ :\ \mathit{insert}\ a\ x) \\ &= \{\, \text{head 的定义} \,\} \\ &\quad \text{if}\ a \ge b\ \text{then}\ a\ \text{else}\ b \\ &= \{\, \text{assumption: r =b :x} \,\} \\ &\quad \text{if}\ a \ge \mathit{head}\ r\ \text{then}\ a\ \text{else}\ \mathit{head}\ r\end{aligned}
$$

综上，我们得到

$$
\begin{aligned}&\mathit{head}\ (\mathit{insert}\ a\ r) = a \otimes \mathit{head}\ r \\ &\text{where}\ a \otimes r = \text{if}\ a \ge r\ \text{then}\ a\ \text{else}\ r\end{aligned}
$$

由 foldr 融合引理，我们得到 max 的如下新定义。

$$
\mathit{max} = \mathit{foldr}\ (\otimes)\ (-\infty)
$$

一个线性时间的程序！

#### 融合示例：快速 reverse
<!-- 原课件页码：16 -->

考虑以下程序的融合：

$$
\mathit{fastrev}^{\prime}\ x\ y = \mathit{reverse}\ x ++ y
$$

> **练习**
>
> 上述计算中的中间列表是什么？若重写该定义，即可看出融合计算应用在何处。

$$
\begin{aligned}\mathit{fastrev}^{\prime}\ x &= (++)\ (\mathit{reverse}\ x) \\ &= ((++) \cdot \mathit{foldr}\ (\lambda\ a\ r.\ r ++ [a\ ])\ [])\ x\end{aligned}
$$

让我们计算融合条件：

$$
\begin{aligned}&\quad (++)\ (r ++ [a\ ]) \\ &= \{\, \eta\, \text{expansion} \,\} \\ &\quad \lambda\ y.\ (++)\ (r ++ [a\ ])\ y \\ &= \{\, \text{section notation} \,\} \\ &\quad \lambda\ y.\ (r ++ [a\ ]) ++ y) \\ &= \{\, \text{++ 的结合律} \,\} \\ &\quad \lambda\ y.\ r ++ ([\ a] ++ y)\end{aligned}
$$

将其与 $\otimes$ ((++) r) 进行匹配，得到 $\otimes r^{\prime} = \lambda\ y.\ r^{\prime}$ ([a] ++ y)

于是我们得到 fastrev $'\ x$ = foldr $(\otimes)$ ((++) []) x，其中 a $\otimes r^{\prime} = \lambda\ y.\ r^{\prime}$ ([a] ++ y)，这与下式相同

$$
\begin{aligned}\mathit{fastrev}^{\prime}\ x &= \mathit{foldr}\ (\otimes)\ \mathit{id}\ x \\ \text{where}\ a \otimes r^{\prime} &= \lambda\ y.\ r^{\prime}\ ([\ a] ++ y)\end{aligned}
$$

$$
\begin{aligned}\mathrm{That}\ \mathrm{is}, & \\ \mathit{fastrev}^{\prime}\ []\ y &= y \\ \mathit{fastrev}^{\prime}\ (a\ :\ r)\ y &= \mathit{fastrev}^{\prime}\ r\ (a\ :\ y)\end{aligned}
$$

一个线性时间算法！

> **作业 BMF 3-1**
>
> 使用 foldr 融合引理证明以下两个等式。1 foldr $(\oplus)\ e \cdot$ map f = foldr $(\lambda$ a $r.\ f$ a $\oplus r)\ e$
>
> $$
> ^{2}\ \mathit{map}\ f \cdot \mathit{map}\ g = \mathit{map}\ (f \cdot g)
> $$

## 元组化

> **练习**
>
> 以下从列表中计算最大元素的函数的时间复杂度是多少
>
> $$
> \begin{aligned}\mathit{maximum}\ [a] &= a \\ \mathit{maximum}\ (a\ :\ x) | a > \mathit{maximum}\ x &= a \\ | \mathit{otherwise} &= \mathit{maximum}\ x\end{aligned}
> $$

> **枚举较大元素**
>
> 枚举列表中的所有较大元素。若某元素大于其后直至列表末尾的所有元素之和，则该元素是较大的。biggers [3 $,$ 10 $,$ 4 $, -$2 $,$ 1 $,$ 3] = [10 $,$ 4 $,$ 3]
>
> $$
> \begin{aligned}&\mathit{biggers}\ [] = [] \\ &\mathit{biggers}\ (a\ :\ x) = \text{if}\ a > \mathit{sum}\ x\ \text{then}\ a\ :\ \mathit{biggers}\ x\ \text{else}\ \mathit{biggers}\ x\end{aligned}
> $$
>
> $$
> \begin{aligned}&\mathit{sum}\ [] = 0 \\ &\mathit{sum}\ (a\ :\ x) = a + \mathit{sum}\ x\end{aligned}
> $$
>
> 我们如何优化这个程序？

练习：biggers 是一个 foldr 吗？

> **定义（互态）**
>
> 若每个 fi（i = 1 $,$ 2 $,...,\ n)$）按如下形式定义，则称函数 $f$1 $,...,\ f_{n}$ 构成一个互态
>
> $$
> \begin{aligned}f_{i}\ [] &= e_{i} \\ f_{i}\ (a\ :\ x) &= a \oplus_{i}\ (f_{1}\ x,\ f_{2}\ x,...,\ f_{n}\ x)\end{aligned}
> $$
>
> $$
> \begin{aligned}&\mathit{where}\ e_{i}\ (i = 1,\ 2,...,\ n)\ \mathit{are}\ \mathit{given}\ \mathit{constants}\ \mathit{and} \oplus_{i} \\ &(i = 1,\ 2,...,\ n)\ \mathit{are}\ \mathit{given}\ \mathit{binary}\ \mathit{functions}.\ \mathit{We}\ \mathit{represent}\ \mathit{the} \\ &\mathit{function}\ f\ x = (f_{1}\ x,...,\ f_{n}\ x)\ \mathit{as}\ \mathit{follows}.\end{aligned}
> $$
>
> $$
> f = [[(\ e_{1},...,\ e_{n}),\ (\oplus_{1},..., \oplus_{n}\ )]].
> $$

#### 互递归同态的表达能力
<!-- 原课件页码：30 -->

foldr 是一个特例：

$$
\mathit{foldr}\ (\oplus)\ e = [[(\ e),\ (\mathit{oplus}\ )]]
$$

它涵盖了列表上的所有原始递归函数。

$$
\begin{aligned}\mathit{prim}\ [] &= e \\ \mathit{prim}\ (a\ :\ x) &= F\ (a,\ x,\ \mathit{prim}\ x)\end{aligned}
$$

这是因为我们可以将 prim 与列表上的恒等函数相互定义。

#### 将 biggers 表示为互递归同态
<!-- 原课件页码：31 -->

$$
\begin{aligned}&\mathit{biggers} = \mathit{fst} \circ [[([],\ 0),\ (\oplus_{1}, \oplus_{2}\ )]] \\ &\text{where}\ a \oplus_{1}\ (r,\ s) = \text{if}\ a > s\ \text{then}\ a\ :\ r\ \text{else}\ r \\ &a \oplus_{2}\ (r,\ s) = a + s\end{aligned}
$$

> **引理（互态元组化）**
>
> $$
> \begin{aligned}&[[(\ e_{1},\ e_{2},...,\ e_{n}),\ (\oplus_{1}, \oplus_{2},..., \oplus_{n}\ )]] \\ &= \mathit{foldr}\ (\oplus)\ (e_{1},\ e_{2},...,\ e_{n}) \\ &\text{where}\ a \oplus r = (a \oplus_{1}\ r,\ a \oplus_{2}\ r,...,\ a \oplus_{n}\ r)\end{aligned}
> $$

作为例子，考虑将互态元组化引理应用于 biggers。

```agda
biggers
={ mutumorphism for biggers }
fst ◦[[([], 0), (⊕1, ⊕2)]]
={ mutu-tupling lemma }
fst ◦foldr (⊕) ([], 0)
where a ⊕(r, s) = (if a > s then a : r else r, a + s)
```

将 foldr 内联到推导出的程序中，得到如下可读的递归程序：

$$
\begin{aligned}&\mathit{biggers}\ x = \text{let}\ (r,\ s) = \mathit{tup}\ x\ \text{in}\ r \\ &\text{where}\ \mathit{tup}\ [] = ([],\ 0) \\ &\mathit{tup}\ (a\ :\ x) = \text{let}\ (r,\ s) = \mathit{tup}\ x \\ &\text{in}\ (\text{if}\ a > s\ \text{then}\ a\ :\ r\ \text{else}\ r,\ a + s)\end{aligned}
$$

> **引理（Foldr 元组化）**
>
> $$
> \begin{aligned}&(\mathit{foldr}\ (\oplus_{1})\ e_{1}\ x,\ \mathit{foldr}\ (\oplus_{2})\ e_{2}\ x) = \mathit{foldr}\ (\oplus)\ (e_{1},\ e_{2})\ x \\ &\text{where}\ a \oplus (r_{1},\ r_{2}) = (a \oplus_{1}\ r_{1},\ a \oplus_{2}\ r_{2})\end{aligned}
> $$

例如，以下用于计算列表平均值的程序：average x = sum $x/$ length x，可以用 foldr 元组化引理变换为如下形式。

$$
\begin{aligned}\mathit{average}\ x &= \text{let}\ (s,\ l) = \mathit{tup}\ x\ \text{in}\ s/ l \\ \text{where}\ \mathit{tup} &= \mathit{foldr}\ (\lambda\ a\ (s,\ l).\ (a + s,\ 1 + l\ ))\ (0,\ 0)\end{aligned}
$$

> **作业 BMF 3-2**
>
> (1) 使用元组化变换推导一个计算 tailsums 的高效程序。
>
> $$
> \begin{aligned}\mathit{tailsums}\ [] &= [0] \\ \mathit{tailsums}\ (a\ :\ x) &= \mathit{tailsums}\ x ++ [a + \mathit{sum}\ x]\end{aligned}
> $$
>
> (2) 用 Haskell 编写该高效程序。

# 第 26 章 展开（unfold）

> 原课件：`Ch26.pdf`（共 22 页）｜授课日期：2026年12月23日｜原作者：胡振江、张伟

## 复习：foldr

#### 大纲
<!-- 原课件页码：2 -->

1 回顾：Foldr

2 Unfold

#### foldr
<!-- 原课件页码：4 -->

h 的计算模式由高阶函数 foldr 刻画。

$$
\begin{aligned}\mathit{foldr} :: (\alpha \to \beta \to \beta) \to \beta \to [\alpha] \to \beta & \\ \mathit{foldr}\ f\ e\ [] &= e \\ \mathit{foldr}\ f\ e\ (x\ :\ \mathit{xs}) &= f\ x\ (\mathit{foldr}\ f\ e\ \mathit{xs})\end{aligned}
$$

在 BMF 中，我们将其写作从右到左的归约。

$$
\begin{aligned}\oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ [] &= e \\ \oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ (a\ :\ x) &= a \oplus (\oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ x)\end{aligned}
$$

## 展开（unfold）

#### unfold
<!-- 原课件页码：8 -->

unfold 是生成（可能无限的）列表的基本且最简单的计算模式。

$$
\begin{aligned}&\mathit{unfold} :: (b \to \mathit{Bool}) \to (b \to a) \to (b \to b) \to b \to [a] \\ &\mathit{unfold}\ p\ f\ g\ x = \text{if}\ p\ x\ \text{then}\ []\ \text{else}\ f\ x\ :\ \mathit{unfold}\ p\ f\ g\ (g\ x)\end{aligned}
$$

其含义是：若输入满足 p，则生成空列表；否则生成一个列表，其头部由 f 作用于输入得到，其尾部由 g 作用于输入所产生的新输入递归生成。

#### 用 unfold 给出规约
<!-- 原课件页码：10–11 -->

> **例：用 unfold 定义 upto**
>
> 考虑函数 upto：
>
> $$
> \mathit{upto}\ (3,\ 6) = [3,\ 4,\ 5,\ 6]
> $$
>
> 我们可以将其定义为 unfold。
>
> $$
> \begin{aligned}&\mathit{upto}\ (m,\ n) = \mathit{unfold}\ \mathit{fstGreater}\ \mathit{fst}\ \mathit{succFst}\ (m,\ n) \\ &\text{where}\ \mathit{fstGreater}\ (x,\ y) = x > y \\ &\mathit{succFst}\ (x,\ y) = (x + 1,\ y)\end{aligned}
> $$
>
> $$
> \begin{aligned}&\mathit{upto} = \mathit{unfold}\ \mathit{fstGreater}\ \mathit{fst}\ \mathit{succFst} \\ &\text{where}\ \mathit{fstGreater}\ (x,\ y) = x > y \\ &\mathit{succFst}\ (x,\ y) = (x + 1,\ y)\end{aligned}
> $$

#### 用 unfold 给出规约
<!-- 原课件页码：13 -->

> **例：用 unfold 定义 map**
>
> $$
> \mathit{map}\ f = \mathit{unfold}\ (==\ [])\ (f \cdot \mathit{head})\ \mathit{tail}
> $$

> **作业 BMF 4-1**
>
> 给定两个有序列表（xs $,$ ys），函数 merge (xs $,$ ys) 将它们合并为一个有序列表。请将 merge 定义为 unfold。

#### 用 unfold 给出规约
<!-- 原课件页码：16 -->

> **例：用 unfold 定义 fib**
>
> 考虑函数 fib，用于生成所有 Fibonacci 数构成的无限序列：
>
> $$
> \mathit{fib}\ (0,\ 1) = [0,\ 1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,...]
> $$
>
> 我们可以将其定义为 unfold。
>
> $$
> \begin{aligned}&\mathit{fib} = \mathit{unfold}\ (\mathit{const}\ \mathit{False})\ \mathit{fst}\ (\lambda\ (x,\ y).\ (y,\ x + y\ )) \\ &\text{where}\ \mathit{const}\ x\ y = x\end{aligned}
> $$

> **作业 BMF 4-2**
>
> 修改上述 fib 的定义，使其生成所有小于 1000,000 的 Fibonacci 数。

#### 用 unfold 给出规约：unfold∞
<!-- 原课件页码：18 -->

unfold $\infty,$ 是 unfold 的一个特例，用于生成流（无限列表，记作 [a $]^{\infty}\ ).$

$$
\mathit{unfold}^{\infty}\ f\ g = \mathit{unfold}\ (\mathit{const}\ \mathit{False})\ f\ g
$$

它由以下两个等式刻画。

$$
\begin{aligned}\mathit{head} \cdot \mathit{unfold}^{\infty}\ f\ g &= f \\ \mathit{tail} \cdot \mathit{unfold}^{\infty}\ f\ g &= \mathit{unfold}^{\infty}\ f\ g \cdot g\end{aligned}
$$

#### 用 unfold 给出规约：unfold∞
<!-- 原课件页码：19 -->

> **例**
>
> $$
> \begin{aligned}\mathit{fib} &= \mathit{unfold}^{\infty}\ \mathit{fst}\ (\lambda\ (x,\ y).\ (y,\ x + y\ )) \\ \mathit{from} &= \mathit{unfold}^{\infty}\ \mathit{id}\ \mathit{succ}\ \text{where}\ \mathit{succ}\ n = n + 1 \\ \mathit{iterate}\ f &= \mathit{unfold}^{\infty}\ \mathit{id}\ f \\ \mathit{ones} &= \mathit{unfold}^{\infty}\ (\mathit{const}\ 1)\ \mathit{id}\end{aligned}
> $$

#### 一个函数何时能用 unfold 描述？
<!-- 原课件页码：22 -->

并非所有函数都能用单个 unfold 描述。

> **例**
>
> 该函数
>
> $$
> \begin{aligned}&\mathit{mults} :: \mathit{Nat} \to [a]^{\infty} \\ &\mathit{mults}\ n = [n \times 0,\ n \times 1,\ n \times 2,...]\end{aligned}
> $$
>
> 无法用单个 unfold 描述。证明梗概。若存在 f 和 g 使得 mults = unfold $^{\infty}\ f\ g$，则会破坏等式 tail $\cdot$ unfold $^{\infty}\ f\ g$ = unfold $^{\infty}\ f\ g \cdot g.$

你能为 unfold 构造一套理论吗（就像我们为同态所建立的那样）？

# 第 27 章 自动并行化

> 原课件：`Ch27.pdf`（共 42 页）｜授课日期：2026年12月25日｜原作者：胡振江、张伟

## 自动并行化

#### 大纲
<!-- 原课件页码：2 -->

1 自动并行化 列表函数的并行化 树函数的并行化

> **最大前缀和问题**
>
> 设计一个 D&amp;C 并行程序，计算一个列表所有前缀和的最大值。
>
> $$
> \mathit{mps}\ [1, - 2,\ 3, - 9,\ 5,\ 7, - 10,\ 8, - 9,\ 10] = 5
> $$

#### 回顾：列表同态
<!-- 原课件页码：4 -->

列表上的函数 h 是列表同态，如果

$$
\begin{aligned}h\ [] &= e \\ h\ [a] &= f\ a \\ h\ (x ++ y) &= h\ x \odot h\ y\end{aligned}
$$

对某个 $\odot.$

性质

适合以 D&amp;C 风格进行并行计算

骨架并行编程的基本概念

享有许多良好的代数性质（第一、第二、第三同态定理）

#### 回顾：同态的存在性
<!-- 原课件页码：5 -->

> **存在性引理**
>
> 列表函数 h 是同态，当且仅当蕴含式
>
> $$
> h\ v = h\ x \land h\ w = h\ y\ \Rightarrow\ h\ (v ++ w) = h\ (x ++ y)
> $$
>
> 对所有列表 $v,\ w,\ x,\ y.$ 成立

#### 第三同态定理（Gibbons：JFP95）
<!-- 原课件页码：8 -->

函数 f 可以描述为 foldl 和 foldr

$$
\begin{aligned}h &= \oplus\mathrel{\leftarrow\mkern-17mu/}_{e} \\ h &= \otimes\mathrel{\to\mkern-21mu/}_{e}\end{aligned}
$$

$$
\begin{aligned}\mathrm{that}\ \mathrm{is}, & \\ h\ ([\ a] ++ x) &= a \oplus h\ x \\ h\ (x ++ [a\ ]) &= h\ x \otimes a\end{aligned}
$$

当且仅当存在一个满足结合律的运算符 $\odot$，使得

$$
h\ (x ++ y) = h\ x \odot h\ y.
$$

两个串行程序保证了并行程序的存在！

#### 第三同态定理的证明
<!-- 原课件页码：10 -->

证明。令 h v = h x 且 h w = h y。则：

$$
\begin{aligned}&\quad h\ (v ++ w) \\ &= \{\, \text{h=}\, \oplus\mathrel{\leftarrow\mkern-17mu/}\, \text{e} \,\} \\ &\quad \oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ (v ++ w) \\ &= \{\, \text{自右向左归约的性质} \,\} \\ &\quad \oplus\mathrel{\leftarrow\mkern-17mu/}_{\oplus\leftarrow / e w}\ v \\ &= \{\, \text{h w =h y} \,\} \\ &\quad \oplus\mathrel{\leftarrow\mkern-17mu/}_{\oplus\leftarrow / e y}\ v \\ &= \{\, \text{自右向左归约的性质} \,\} \\ &\quad \oplus\mathrel{\leftarrow\mkern-17mu/}_{e}\ (v ++ y) \\ &= \{\, \text{h=}\, \oplus\mathrel{\leftarrow\mkern-17mu/}\, \text{e} \,\} \\ &\quad h\ (v ++ y) \\ &= \{\, \text{symmetrically, since h=}\, \otimes\mathrel{\to\mkern-21mu/}\, \text{e} \,\} \\ &\quad h\ (x ++ y)\end{aligned}
$$

由存在性引理，h 是同态。

#### 例
<!-- 原课件页码：16 -->

$$
\mathit{sum}\ [1,\ 2,\ 3] = 6
$$

$$
\begin{aligned}\mathit{sum}\ (a\ :\ x) &= a + \mathit{sum}\ x \\ \mathit{sum}\ (x ++ [a\ ]) &= \mathit{sum}\ x + a\end{aligned}
$$

$$
\mathit{sort}\ [1,\ 3,\ 2] = [1,\ 2,\ 3]
$$

$$
\begin{aligned}\mathit{sort}\ (a\ :\ x) &= \mathit{insert}\ a\ (\mathit{sort}\ x) \\ \mathit{sort}\ (x ++ [b\ ]) &= \mathit{insert}\ b\ (\mathit{sort}\ x)\end{aligned}
$$

$$
\mathit{psums}\ [1,\ 2,\ 3] = [1,\ 1 + 2,\ 1 + 2 + 3]
$$

$$
\begin{aligned}\mathit{psums}\ (a\ :\ x) &= a\ :\ (a\ +) * (\mathit{psums}\ x) \\ \mathit{psums}\ (x ++ [b\ ]) &= \mathit{psums}\ x ++ [\mathit{last}\ (\mathit{psums}\ x) + b]\end{aligned}
$$

#### 一个挑战性问题
<!-- 原课件页码：17 -->

如何从 $\oplus$ 和 $\otimes.$ 自动推导出高效且满足结合律的运算符 $\odot$，仍是一个挑战

### 列表函数的并行化

#### 并行化定理
<!-- 原课件页码：18 -->

令 $f^{\circ}$ 表示 f 的一个弱右逆。

$$
\begin{aligned}f\ (a\ :\ x) &= a \oplus f\ x \\ f\ (x ++ [b\ ]) &= f\ x \otimes b \\ f\ (x ++ y) = f\ x \odot f\ y & \\ \text{where}\ a \odot b &= f\ (f^{\circ}\ a ++ f^{\circ}\ b)\end{aligned}
$$

#### 弱（右）逆
<!-- 原课件页码：19 -->

g 是 f 的逆，如果

$$
g\ y = x\ \Leftrightarrow\ f\ x = y
$$

g 是 f 的弱（右）逆，如果对 $y \in$ image(f )

$$
g\ y = x\ \Rightarrow\ f\ x = y
$$

![原课件图或复杂公式](assets/ch27_p19_fig_00003.png)

#### 弱逆的性质
<!-- 原课件页码：21 -->

弱逆总是存在，但可能不唯一。

例：函数 sum

$$
\begin{aligned}\mathit{sum}\ [] &= 0 \\ \mathit{sum}\ (a\ :\ x) &= a + \mathit{sum}\ x\end{aligned}
$$

可以有无穷多个弱逆：

$$
\begin{aligned}g_{1}\ y &= [y] \\ g_{2}\ y &= [0,\ y] \\ &\quad \cdot \cdot \cdot\end{aligned}
$$

#### 并行化 sum
<!-- 原课件页码：23 -->

$$
\begin{aligned}&\mathrm{From} \\ &^{1}\ \mathit{sum}\ (a\ :\ x) = a + \mathit{sum}\ x\end{aligned}
$$

$$
\begin{aligned}&^{2}\ \mathit{sum}\ (x ++ [b\ ]) = \mathit{sum}\ x + b \\ &^{3}\ \mathit{sum}^{\circ}\ y = [y]\end{aligned}
$$

我们很快得到

$$
\mathit{sum}\ (x ++ y) = \mathit{sum}\ x \odot \mathit{sum}\ y
$$

其中

$$
\begin{aligned}a \odot b &= \mathit{sum}\ (\mathit{sum}^{\circ}\ a ++ \mathit{sum}^{\circ}\ b) \\ &= \mathit{sum}\ ([\ a] ++ [b\ ]) \\ &= a + b\end{aligned}
$$

$$
\begin{aligned}&\mathrm{That}\ \mathrm{is}, \\ &\mathit{sum}\ (x ++ y) = \mathit{sum}\ x + \mathit{sum}\ y.\end{aligned}
$$

#### 弱逆并不容易！
<!-- 原课件页码：24、26、28–29 -->

sum 的弱逆是什么？sum $\circ y$ = [y]

sum 的弱逆是什么？

$$
\begin{aligned}\mathit{sum}\ [] &= 0 \\ \mathit{sum}\ (a\ :\ x) &= a + \mathit{sum}\ x\end{aligned}
$$

mps 的弱逆是什么？mps $\circ y$ = [y]

mps 的弱逆是什么？

$$
\begin{aligned}&\mathit{mps}\ [] = 0 \\ &\mathit{mps}\ (a\ :\ x) = 0\ \uparrow\ a\ \uparrow\ (a + \mathit{mps}\ x)\end{aligned}
$$

f = mps $\triangle$ sum 的弱逆是什么？$f^{\circ}\ (p,\ s$) = [$p,\ s - p]$

f = mps $\triangle$ sum 的弱逆是什么？

$$
f\ x = (\mathit{mps}\ x,\ \mathit{sum}\ x)
$$

#### 弱逆具有挑战性
<!-- 原课件页码：31 -->

你能为 f 找到一个弱逆吗？

$$
f\ x = (\mathit{mss}\ x,\ \mathit{mps}\ x,\ \mathit{mts}\ x,\ \mathit{sum}\ x)
$$

其中

$$
\begin{aligned}\mathit{mss}\ [] &= 0 \\ \mathit{mss}\ (a\ :\ x) &= (a + \mathit{mps}\ x)\ \uparrow\ \mathit{mss}\ x\ \uparrow\ 0 \\ \mathit{mts}\ [] &= 0 \\ \mathit{mts}\ (a\ :\ x) &= (a + \mathit{sum}\ x)\ \uparrow\ \mathit{mts}\ x\ \uparrow\ 0\end{aligned}
$$

$$
f^{\circ}\ (m,\ p,\ t,\ s) = [p,\ s - p - t,\ m,\ t - m]
$$

#### 弱右逆的推导
<!-- 原课件页码：33–36 -->

思路：通过求解条件线性方程推导弱右逆 $\Downarrow$

考虑为如下定义的 f 寻找一个弱右逆

$$
f\ x = (\mathit{mps}\ x,\ \mathit{sum}\ x)
$$

设 $x$1 $,\ x$2 是下列方程组的解：

$$
\begin{aligned}0\ \uparrow\ x_{1}\ \uparrow\ (x_{1} + x_{2}) &= p \\ x_{1} + x_{2} &= s\end{aligned}
$$

$$
\begin{aligned}\mathit{mps}\ [x_{1},\ x_{2}] &= p \\ \mathit{sum}\ [x_{1},\ x_{2}] &= s\end{aligned}
$$

$$
\begin{aligned}x_{1} &= p \\ x_{2} &= s - p\end{aligned}
$$

$$
\begin{aligned}&\text{then} \\ &f^{\circ}\ (p,\ s) = [p,\ s - p]\end{aligned}
$$

$$
\begin{aligned}&\text{then} \\ &f^{\circ}\ (p,\ s) = [x_{1},\ x_{2}]\end{aligned}
$$

#### 条件线性方程
<!-- 原课件页码：38–39 -->

$$
\begin{aligned}t_{1}\ (x_{1},\ x_{2},...,\ x_{m}) &= c_{1} \\ t_{2}\ (x_{1},\ x_{2},...,\ x_{m}) &= c_{2} \\ &\quad ... \\ t_{m}\ (x_{1},\ x_{2},...,\ x_{m}) &= c_{m}\end{aligned}
$$

```agda
t ::= n | x | n x | t1 + t2 | p →t1; t2
p ::= t1 < t2 | t1 = t2 | ¬p | p1 ∧p2 | p1 ∨p2
```

条件线性方程可以用 Mathematica 高效求解。[PLDI’07]

### 树函数的并行化

#### 我们能否把这一思想从列表推广到树？
<!-- 原课件页码：41–42 -->

$$
\begin{aligned}f\ (a\ :\ x) &= a \oplus f\ x \\ f\ (x ++ [b\ ]) &= f\ x \otimes b \\ f\ (x ++ y) = f\ x \odot f\ y & \\ \text{where}\ a \odot b &= f\ (f^{\circ}\ a ++ f^{\circ}\ b)\end{aligned}
$$

$$
\Downarrow
$$

f 是自底向上的树归约，f 是自顶向下的树归约 $f\ (t$1 $\triangleleft\ t$2) =$f\ t$1 $\odot f\ t$2，其中 a $\odot b = f\ (f^{\circ}$ a $\triangleleft\ f^{\circ}\ b)$ 是的，见 POPL’09。事实上，本课程中的所有思想都可以自然地推广到树。

是的，见 POPL’09。

# 第 28 章 最大标记问题

> 原课件：`Ch28.pdf`（共 29 页）｜授课日期：2026年12月25日｜原作者：胡振江、张伟

> **最大独立子段和问题**
>
> 计算一种对列表中元素进行标记的方式，使得任意两个被标记的元素都不相邻，且被标记元素之和最大。例如，
>
> $$
> \mathit{mis}\ [1,\ 2,\ 3,\ 4,\ 5] = [1^{*},\ 2,\ 3^{*},\ 4,\ 5^{*}],
> $$
>
> 它在所有可行标记中给出最大和 9。

> **最大偶段和问题**
>
> 计算一种对列表中元素进行标记的方式，使得所有被标记的元素都相邻，被标记元素的个数为偶数，且被标记元素之和最大。例如，mess [1 $,$ 2 $,$ 3 $, -$4 $,$ 4] = [1 $,$ 2 $*,$ 3 $^{*}, -$4 $,$ 4]$,$

> **最优着色问题**
>
> 假设有三种标记：红色、蓝色和黄色。问题是找到一种标记所有元素的方式，使得每种标记都不连续出现，并且红色标记元素之和减去蓝色标记元素之和最大。

#### 最大标记问题
<!-- 原课件页码：5 -->

> **问题定义**
>
> 给定一个列表 xs（类型为 $[\alpha\ ]),$），最大标记问题是找到 xs 元素的一种标记，使得标记后的列表 xs $*$（类型为 $[\alpha^{*}\ ])$）满足某个性质 p，并且 xs $*$ 中被标记元素之和最大。

#### 规约
<!-- 原课件页码：8 -->

$$
\begin{aligned}&\mathit{mmp}\ :\ ([\ \alpha^{*}] \to \mathit{Bool}) \to [\alpha] \to [\alpha^{*}] \\ &\mathit{mmp}\ p = \uparrow_{\mathit{sum}}/ \circ p\ \triangleleft \circ \mathit{gen}\end{aligned}
$$

函数 gen 生成输入数据的所有可能标记。

$$
\begin{aligned}\mathit{gen}\ :\ [\alpha] \to [[\ \alpha^{*}\ ]] & \\ \mathit{gen}\ [] &= [] \\ \mathit{gen}\ [a] &= [[(\ a,\ \mathit{True}\ )],\ [(\ a,\ \mathit{False}\ )]] \\ \mathit{gen}\ (x ++ y) &= \mathit{gen}\ x\ X_{++}\ \mathit{gen}\ y\end{aligned}
$$

即，gen = $X_{++}/ \cdot (\lambda$ a $.\ [[($ a $,$ True $)],\ [($ a $,$ False $)]]) *$

> **定理（Sasano 等：ICFP’00）**
>
> 对于规约
>
> $$
> \mathit{mmp}\ p = \uparrow_{\mathit{sum}}/ \circ p\ \triangleleft \circ \mathit{gen}
> $$
>
> 若 p = accept $\circ h$，其中 h 是值域有限的从右到左归约，则我们可以得到一个线性时间算法来求解该问题：mmp p = $\uparrow$ fst $/ \circ h^{\prime}$，其中 $h^{\prime}$ 是从右到左归约。[注：$O\ (|$ range $(h) | * n)]$

Isao Sasano, Zhenjiang Hu, Masato Takeichi, Mizuhito Ogawa, Make it Practical: A Generic Linear Time

Algorithm for Solving Maximum Weightsum Problems, The 2000 ACM SIGPLAN International Conference on

Functional Programming, (ICFP 2000), Montreal, Canada, 18-20 September 2000. ACM Press. pp. 137-149.

#### 从右到左归约：回顾
<!-- 原课件页码：11 -->

$\oplus\mathrel{\leftarrow\mkern-17mu/} [$ a1 $,...,$ a $n -$1 $,$ a $n]$ = a1 $\oplus (\cdot \cdot \cdot \oplus ($ a $n -$1 $\oplus$ a $_{n}\ ))$

> **从右到左归约的推导**
>
> 若函数 f 按如下形式定义
>
> $$
> \begin{aligned}f\ [x] &= k\ x \\ f\ (x\ :\ \mathit{xs}) &= x \oplus f\ \mathit{xs}\end{aligned}
> $$
>
> 则 f 是从右到左归约。

#### 从右到左归约：回顾
<!-- 原课件页码：12 -->

$\oplus\mathrel{\leftarrow\mkern-17mu/} [$ a1 $,...,$ a $n -$1 $,$ a $n]$ = a1 $\oplus (\cdot \cdot \cdot \oplus ($ a $n -$1 $\oplus$ a $_{n}\ ))$

> **从右到左归约的推导：元组化**
>
> 令 h 定义为
>
> $$
> h\ \mathit{xs} = (f_{1}\ \mathit{xs},...,\ f_{n}\ \mathit{xs}).
> $$
>
> 若每个 fi 按如下形式定义
>
> $$
> \begin{aligned}f_{i}\ [x] &= k_{i}\ x \\ f_{i}\ (x\ :\ \mathit{xs}) &= x \oplus_{i}\ (f_{1}\ \mathit{xs},...,\ f_{n}\ \mathit{xs})\end{aligned}
> $$
>
> 则 h 是从右到左归约。

#### 例：最大独立子表和问题
<!-- 原课件页码：17 -->

条件是任意两个被标记的元素都不相邻。

$$
\begin{aligned}p\ :\ [\alpha^{*}] \to \mathit{Bool} & \\ p\ [x] &= \mathit{True} \\ p\ (x\ :\ \mathit{xs}) &= \text{if}\ \mathit{marked}\ x \\ &\quad \text{then}\ \mathit{not}\ (\mathit{marked}\ (\mathit{hd}\ \mathit{xs}\ )) \land p\ \mathit{xs} \\ &\quad \text{else}\ p\ \mathit{xs}\end{aligned}
$$

$$
\begin{aligned}\mathit{hd}\ :\ [\alpha] \to \alpha & \\ \mathit{hd}\ [x] &= x \\ \mathit{hd}\ (x\ :\ \mathit{xs}) &= x\end{aligned}
$$

如何用有限范围的从右到左归约来表达 p？

我们将 p 演算为所需的形式。

$$
\mathrm{Fusing}\ \mathit{mhd} = \mathit{marked} \cdot \mathit{hd}.
$$

$$
\begin{aligned}\mathit{mhd}\ [x] &= \mathit{marked}\ x \\ \mathit{mhd}\ (x\ :\ \mathit{xs}) &= \mathit{marked}\ x\end{aligned}
$$

$$
(\mathrm{Note}:\ \mathit{marked}\ (x,\ b) = b\ .)
$$

将 p 与 mhd 元组化。

$$
h\ \mathit{xs} = (p\ \mathit{xs},\ \mathit{mhd}\ \mathit{xs})
$$

$$
\mathrm{Thus},\ p = \mathit{fst} \cdot h.
$$

应用该定理得到如下线性时间程序。

#### 例：最大段和问题
<!-- 原课件页码：24 -->

该性质是：列表中所有被标记的元素应当相邻（连通）

![原课件图或复杂公式](assets/ch28_p24_fig_00004.png)

$$
\begin{aligned}\mathit{nm}\ [x] &= \mathit{not}\ (\mathit{marked}\ x) \\ \mathit{nm}\ (x\ :\ \mathit{xs}) &= \mathit{not}\ (\mathit{marked}\ x) \land \mathit{nm}\ \mathit{xs}\end{aligned}
$$

很简单：融合 + 元组化！

#### 例：最大偶段和问题
<!-- 原课件页码：27 -->

该性质是：列表中所有被标记的元素应当相邻（连通），且被标记元素的个数为偶数。

$$
p\ \mathit{xs} = \mathit{conn}\ \mathit{xs} \land \mathit{evens}\ \mathit{xs}
$$

其中 evens 可定义为 evens [x] = if marked x then False else True evens (x: xs) = if marked x then not (evens xs) else evens xs

#### 扩展
<!-- 原课件页码：28 -->

我们可以有一个更强的定理来求解更广的一类最大标记问题 [Sasano et al.: SAIG’01]：

$$
\mathit{mmp}^{\prime}\ p\ f\ k = \uparrow_{\mathit{sum} \circ f *}/ \circ p\ \triangleleft \circ \mathit{gen}\ k
$$

其中我们允许：用 k 个标记生成可能的标记方式，以及用 f 表示更灵活的目标函数，p 描述为有限的高阶 foldr1

#### 例：最优着色问题
<!-- 原课件页码：29 -->

k = 3，其中 1 表示“红”，2 表示“蓝”，3 表示“黄”。

该性质：每种被标记的颜色都不相邻出现。

$$
\begin{aligned}\mathit{indep}\ \mathit{xs} &= \mathit{indep}^{\prime}\ \mathit{xs}\ 0 \\ \mathit{indep}^{\prime}\ [x]\ \mathit{color} &= \mathit{markKind}\ x \neq \mathit{color} \\ \mathit{indep}^{\prime}\ (x\ :\ \mathit{xs})\ \mathit{color} &= \mathit{markKind}\ x \neq \mathit{color} \\ &\quad \land \mathit{indep}^{\prime}\ \mathit{xs}\ (\mathit{markKind}\ x).\end{aligned}
$$

f 的定义

$$
\begin{aligned}&f\ x = \text{case}\ \mathit{markKind}\ x\ \text{of} \\ &1 \to \mathit{weight}\ x \\ &2 \to- (\mathit{weight}\ x) \\ &3 \to 0\end{aligned}
$$

