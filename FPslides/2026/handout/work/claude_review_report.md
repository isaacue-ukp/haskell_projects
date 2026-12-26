# 《函数式编程与 Agda》合订讲义（Ch16–Ch28）审核报告

## 1. 总体结论

**评分：7/10。** 主体译文准确，Agda 代码与 LaTeX 公式基本忠实于原片，版式完整，无系统性崩坏；但第 17、20、22–25、27、28 章存在约 15 处整句截断、整块内容丢失和公式错位（含一处“≠”误为“=”），会直接妨碍自学，属需修订的中等问题，暂不宜定稿。

## 2. 确认的严重/中等问题清单

（“PDF”均指合订 PDF 物理页）

1. **第22章「特殊作业题」**（原 p40；PDF 43）：讲义“1 证明 f 是同态，即存在一个”即中断；“结合运算符⊙，使得 f(x++y)=f x⊙f y.”被挪到第 1 题前，第 2 题整条丢失。原片：1 “Prove that f is a homomorphism, i.e., there exists an associate operator ⊙ s.t. f (x ++ y) = f x ⊙ f y.”；2 “Implement in Haskell an algorithm to derive ⊙ from ⊕ and ⊗.”。应把 ⊙ 从句并入第 1 题并补译第 2 题。
2. **第23章「作业」**（原 p32；PDF 60–61）：23-2“证明以下性质：”后空白，原片 `foldr-++ : ∀{A : Set} … foldr _⊗_ e (xs ++ ys) ≡ foldr _⊗_ (foldr _⊗_ e ys) xs` 整条丢失；23-3 代码 `reverse []` 缺右端 `= []`。应补。
3. **第28章「例：最大偶段和问题」**（原 p27；PDF 92）：“其中 evens 可以定义为”后直接进入“扩展”，原片 `evens [x] = if marked x then False else True`、`evens (x : xs) = if marked x then not (evens xs) else evens xs` 丢失。应补。
4. **第28章「规约」**（原 p8–9；PDF 90）：“即，”后漏 `gen = X++ / · (λa.[[(a, True)], [(a, False)]])∗`；定理句漏 “where h′ is a right-to-left reduction. [Note: O(|range(h)| ∗n)]”。应补。
5. **第22章「左归约的一个使用示例」**（原 p39；PDF 43）：两引导句之间漏原片公式 `(((1 × a1 + 1) × a2 + 1) × · · · + 1) × an + 1`。应补。
6. **第17章「作业」**（原 p19；PDF 18）：17.1“它类似于 B”、17.2“函数 nextday，”均截断，漏“but has one constructor for each day of the week”“which given a day of the week will return the next day of the week”。应补译。
7. **第20章「外部证明与内部证明」**（原 p2；PDF 28）：“证明位于”“编写具有更强”截断，漏“external to programs”“more semantically expressive types”。应补为“证明位于程序之外”“编写类型语义表达力更强的函数”。
8. **第24章「作业 BMF 2-1」**（原 p19；PDF 64–65）：第 1 题前半句被并入标题，示例后孤悬“一个同态。”，第 2 题止于“证明 init 不是”。原片 2：“Show that init is not a homomorphism.”。应把“一个同态。”移回第 2 题句末并合并第 1 题。
9. **第25章「reverse」**（原 p6；PDF 72）：“其中”后漏 `reverse = foldr (λa r. r ++ [a]) [ ]`。应补。
10. **第24章「例：↑#」**（原 p41；PDF 67）：“当 x = y 但 f x = f y 时”与原片 “x ≠ y but f x = f y” 相反（x=y 时 ↑f 本已确定）。应改为 x ≠ y。
11. **算符被拆行错位（同一模式 4 处）**：第24章「叉积的示例用法」（原 p30/33/36；PDF 66–67）`cp`、`subs`、`(all p)◁` 三式中的 `X++ /` 均被拆成 `X ·` 加另起一行的孤立 `++/`；第28章「扩展」（原 p28；PDF 92）`mmp′ p f k = ↑/ ∘ p ◁ ∘ gen k` 下一行孤悬 `sum ∘ f*`，原片为 `↑sum◦f ∗/ ◦p ◁◦gen k`。应分别改回单一算符。
12. **第27章「弱右逆的推导」「条件线性方程」**（原 p33–36、38–39；PDF 87–88）：`f°(p, s) = [x, x]` 且下标“1 2”掉到下一行，应为 `[x₁, x₂]`；文法排成规则在前、`t::=`、`p::=` 在后，应为 `t ::= n | x | n x | t1 + t2 | p →t1; t2` 与 `p ::= t1 < t2 | t1 = t2 | ¬p | p1 ∧p2 | p1 ∨p2`。应调整顺序并恢复下标。
13. **第18章「相等测试」**（原 p20–21；PDF 23）：“当且仅当 f x y 返回 tt 时 ≡ y 可证”漏 x；原片 “when f x y returns tt if and only if x ≡ y is provable”。应为“当且仅当 x ≡ y 可证时 f x y 返回 tt”。
14. **第24章「同态的例子」**（原 p15/18；PDF 64）：`some p = ∨/ · p*` 漏“至少一个元素满足 p 则返回 True”；reverse 写作 `++ ˜/ · [·]*`、`x ⊕ ˜ y = y ⊕ x`，原片为 `˜++ / · [·]*`、`x ˜⊕ y = y ⊕ x`，波浪号位置错。应补说明并把波浪号移到算符前。

## 3. 轻微问题或可选优化

1. 推导注释英文未译，且与已译处（第16/22/24章）不统一：第16章 “{arithmetic property}”（PDF 7–8）、第24章 “{h is a homomorphism}”（PDF 63）、第25章 “{def. of insert}”“{η expansion}”“{associativity of ++}”（PDF 73–74）、第27章 “{property of right-to-left reduction}”（PDF 83–84）。
2. 第22章「复习：函数」（原 p10；PDF 38）漏译 “We shall say that f takes arguments in α and returns results in β.”；第24章「左零元」（原 p58；PDF 70）漏“对所有 a”。
3. 第19章「filter 是幂等的」（原 p7；PDF 26）`keepx =(x,refl)`、`Setℓ`、`ΣA` 粘连，应为 `keep x = ( x , refl )`、`Set ℓ`、`Σ A`（`keepx` 在 Agda 中是另一标识符）。
4. 第28章「例：最优染色问题」（原 p29；PDF 93）“k = 3, where 1 represents “Red”…”整句英文未译，“Thus,”“then”“Fusing”残留（PDF 87/90/92）；第25章（原 p17；PDF 74）“将其与 a ⊗((++) r) 匹配得到”悬空，结果挤入下句。
5. `O(n2)` 应为 `O(n²)`（PDF 45、59）；原片笔误（a1,…,a2；Horner’e rule；Honor’s Rule；aquare）照录与原片一致，可加编者注。
