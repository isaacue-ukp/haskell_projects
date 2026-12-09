{-# OPTIONS --cubical --guardedness #-}

module Horner'sRule where

-- ============================================================
-- 第 22 章 BMF（Bird-Meertens Formalism）的 Agda 实现
-- + 作业 BMF 1-1（第 54 页）：Horner 规则的证明
--
-- Part 1 保留了模板里的 𝕃：把列表 monoid 的定律
--        （结合律、左右单位元、以及 trunc）直接作为构造子，
--        这是 "internal / 商类型" 的视角，适合定义映射与 reduce。
--
-- Part 2 在普通的 List 上实现第 22 章的 BMF 组合子，并完成作业。
--        作业的证明要对列表结构做归纳（tails、foldl 依赖具体的
--        列表结构），所以用 List 是合适的层面；𝕃 上的完整证明需要
--        额外的不变量，不属于本题。
-- ============================================================


-- ============================================================
-- Part 1:  𝕃 — the internal (quotient) view of lists
--          (the template given with Lesson 22)
-- ============================================================
module Internal where

  open import Cubical.Foundations.Prelude
  open import Agda.Primitive using (Level)

  infixr 5 _⧺_

  data 𝕃 {ℓ : Level} (A : Set ℓ) : Set ℓ where
    [] : 𝕃 A
    [_] : A → 𝕃 A
    _⧺_ : 𝕃 A → 𝕃 A → 𝕃 A

    assoc : (x y z : 𝕃 A) → (x ⧺ y) ⧺ z ≡ x ⧺ (y ⧺ z)
    unitL : (x : 𝕃 A) → [] ⧺ x ≡ x
    unitR : (x : 𝕃 A) → x ⧺ [] ≡ x
    trunc : isSet (𝕃 A)

  𝐾 : ∀ {ℓ ℓ'} {A : Set ℓ} {B : Set ℓ'} → (a : A) (b : B) → A
  𝐾 a _ = a

  infixl 4 _*_
  _*_ : ∀ {ℓ ℓ'} {A : Set ℓ} {B : Set ℓ'} 
        → (f : A → B) → 𝕃 A → 𝕃 B
  _ * [] = []
  f * [ x ] = [ f x ]
  f * l ⧺ r = (f * l) ⧺ (f * r)
  f * assoc l m r i = assoc (f * l) (f * m) (f * r) i
  f * unitL l i = unitL (f * l) i
  f * unitR l i = unitR (f * l) i
  f * (trunc l r p q i j) =
    trunc (f * l) (f * r)
      (cong (λ z → f * z) p)
      (cong (λ z → f * z) q) i j

  reduce : ∀ {ℓ} {A : Set ℓ}
    → (e : A)
    → (op : A → A → A)
    → ((x y z : A)
        → op (op x y) z ≡ op x (op y z))
    → ((x : A) → op e x ≡ x)
    → ((x : A) → op x e ≡ x)
    → isSet A
    → 𝕃 A → A
  reduce {A = A} e op assoc-op unitL-op unitR-op setA = go
    where
      go : 𝕃 A → A

      go [] = e
      go [ a ] = a
      go (x ⧺ y) = op (go x) (go y)

      go (assoc x y z i) =
        assoc-op (go x) (go y) (go z) i

      go (unitL x i) =
        unitL-op (go x) i

      go (unitR x i) =
        unitR-op (go x) i

      go (trunc x y p q i j) =
        setA (go x) (go y)
          (cong go p) (cong go q) i j

-- ============================================================
-- Part 2:  BMF on ordinary lists + Homework BMF 1-1
-- ============================================================

module BMF where

  open import Cubical.Foundations.Prelude
  open import Cubical.Data.List.Base
  open import Cubical.Data.List.Properties

  -- ============================================================
  -- 1. Monoid structure
  -- ============================================================

  record IsMonoid {ℓ} (A : Type ℓ) (_⊕_ : A → A → A) (e : A) : Type ℓ where
    field
      assoc     : (x y z : A) → (x ⊕ y) ⊕ z ≡ x ⊕ (y ⊕ z)
      identityˡ : (x : A) → e ⊕ x ≡ x
      identityʳ : (x : A) → x ⊕ e ≡ x

  -- ============================================================
  -- 2. reduce  ( ⊕/ )
  --    ⊕/[a₁,…,aₙ] = a₁ ⊕ … ⊕ aₙ
  --    ⊕/[] = id⊕,  ⊕/[a] = a,  ⊕/(x ++ y) = (⊕/x) ⊕ (⊕/y)
  --    IsMonoid 提供结合律与单位元，保证这个 homomorphism 良定义
  -- ============================================================

  reduce : ∀ {ℓ} {A : Type ℓ} (_⊕_ : A → A → A) (e : A)
         → IsMonoid A _⊕_ e → List A → A
  reduce _⊕_ e m [] = e
  reduce _⊕_ e m (x ∷ []) = x
  reduce _⊕_ e m (x ∷ y ∷ ys) = x ⊕ reduce _⊕_ e m (y ∷ ys)

  reduce-∷ : ∀ {ℓ} {A : Type ℓ} {_⊕_ : A → A → A} {e : A}
    (m : IsMonoid A _⊕_ e) (x : A) (xs : List A)
    → reduce _⊕_ e m (x ∷ xs) ≡ x ⊕ reduce _⊕_ e m xs
  reduce-∷ m x [] = sym (IsMonoid.identityʳ m x)
  reduce-∷ m x (y ∷ ys) = refl

  reduce-++ : ∀ {ℓ} {A : Type ℓ} {_⊕_ : A → A → A} {e : A}
    (m : IsMonoid A _⊕_ e) (xs ys : List A)
    → reduce _⊕_ e m (xs ++ ys)
    ≡ reduce _⊕_ e m xs ⊕ reduce _⊕_ e m ys
  reduce-++ {_⊕_ = _⊕_} {e} m [] ys = sym (IsMonoid.identityˡ m (reduce _⊕_ e m ys))
  reduce-++ {_⊕_ = _⊕_} {e} m (x ∷ xs) ys =
      reduce _⊕_ e m (x ∷ xs ++ ys)
        ≡⟨ reduce-∷ m x (xs ++ ys) ⟩
      x ⊕ reduce _⊕_ e m (xs ++ ys)
        ≡⟨ cong (x ⊕_) (reduce-++ m xs ys) ⟩
      x ⊕ (reduce _⊕_ e m xs ⊕ reduce _⊕_ e m ys)
        ≡⟨ sym (IsMonoid.assoc m x (reduce _⊕_ e m xs) (reduce _⊕_ e m ys)) ⟩
      (x ⊕ reduce _⊕_ e m xs) ⊕ reduce _⊕_ e m ys
        ≡⟨ cong (_⊕ reduce _⊕_ e m ys) (sym (reduce-∷ m x xs)) ⟩
      reduce _⊕_ e m (x ∷ xs) ⊕ reduce _⊕_ e m ys
    ∎

  reduce-snoc : ∀ {ℓ} {A : Type ℓ} {_⊕_ : A → A → A} {e : A}
    (m : IsMonoid A _⊕_ e) (xs : List A) (a : A)
    → reduce _⊕_ e m (xs ++ [ a ]) ≡ reduce _⊕_ e m xs ⊕ a
  reduce-snoc m xs a = reduce-++ m xs [ a ]

  -- ============================================================
  -- 3. inits / tails / segs / accumulations
  --    inits [a₁,…,aₙ] = [[], [a₁], [a₁,a₂], …, [a₁,…,aₙ]]
  --    tails [a₁,…,aₙ] = [[a₁,…,aₙ], [a₂,…,aₙ], …, [aₙ], []]
  --    segs = ++/ · tails* · inits
  --    scanl = (⊕→//e) 左扫描（accumulation）
  --    scanr = (⊕←//e) 右扫描
  -- ============================================================

  inits : ∀ {ℓ} {A : Type ℓ} → List A → List (List A)
  inits [] = [] ∷ []
  inits (x ∷ xs) = [] ∷ map (x ∷_) (inits xs)

  tails : ∀ {ℓ} {A : Type ℓ} → List A → List (List A)
  tails [] = [] ∷ []
  tails (x ∷ xs) = (x ∷ xs) ∷ tails xs

  flatten : ∀ {ℓ} {A : Type ℓ} → List (List A) → List A
  flatten = foldr _++_ []

  segs : ∀ {ℓ} {A : Type ℓ} → List A → List (List A)
  segs xs = flatten (map tails (inits xs))

  scanl : ∀ {ℓ ℓ'} {A : Type ℓ} {B : Type ℓ'} → (B → A → B) → B → List A → List B
  scanl f e xs = map (foldl f e) (inits xs)

  scanr : ∀ {ℓ ℓ'} {A : Type ℓ} {B : Type ℓ'} → (A → B → B) → B → List A → List B
  scanr f e xs = map (foldr f e) (tails xs)

  -- ============================================================
  -- 4. Homework BMF 1-1 (page 54)
  --
  --    (2) (a⊕b)⊗c ≡ (a⊗c)⊕(b⊗c)   <=>   (⊗c)·⊕/ ≡ ⊕/·(⊗c)*
  --                                        （在所有非空表上）
  --    (3) f = ⊕/·⊗/ *·tails 满足
  --        f [] = e⊗
  --        f (xs ++ [a]) = (f xs ⊗ a) ⊕ e⊗
  --    (1) Horner 规则：
  --        ⊕/·⊗/ *·tails ≡ foldl (λ a b → (a⊗b)⊕e⊗) e⊗
  -- ============================================================

  R-Dist : ∀ {ℓ} {A : Type ℓ} (_⊕_ _⊗_ : A → A → A) → Type ℓ
  R-Dist {A = A} _⊕_ _⊗_ = (a b c : A) → (a ⊕ b) ⊗ c ≡ (a ⊗ c) ⊕ (b ⊗ c)

  PromotionLaw : ∀ {ℓ} {A : Type ℓ} (_⊕_ : A → A → A) (e : A)
    (m : IsMonoid A _⊕_ e) (_⊗_ : A → A → A) → Type ℓ
  PromotionLaw {A = A} _⊕_ e m _⊗_ =
    (c : A) (x : A) (xs : List A)
    → reduce _⊕_ e m (x ∷ xs) ⊗ c ≡ reduce _⊕_ e m (map (_⊗ c) (x ∷ xs))

  -- (2) R-Dist  ==>  promotion law（对非空表 x ∷ xs 归纳）
  promotion : ∀ {ℓ} {A : Type ℓ} {_⊕_ : A → A → A} {e : A}
    (m : IsMonoid A _⊕_ e) {_⊗_ : A → A → A}
    (d : R-Dist _⊕_ _⊗_) (c : A) (x : A) (xs : List A)
    → reduce _⊕_ e m (x ∷ xs) ⊗ c ≡ reduce _⊕_ e m (map (_⊗ c) (x ∷ xs))
  promotion m d c x [] = refl
  promotion {_⊕_ = _⊕_} {e} m {_⊗_} d c x (y ∷ ys) =
      reduce _⊕_ e m (x ∷ y ∷ ys) ⊗ c
        ≡⟨⟩
      (x ⊕ reduce _⊕_ e m (y ∷ ys)) ⊗ c
        ≡⟨ d x (reduce _⊕_ e m (y ∷ ys)) c ⟩
      (x ⊗ c) ⊕ (reduce _⊕_ e m (y ∷ ys) ⊗ c)
        ≡⟨ cong ((x ⊗ c) ⊕_) (promotion m d c y ys) ⟩
      (x ⊗ c) ⊕ reduce _⊕_ e m (map (_⊗ c) (y ∷ ys))
        ≡⟨⟩
      reduce _⊕_ e m (map (_⊗ c) (x ∷ y ∷ ys))
    ∎

  -- (2') promotion law  ==>  R-Dist（取两项的表 [a,b] 即得）
  rdist-from-promotion : ∀ {ℓ} {A : Type ℓ} {_⊕_ : A → A → A} {e : A}
    (m : IsMonoid A _⊕_ e) {_⊗_ : A → A → A}
    (pro : PromotionLaw _⊕_ e m _⊗_) → R-Dist _⊕_ _⊗_
  rdist-from-promotion m pro a b c = pro c a [ b ]

  module Horner
    {ℓ} {A : Type ℓ}
    (_⊕_ : A → A → A) (e⊕ : A) (m⊕ : IsMonoid A _⊕_ e⊕)
    (_⊗_ : A → A → A) (e⊗ : A) (m⊗ : IsMonoid A _⊗_ e⊗)
    (rdist : R-Dist _⊕_ _⊗_)
    where

    ⊕/ : List A → A
    ⊕/ = reduce _⊕_ e⊕ m⊕

    ⊗/ : List A → A
    ⊗/ = reduce _⊗_ e⊗ m⊗

    -- Horner 的"一步"：a ⊙ b = (a ⊗ b) ⊕ e⊗
    _⊙_ : A → A → A
    a ⊙ b = (a ⊗ b) ⊕ e⊗

    -- 作业中的 f = ⊕/·⊗/ *·tails
    f : List A → A
    f xs = ⊕/ (map ⊗/ (tails xs))

    -- tails (xs ++ [a]) = map (_++ [a]) (tails xs) ++ [[]]
    tails-snoc : (xs : List A) (a : A)
      → tails (xs ++ [ a ]) ≡ map (_++ [ a ]) (tails xs) ++ [ [] ]
    tails-snoc [] a = refl
    tails-snoc (x ∷ xs) a = cong (((x ∷ xs) ++ [ a ]) ∷_) (tails-snoc xs a)

    ⊗-snoc : (xs : List A) (a : A) → ⊗/ (xs ++ [ a ]) ≡ ⊗/ xs ⊗ a
    ⊗-snoc xs a = reduce-snoc m⊗ xs a

    map-tails-snoc : (xs : List A) (a : A)
      → map ⊗/ (tails (xs ++ [ a ]))
      ≡ map (_⊗ a) (map ⊗/ (tails xs)) ++ [ e⊗ ]
    map-tails-snoc xs a =
        map ⊗/ (tails (xs ++ [ a ]))
          ≡⟨ cong (map ⊗/) (tails-snoc xs a) ⟩
        map ⊗/ (map (_++ [ a ]) (tails xs) ++ [ [] ])
          ≡⟨ sym (map++ ⊗/ (map (_++ [ a ]) (tails xs)) [ [] ]) ⟩
        map ⊗/ (map (_++ [ a ]) (tails xs)) ++ map ⊗/ [ [] ]
          ≡⟨ cong (_++ [ e⊗ ]) step ⟩
        map (_⊗ a) (map ⊗/ (tails xs)) ++ [ e⊗ ]
        ∎
      where
      step : map ⊗/ (map (_++ [ a ]) (tails xs))
           ≡ map (_⊗ a) (map ⊗/ (tails xs))
      step =
          map ⊗/ (map (_++ [ a ]) (tails xs))
            ≡⟨ map-∘ ⊗/ (_++ [ a ]) (tails xs) ⟩
          map (λ s → ⊗/ (s ++ [ a ])) (tails xs)
            ≡⟨ cong (λ g → map g (tails xs)) (funExt (λ s → ⊗-snoc s a)) ⟩
          map (λ s → ⊗/ s ⊗ a) (tails xs)
            ≡⟨ sym (map-∘ (_⊗ a) ⊗/ (tails xs)) ⟩
          map (_⊗ a) (map ⊗/ (tails xs))
        ∎

    -- promotion applied to the non-empty list  map ⊗/ (tails xs)
    promotion-tails : (xs : List A) (a : A)
      → ⊕/ (map (_⊗ a) (map ⊗/ (tails xs))) ≡ f xs ⊗ a
    promotion-tails [] a = sym (promotion m⊕ rdist a e⊗ [])
    promotion-tails (x ∷ xs) a =
      sym (promotion m⊕ rdist a (⊗/ (x ∷ xs)) (map ⊗/ (tails xs)))

    -- 作业 (3)：f 满足的两个方程
    f-[] : f [] ≡ e⊗
    f-[] = refl

    -- 作业 (3)：f (xs ++ [a]) = f xs ⊙ a
    f-snoc : (xs : List A) (a : A) → f (xs ++ [ a ]) ≡ (f xs ⊗ a) ⊕ e⊗
    f-snoc xs a =
        f (xs ++ [ a ])
          ≡⟨ cong ⊕/ (map-tails-snoc xs a) ⟩
        ⊕/ (map (_⊗ a) (map ⊗/ (tails xs)) ++ [ e⊗ ])
          ≡⟨ reduce-++ m⊕ (map (_⊗ a) (map ⊗/ (tails xs))) [ e⊗ ] ⟩
        ⊕/ (map (_⊗ a) (map ⊗/ (tails xs))) ⊕ e⊗
          ≡⟨ cong (_⊕ e⊗) (promotion-tails xs a) ⟩
        (f xs ⊗ a) ⊕ e⊗
      ∎

    foldl-snoc : (s : A) (xs : List A) (a : A)
      → foldl _⊙_ s (xs ++ [ a ]) ≡ foldl _⊙_ s xs ⊙ a
    foldl-snoc s [] a = refl
    foldl-snoc s (x ∷ xs) a = foldl-snoc (s ⊙ x) xs a

    -- 作业 (1)：Horner 规则
    --   f 与 foldl _⊙_ e⊗ 都满足同样的两个递推方程
    --   （f-[]/f-snoc，以及 foldl 的 cons/snoc 方程），
    --   因此二者相等。这里对 reverse xs 归纳，即从右向左归纳。
    horner : (xs : List A) → f xs ≡ foldl _⊙_ e⊗ xs
    horner xs = subst (λ zs → f zs ≡ foldl _⊙_ e⊗ zs) (rev-rev xs) (goal (rev xs))
      where
      goal : (ys : List A) → f (rev ys) ≡ foldl _⊙_ e⊗ (rev ys)
      goal [] = f-[]
      goal (y ∷ ys) =
          f (rev (y ∷ ys))
            ≡⟨⟩
          f (rev ys ++ [ y ])
            ≡⟨ f-snoc (rev ys) y ⟩
          f (rev ys) ⊙ y
            ≡⟨ cong (_⊙ y) (goal ys) ⟩
          foldl _⊙_ e⊗ (rev ys) ⊙ y
            ≡⟨ sym (foldl-snoc e⊗ (rev ys) y) ⟩
          foldl _⊙_ e⊗ (rev ys ++ [ y ])
            ≡⟨⟩
          foldl _⊙_ e⊗ (rev (y ∷ ys))
        ∎

    horner-rule : (λ xs → ⊕/ (map ⊗/ (tails xs))) ≡ foldl _⊙_ e⊗
    horner-rule = funExt horner

-- ============================================================
-- 5. 具体实例：自然数上的 + 和 ·，验证 Horner 规则确实在"算数"
-- ============================================================
module Example where

  open import Cubical.Foundations.Prelude
  open import Cubical.Data.List.Base
  open import Cubical.Data.Nat.Base
  open import Cubical.Data.Nat.Properties

  m+ : BMF.IsMonoid ℕ _+_ 0
  m+ = record
    { assoc     = λ x y z → sym (+-assoc x y z)
    ; identityˡ = λ x → refl
    ; identityʳ = +-zero
    }

  m· : BMF.IsMonoid ℕ _·_ 1
  m· = record
    { assoc     = λ x y z → sym (·-assoc x y z)
    ; identityˡ = ·-identityˡ
    ; identityʳ = ·-identityʳ
    }

  rdist : BMF.R-Dist _+_ _·_
  rdist a b c = sym (·-distribʳ a b c)

  open BMF.Horner _+_ 0 m+ _·_ 1 m· rdist

  -- f [1,2,3] = (1·2·3) + (2·3) + 3 + 1 = 16
  test-f : f (1 ∷ 2 ∷ 3 ∷ []) ≡ 16
  test-f = refl

  -- 右边的 Horner 形式: ((1·1+1)·2+1)·3+1 = 16
  test-fold : foldl _⊙_ 1 (1 ∷ 2 ∷ 3 ∷ []) ≡ 16
  test-fold = refl

  -- 定理的直接应用
  test-horner : f (1 ∷ 2 ∷ 3 ∷ []) ≡ foldl _⊙_ 1 (1 ∷ 2 ∷ 3 ∷ [])
  test-horner = horner (1 ∷ 2 ∷ 3 ∷ [])
