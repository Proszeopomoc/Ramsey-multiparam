import RamseyCore.Ext656
import RamseyCore.Exact

/-!
  Katalog McKaya grafów (4,4) na 15, 16 i 17 wierzchołkach w Lean (Claude, 31.12.2026; dane: users.cecs.anu.edu.au/~bdm/data,
  pobrane przez workflow `pobierz_r44`, sha256 zgodne). Lean 4 core.

  * `r44_rozmiary`: 640, 2 i 1 grafów; `r44_dobre`: każdy z 643 jest grafem (4,4) (bez K4 w obu kolorach).
  * `nierozsz c n`: sprawdzenie, że żadne dołożenie wierzchołka do c nie daje grafu (4,4); `nierozsz_ok`: jego poprawność (dowód):
    dla każdego wyboru krawędzi nowego wierzchołka (funkcja f) istnieje czerwony trójkąt z f = prawda albo niebieski z f = fałsz,
    czyli czerwona albo niebieska K4 przez nowy wierzchołek.
  * `r44_15_nierozsz`: wszystkie grafy (4,4,15) poza sześcioma (numery 379, 434, 471, 473, 491, 535) są nierozszerzalne
    (GPT oszacował „co najmniej 608” z dwóch grafów (4,4,16); dokładnie jest 634). Nie zakłada się kompletności katalogu:
    twierdzenie mówi o tych konkretnych 640 grafach.
-/

namespace RamseyCore

open RamseyCore.Ext656 (g6col)

def r44s15 : String := include_str "../r44/r44_15.g6"
def r44s16 : String := include_str "../r44/r44_16.g6"
def r44s17 : String := include_str "../r44/r44_17.g6"
def linie (s : String) : Array String := ((s.splitOn "\n").filter (· ≠ "")).toArray
def g15 (i : Nat) : Nat → Nat → Bool := g6col ((linie r44s15).getD i "").toUTF8
def g16 (i : Nat) : Nat → Nat → Bool := g6col ((linie r44s16).getD i "").toUTF8
def g17 (i : Nat) : Nat → Nat → Bool := g6col ((linie r44s17).getD i "").toUTF8

theorem r44_rozmiary : (linie r44s15).size = 640 ∧ (linie r44s16).size = 2 ∧ (linie r44s17).size = 1 := by native_decide

theorem r44_dobre :
    (List.range 640).all (fun i => chk4 (g15 i) 15 && chk4 (blue (g15 i)) 15) = true ∧
    (List.range 2).all (fun i => chk4 (g16 i) 16 && chk4 (blue (g16 i)) 16) = true ∧
    (chk4 (g17 0) 17 && chk4 (blue (g17 0)) 17) = true := by native_decide

/-- wszystkie 2^n list Bool długości n -/
def listyB : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (listyB k).flatMap fun l => [false :: l, true :: l]

theorem mem_listyB : ∀ l : List Bool, l ∈ listyB l.length
  | [] => by simp [listyB]
  | b :: l => by
    simp only [listyB, List.length_cons, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false]
    exact ⟨l, mem_listyB l, by cases b <;> simp⟩

/-- trójkąty koloru kol w c na wierzchołkach < n -/
def trojkaty (c : Nat → Nat → Bool) (n : Nat) (kol : Bool) : List (List Nat) :=
  (List.range n).flatMap fun a => (List.range a).flatMap fun b => (List.range b).filterMap fun d =>
    if c a b == kol && c a d == kol && c b d == kol then some [a, b, d] else none

theorem mem_trojkaty {c : Nat → Nat → Bool} {n : Nat} {kol : Bool} {t : List Nat} (h : t ∈ trojkaty c n kol) :
    ∃ a b d, t = [a, b, d] ∧ a < n ∧ b < a ∧ d < b ∧ c a b = kol ∧ c a d = kol ∧ c b d = kol := by
  simp only [trojkaty, List.mem_flatMap, List.mem_range, List.mem_filterMap] at h
  obtain ⟨a, ha, b, hb, d, hd, he⟩ := h
  by_cases hc : (c a b == kol && c a d == kol && c b d == kol) = true
  · simp only [hc, ite_true] at he
    simp only [Bool.and_eq_true, beq_iff_eq] at hc
    exact ⟨a, b, d, (Option.some.inj he).symm, ha, hb, hd, hc.1.1, hc.1.2, hc.2⟩
  · simp [hc] at he

/-- dla danej listy krawędzi nowego wierzchołka: jest czerwony trójkąt (z T) z samymi prawdami albo niebieski (z I) z samymi fałszami -/
def pokryteTI (T I : List (List Nat)) (l : Array Bool) : Bool :=
  T.any (fun t => t.all (fun x => l.getD x false)) || I.any (fun t => t.all (fun x => !l.getD x false))

def nierozszTI (T I : List (List Nat)) (n : Nat) : Bool := (listyB n).all (fun l => pokryteTI T I l.toArray)

/-- trójkąty liczone raz na graf -/
def nierozsz (c : Nat → Nat → Bool) (n : Nat) : Bool := nierozszTI (trojkaty c n true) (trojkaty c n false) n

theorem getD_mapa (f : Nat → Bool) {n x : Nat} (hx : x < n) : ((List.range n).map f).toArray.getD x false = f x := by
  simp [Array.getD, hx]

/-- **poprawność sprawdzenia nierozszerzalności**: dla dowolnych krawędzi f nowego wierzchołka istnieje trójkąt czerwony
    z f = prawda albo niebieski z f = fałsz (więc czerwona lub niebieska K4 przez nowy wierzchołek) -/
theorem nierozsz_ok {c : Nat → Nat → Bool} {n : Nat} (h0 : nierozsz c n = true) (f : Nat → Bool) :
    ∃ a b d, a < n ∧ b < a ∧ d < b ∧
      ((c a b = true ∧ c a d = true ∧ c b d = true ∧ f a = true ∧ f b = true ∧ f d = true) ∨
       (c a b = false ∧ c a d = false ∧ c b d = false ∧ f a = false ∧ f b = false ∧ f d = false)) := by
  have h : nierozszTI (trojkaty c n true) (trojkaty c n false) n = true := h0
  have hl : (List.range n).map f ∈ listyB n := by
    have := mem_listyB ((List.range n).map f); simpa using this
  have hp := List.all_eq_true.mp h _ hl
  unfold pokryteTI at hp
  rcases Bool.or_eq_true_iff.mp hp with h1 | h1
  · obtain ⟨t, ht, hall⟩ := List.any_eq_true.mp h1
    obtain ⟨a, b, d, rfl, ha, hb, hd, e1, e2, e3⟩ := mem_trojkaty ht
    simp only [List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true] at hall
    rw [getD_mapa f ha, getD_mapa f (by omega), getD_mapa f (by omega)] at hall
    exact ⟨a, b, d, ha, hb, hd, Or.inl ⟨e1, e2, e3, hall.1, hall.2.1, hall.2.2⟩⟩
  · obtain ⟨t, ht, hall⟩ := List.any_eq_true.mp h1
    obtain ⟨a, b, d, rfl, ha, hb, hd, e1, e2, e3⟩ := mem_trojkaty ht
    simp only [List.all_cons, List.all_nil, Bool.and_true, Bool.and_eq_true, Bool.not_eq_true'] at hall
    rw [getD_mapa f ha, getD_mapa f (by omega), getD_mapa f (by omega)] at hall
    exact ⟨a, b, d, ha, hb, hd, Or.inr ⟨e1, e2, e3, hall.1, hall.2.1, hall.2.2⟩⟩

/-- numery sześciu grafów (4,4,15), dla których sprawdzenie znajduje dopuszczalne rozszerzenie -/
def rozszerzalne15 : List Nat := [379, 434, 471, 473, 491, 535]

/-- **634 z 640 grafów (4,4,15) jest nierozszerzalnych**; sześć pozostałych przechodzi sprawdzenie rozszerzalności -/
theorem r44_15_nierozsz :
    (List.range 640).all (fun i => rozszerzalne15.contains i || nierozsz (g15 i) 15) = true ∧
    rozszerzalne15.all (fun i => !nierozsz (g15 i) 15) = true := by native_decide

/-- graf (4,4,17) nie rozszerza się (zgodnie z R(4,4) = 18); graf (4,4,16) nr 0 rozszerza się (do (4,4,17)), nr 1 nie -/
theorem r44_16_17 : nierozsz (g17 0) 17 = true ∧ nierozsz (g16 0) 16 = false ∧ nierozsz (g16 1) 16 = true := by
  native_decide

end RamseyCore
