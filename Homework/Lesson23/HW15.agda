module HW15 where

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

-- Chapter 23
module problem-1 where

  open import Data.List using (List; []; _∷_; _++_)

  ++-assoc : ∀ {A : Set}
      (xs ys zs : List A)
      -----------------------------------
    → (xs ++ ys) ++ zs ≡ xs ++ (ys ++ zs)
  ++-assoc [] ys zs = refl
  ++-assoc (x ∷ xs) ys zs = cong (λ t → x ∷ t) (++-assoc xs ys zs)

  -- tips: to input the superscript l (ˡ), type \^l and use your
  --       TAB key to select it.
  --       (Or arrow keys ← → if you use other extensions.)
  ++-identityˡ : ∀ {A : Set}
      (xs : List A)
      -------------
    → [] ++ xs ≡ xs
  ++-identityˡ xs = refl

  -- you might have already guessed it: type \^r for superscript r (ʳ)
  -- again, use your TAB key to select it. 
  ++-identityʳ : ∀ {A : Set}
      (xs : List A)
    → xs ++ [] ≡ xs
  ++-identityʳ [] = refl
  ++-identityʳ (x ∷ xs) = cong (λ t → x ∷ t) (++-identityʳ xs)

module problem-2 where

  open import Data.List using (List; []; _∷_; _++_; foldr)

  -- tips: to input ⊗, type \ox
  foldr-++ : ∀ {A : Set}
      (_⊗_ : A → A → A)
      (e : A)
      (xs ys : List A)
      -----------------------------
    → foldr _⊗_ e (xs ++ ys)
    ≡ foldr _⊗_ (foldr _⊗_ e ys) xs
  foldr-++ _⊗_ e [] ys = refl
  foldr-++ _⊗_ e (x ∷ xs) ys = cong (λ t → x ⊗ t) (foldr-++ _⊗_ e xs ys)

module problem-3 (
    -- We postulate extensional equality of functions as a parameter to modules.
    extensionality : ∀ {A : Set} {B : A → Set}
        {f g : (x : A) → B x}
      → ((x : A) → f x ≡ g x)
        ---------------------
      → f ≡ g
  ) where

  open import Data.List using (List; []; _∷_; _++_)

  reverse : ∀ {A : Set} → List A → List A
  reverse []       = []
  reverse (x ∷ xs) = reverse xs ++ (x ∷ [])

  -- hint: you might want to introduce an extra lemma to prove this.
  helper : ∀ {A : Set} → (x : A) (ys : List A)
           → reverse (ys ++ (x ∷ [])) ≡ x ∷ reverse (ys)
  helper x [] = refl
  helper x (y ∷ ys) = cong (λ t → t ++ (y ∷ [])) (helper x ys)

  ri-lemma : ∀ {A : Set} → (l : List A) → reverse (reverse l) ≡ l
  ri-lemma [] = refl
  ri-lemma (x ∷ xs) =
    begin
      reverse (reverse (x ∷ xs))
    ≡⟨⟩
      reverse (reverse xs ++ (x ∷ []))
    ≡⟨ helper x (reverse xs) ⟩
      x ∷ reverse (reverse xs)
    ≡⟨ cong (λ t → x ∷ t) (ri-lemma xs) ⟩
      x ∷ xs
    ∎

  reverse-involutive : ∀ {A : Set} → reverse {A} ∘ reverse {A} ≡ id
  reverse-involutive = extensionality ri-lemma

  -- bonus: fast-reverse-involutive
  -- this is only for practice, not part of the homework this week

  -- fast-reverse : ∀ {A : Set} → List A → List A
  -- fast-reverse = helper []
  --   module FastReverse where
  --   helper : ∀ {A : Set} → List A → List A → List A
  --   helper res []       = res
  --   helper res (x ∷ xs) = helper (x ∷ res) xs

  -- fast-reverse-involutive : ∀ {A : Set}
  --   → fast-reverse {A} ∘ fast-reverse {A} ≡ id
  -- fast-reverse-involutive = ?
