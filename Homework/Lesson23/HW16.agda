module HW16 where

-- How to type those Unicode characters:
-- →   \->
-- ≡   \==
-- ≢   \==n
-- ⟨   \<
-- ⟩   \>
-- ∎   \qed
-- ∘   \o
-- ∷   \::
-- ℕ   \bN
-- ⊕   \o+
-- ⊗   \ox
-- ˡ   \^l       (use your TAB key to select between candidates)
-- ʳ   \^r       (use your TAB key to select between candidates)
-- ⁺   \^+
-- ₁   \_1
-- ×   \x
-- ∀   \all
-- Σ   \Sigma
-- ∃   \ex
-- ⊆   \subseteq
-- ≤   \le
-- ⊔   \sqcup
-- ¬   \neg
-- ⊥   \bot
-- ∈   \in
-- ∞    \inf

import Relation.Binary.PropositionalEquality as Eq
open Eq using (_≡_; _≢_; refl; trans; sym; cong; cong-app; subst)
open Eq.≡-Reasoning using (begin_; step-≡-⟩; step-≡-∣; _∎)
open import Function using (id; _∘_)

module semigroup where
  record IsSemigroup {A : Set} (_⊕_ : A → A → A) : Set where
    field assoc : ∀ x y z → (x ⊕ y) ⊕ z ≡ x ⊕ (y ⊕ z)

  open IsSemigroup public

  open import Data.Nat using (_+_)
  open import Data.Nat.Properties using (+-assoc)
  ℕ-add-is-semigroup : IsSemigroup _+_
  ℕ-add-is-semigroup .assoc = +-assoc

  open import Data.Nat using (_⊔_)
  open import Data.Nat.Properties using (⊔-assoc)
  ℕ-⊔-is-semigroup : IsSemigroup _⊔_
  ℕ-⊔-is-semigroup .assoc = ⊔-assoc

  open import Data.List using (List; _++_; [])
  open import Data.List.Properties using (++-assoc)
  List-++-is-semigroup : ∀ {A : Set} → IsSemigroup {List A} _++_
  List-++-is-semigroup .assoc = ++-assoc

open semigroup

module monoid where
  record IsMonoid {A : Set} (e : A) (_⊕_ : A → A → A) : Set where
    field
      is-semigroup : IsSemigroup _⊕_
      identityˡ : ∀ x → e ⊕ x ≡ x
      identityʳ : ∀ x → x ⊕ e ≡ x

  open IsMonoid public

  open import Data.Nat using (_+_)
  open import Data.Nat.Properties using (+-identityˡ; +-identityʳ)
  ℕ-add-is-monoid : IsMonoid 0 _+_
  ℕ-add-is-monoid .is-semigroup = ℕ-add-is-semigroup
  ℕ-add-is-monoid .identityˡ = +-identityˡ
  ℕ-add-is-monoid .identityʳ = +-identityʳ

  open import Data.Nat using (_⊔_)
  open import Data.Nat.Properties using (⊔-identityˡ; ⊔-identityʳ)
  ℕ-⊔-is-monoid : IsMonoid 0 _⊔_
  ℕ-⊔-is-monoid .is-semigroup = ℕ-⊔-is-semigroup
  ℕ-⊔-is-monoid .identityˡ = ⊔-identityˡ
  ℕ-⊔-is-monoid .identityʳ = ⊔-identityʳ

  open import Data.List using (List; _++_; [])
  open import Data.List.Properties using (++-identityˡ; ++-identityʳ)
  List-++-is-monoid : ∀ {A : Set} → IsMonoid {List A} [] _++_
  List-++-is-monoid .is-semigroup = List-++-is-semigroup
  List-++-is-monoid .identityˡ = ++-identityˡ
  List-++-is-monoid .identityʳ = ++-identityʳ

open monoid

module MSS (
    extensionality : ∀ {A : Set} {B : A → Set}
        {f g : (x : A) → B x}
      → ((x : A) → f x ≡ g x)
        ---------------------
      → f ≡ g
  ) where

  open import Data.Nat using (ℕ; _+_; zero; suc; _⊔_)
  open import Data.List using (List; []; _∷_; [_]; _++_; foldl; foldr; map)
  
  -- The list scans in the standard library uses non-empty lists (List⁺) to
  -- encode the fact that their results are always non-empty.
  open Data.List using (scanl; scanr)
  open import Data.List.NonEmpty using (List⁺; _∷_; toList)

  -- You may also switch to the old version by uncommenting the line below
  -- (and commenting the two lines above).

  -- open import Data.List.Base using (scanl; scanr)

  inits : ∀ {A : Set} → List A → List (List A)
  inits = scanl _++_ [] ∘ map [_]

  tails : ∀ {A : Set} → List A → List (List A)
  tails = scanr _++_ [] ∘ map [_]

  concat : ∀ {A : Set} → List (List A) → List A
  concat = foldr _++_ []

  segs : ∀ {A : Set} → List A → List (List A)
  segs = concat ∘ map tails ∘ inits

  sum : List ℕ → ℕ
  sum = foldr _+_ 0

  maximum : List ℕ → ℕ
  maximum = foldr _⊔_ 0

  mss : List ℕ → ℕ
  mss = maximum ∘ map sum ∘ segs

  -- Did you know there are plenty of useful theorems in the standard library?
  open import Data.Nat.Properties using (+-distribˡ-⊔; +-distribʳ-⊔)
  -- +-distribˡ-⊔ : ∀ x y z → x + (y ⊔ z) ≡ (x + y) ⊔ (x + z)
  -- +-distribʳ-⊔ : ∀ z x y → (x ⊔ y) + z ≡ (x + z) ⊔ (y + z)

  _⊙_ : ℕ → ℕ → ℕ
  a ⊙ b = (a + b) ⊔ 0

  mss-fast : List ℕ → ℕ
  mss-fast = maximum ∘ scanl _⊙_ 0

  -- For simplicity, we prove this on ℕ so that we can enjoy ⊔ and its properties.
  -- If you seriously think about it, when every element in a list is non-negative,
  -- its MSS will trivially be sum of all elements.
  -- Please do not take advantage of this unfortunate fact.

  -- If you insist on being serious, take a look at the bonus below.
  -- You are certainly allowed to prove the bonus version instead of the simplified
  -- version on ℕ.

  max-sum-++ : ∀ xs ys → maximum (map sum (xs ++ ys))
                        ≡ maximum (map sum xs) ⊔ maximum (map sum ys)
  max-sum-++ [] ys = refl
  max-sum-++ (x ∷ xs) ys =
    begin
      maximum (map sum ((x ∷ xs) ++ ys))
    ≡⟨⟩
      sum x ⊔ maximum (map sum (xs ++ ys))
    ≡⟨ cong (sum x ⊔_) (max-sum-++ xs ys) ⟩
      sum x ⊔ (maximum (map sum xs) ⊔ maximum (map sum ys))
    ≡⟨ sym (assoc ℕ-⊔-is-semigroup (sum x) (maximum (map sum xs)) (maximum (map sum ys))) ⟩
      (sum x ⊔ maximum (map sum xs)) ⊔ maximum (map sum ys)
    ≡⟨⟩
      maximum (map sum (x ∷ xs)) ⊔ maximum (map sum ys)
    ∎

  promotion : ∀ xss → maximum (map sum (concat (map tails xss)))
                    ≡ maximum (map (maximum ∘ map sum ∘ tails) xss)
  promotion [] = refl
  promotion (xs ∷ xss) =
    begin
      maximum (map sum (concat (map tails (xs ∷ xss))))
    ≡⟨⟩
      maximum (map sum (tails xs ++ concat (map tails xss)))
    ≡⟨ max-sum-++ (tails xs) (concat (map tails xss)) ⟩
      maximum (map sum (tails xs)) ⊔ maximum (map sum (concat (map tails xss)))
    ≡⟨ cong (maximum (map sum (tails xs)) ⊔_) (promotion xss) ⟩
      maximum (map sum (tails xs)) ⊔ maximum (map (maximum ∘ map sum ∘ tails) xss)
    ≡⟨⟩
      maximum (map (maximum ∘ map sum ∘ tails) (xs ∷ xss))
    ∎

  horner : ∀ xs → maximum (map sum (tails xs)) ≡ foldl _⊙_ 0 xs
  horner [] = refl
  horner (x ∷ xs) = horner-acc x xs
    where
    combine : ∀ a b s m → (a + (b + s)) ⊔ ((b + s) ⊔ m)
                        ≡ (((a ⊔ 0) + b) + s) ⊔ m
    combine a b s m =
      begin
        (a + (b + s)) ⊔ ((b + s) ⊔ m)
      ≡⟨ sym (assoc ℕ-⊔-is-semigroup (a + (b + s)) (b + s) m) ⟩
        ((a + (b + s)) ⊔ (b + s)) ⊔ m
      ≡⟨ cong (_⊔ m) (sym (+-distribʳ-⊔ (b + s) a 0)) ⟩
        ((a ⊔ 0) + (b + s)) ⊔ m
      ≡⟨ cong (_⊔ m) (sym (assoc ℕ-add-is-semigroup (a ⊔ 0) b s)) ⟩
        (((a ⊔ 0) + b) + s) ⊔ m
      ∎

    horner-acc : ∀ a ys → maximum (map sum (tails (a ∷ ys)))
                        ≡ foldl _⊙_ (a ⊔ 0) ys
    horner-acc a [] = cong (_⊔ 0) (identityʳ ℕ-add-is-monoid a)
    horner-acc a (b ∷ ys) =
      trans (combine a b _ _) (horner-acc ((a ⊔ 0) + b) ys)

  foldl-snoc : ∀ a xs x → foldl _⊙_ a (xs ++ [ x ]) ≡ (foldl _⊙_ a xs ⊙ x)
  foldl-snoc a [] x = refl
  foldl-snoc a (y ∷ ys) x = foldl-snoc (a ⊙ y) ys x

  acc-lemma : ∀ ys xs → map (foldl _⊙_ 0) (scanl _++_ ys (map [_] xs))
                      ≡ scanl _⊙_ (foldl _⊙_ 0 ys) xs
  acc-lemma ys [] = refl
  acc-lemma ys (x ∷ xs) =
    cong (foldl _⊙_ 0 ys ∷_)
      (trans (acc-lemma (ys ++ [ x ]) xs)
             (cong (λ a → scanl _⊙_ a xs) (foldl-snoc 0 ys x)))

  derivation-alt : ∀ xs → mss xs ≡ mss-fast xs
  derivation-alt xs =
    begin
      mss xs
    ≡⟨ promotion (inits xs) ⟩
      maximum (map (maximum ∘ map sum ∘ tails) (inits xs))
    ≡⟨ cong (λ f → maximum (map f (inits xs))) (extensionality horner) ⟩
      maximum (map (foldl _⊙_ 0) (inits xs))
    ≡⟨ cong maximum (acc-lemma [] xs) ⟩
      mss-fast xs
    ∎

  derivation : mss ≡ mss-fast
  derivation = extensionality derivation-alt

  -- note: it is possible to avoid extensionality and instead prove the following
  --
  -- derivation-alt : ∀ xs → mss xs ≡ mss-fast xs
  -- derivation-alt = ?
  --
  -- In fact, this version should be slightly easier to write, since it (generally)
  -- produces better error messages. If you want to follow this route, go ahead and
  -- prove the above 'derivation-alt', and uncomment the following:
  --
  -- derivation : mss ≡ mss-fast
  -- derivation = extensionality derivation-alt

  -- bonus(hard): try to prove the same result for integers (instead of naturals)
  --
  -- Our effort is futile if every element in the list is non-negative, because
  -- the MSS will always be the sum of all elements. However, it is not trivial
  -- to prove the same result for integers, because 'maximum []' is usually defined
  -- as negative infinity (-∞), which is not an integer.
  --
  -- However, we can extend integers (ℤ) to ℤ∞ as follows:
  --
  --   data ℤ∞ : Set where
  --     fin : ℤ → ℤ∞
  --     -∞ : ℤ∞
  --
  -- and replace 0 with -∞ in 'maximum'. Now you should be able to prove the result.
  -- You will need to define operations like '_+_' and '_⊔_', and prove lemmas like
  -- '+-distribʳ-⊔' all by yourself, which, if you ask me, is not the most pleasant
  -- way to spend your afternoon.

  -- bonus(hard): try to prove the correctness of 'mss' and 'mss-fast'
  --
  -- We have this "segment" relation (you may come up with better definitions):
  --
  --   open import Data.List using (take; drop)
  --   infix 4 _⊆_
  --   data _⊆_ {A : Set} (xs : List A) (ys : List A) : Set where
  --     segment : ∀ m n → take m (drop n ys) ≡ xs → xs ⊆ ys
  --
  -- We also have the "less than" relation:
  --
  --   open import Data.Nat using (_≤_)
  --
  -- which is defined as follows in the standard library:
  --
  --   infix 4 _≤_
  --   data _≤_ : ℕ → ℕ → Set where
  --     z≤n : ∀ {n}                 → zero  ≤ n
  --     s≤s : ∀ {m n} (m≤n : m ≤ n) → suc m ≤ suc n
  --
  -- 'mss' is proven to be correct if we can prove the following two theorems:
  --
  --   open import Data.Product using (_×_; ∃-syntax)
  --   mss-is-max : ∀ {xs ys} → ys ⊆ xs → sum ys ≤ mss xs
  --   mss-exists : ∀ {xs} → ∃[ ys ] ys ⊆ xs × sum ys ≡ mss xs

ss : (x : Nat) → y : Nat
ss x = ?