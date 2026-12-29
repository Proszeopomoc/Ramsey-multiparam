/-
  Claude, 29.12.2026: tożsamości ze „słownika” kombinatoryka ↔ fizyka (rozdział preprintu), w czystym Lean bez Mathlib.

  1. Przełączanie Seidla = transformacja cechowania Z₂ (Toulouse): parzystość trójkąta (plakietki) się nie zmienia.
  2. Odwrotnie (Seidel): dwa kolorowania o tych samych trójkątach nieparzystych są przełączeniowo równoważne
     (na parach wierzchołków różnych od 0 i parach (0, y)).
  3. Ładunek lokalny: różnica ładunków dwóch wierzchołków równa się różnicy ich stopni czerwonych.
  4. Regularność ⇔ macierz sąsiedztwa komutuje z macierzą jedynek J (dla symetrycznej macierzy sąsiedztwa),
     czyli ⇔ dokładne krzyżowania poziomów przy obrocie w przestrzeni kolorów.
-/
namespace RamseyCore.Slownik

/-- Kolorowanie jako funkcja par → Bool (true = czerwona). -/
abbrev Kol := Nat → Nat → Bool

/-- Przełączenie Seidla zbiorem τ: kolor krawędzi xy odwraca się, gdy dokładnie jeden koniec jest w τ. -/
def przelacz (σ : Kol) (τ : Nat → Bool) : Kol := fun x y => xor (σ x y) (xor (τ x) (τ y))

/-- Parzystość trójkąta xyz (plakietka): xor kolorów trzech krawędzi. -/
def trojkat (σ : Kol) (x y z : Nat) : Bool := xor (σ x y) (xor (σ y z) (σ x z))

/-- Przełączanie nie zmienia parzystości żadnego trójkąta (frustracja jest niezmiennikiem cechowania). -/
theorem trojkat_przelacz (σ : Kol) (τ : Nat → Bool) (x y z : Nat) :
    trojkat (przelacz σ τ) x y z = trojkat σ x y z := by
  unfold trojkat przelacz
  cases τ x <;> cases τ y <;> cases τ z <;> cases σ x y <;> cases σ y z <;> cases σ x z <;> rfl

/-- Cechowanie wybrane z wierzchołka 0: τ y = σ 0 y ⊕ σ' 0 y (dla y ≠ 0), τ 0 = false. -/
def cechowanie (σ σ' : Kol) : Nat → Bool := fun y => if y = 0 then false else xor (σ 0 y) (σ' 0 y)

/-- Seidel: jeśli σ i σ' mają te same trójkąty nieparzyste przez 0, to σ' jest przełączeniem σ
    na parach (0, y) oraz na parach x, y różnych od 0. -/
theorem dwugraf_wyznacza (σ σ' : Kol)
    (h : ∀ x y, x ≠ 0 → y ≠ 0 → x ≠ y → trojkat σ 0 x y = trojkat σ' 0 x y) :
    (∀ y, y ≠ 0 → σ' 0 y = przelacz σ (cechowanie σ σ') 0 y) ∧
    (∀ x y, x ≠ 0 → y ≠ 0 → x ≠ y → σ' x y = przelacz σ (cechowanie σ σ') x y) := by
  constructor
  · intro y hy
    simp only [przelacz, cechowanie, hy, if_true, if_false]
    cases σ 0 y <;> cases σ' 0 y <;> rfl
  · intro x y hx hy hxy
    have hh := h x y hx hy hxy
    simp only [trojkat] at hh
    simp only [przelacz, cechowanie, hx, hy, if_false]
    revert hh
    cases σ 0 x <;> cases σ x y <;> cases σ 0 y <;> cases σ' 0 x <;> cases σ' x y <;> cases σ' 0 y <;> decide

/-- Ładunek lokalny: q = (luz niebieski − luz czerwony), luz czerwony a = Ac − 1 − d, luz niebieski
    b = An − 1 − (n − 1 − d). Różnica ładunków dwóch wierzchołków = 2 × różnica ich stopni czerwonych
    (tu bez dzielenia przez 2). -/
theorem ladunek_roznica (Ac An n d d' : Int) :
    ((An - 1 - (n - 1 - d)) - (Ac - 1 - d)) - ((An - 1 - (n - 1 - d')) - (Ac - 1 - d')) = 2 * (d - d') := by
  omega

/-- Suma po liście indeksów. -/
def suma (l : List Nat) (f : Nat → Nat) : Nat := l.foldl (fun s k => s + f k) 0

/-- Iloczyn macierzy (indeksy 0..n-1) i macierz jedynek. -/
def mnoz (n : Nat) (A B : Nat → Nat → Nat) : Nat → Nat → Nat := fun i j => suma (List.range n) (fun k => A i k * B k j)
def jedynki : Nat → Nat → Nat := fun _ _ => 1

theorem suma_congr (l : List Nat) (f g : Nat → Nat) (h : ∀ k, f k = g k) : suma l f = suma l g := by
  unfold suma; congr 1; funext s k; rw [h]

/-- Stopień (suma wiersza). -/
def stopien (n : Nat) (A : Nat → Nat → Nat) (i : Nat) : Nat := suma (List.range n) (fun k => A i k)

theorem AJ (n : Nat) (A : Nat → Nat → Nat) (i j : Nat) : mnoz n A jedynki i j = stopien n A i := by
  unfold mnoz stopien jedynki; apply suma_congr; intro k; simp

theorem JA (n : Nat) (A : Nat → Nat → Nat) (sym : ∀ i j, A i j = A j i) (i j : Nat) :
    mnoz n jedynki A i j = stopien n A j := by
  unfold mnoz stopien jedynki; apply suma_congr; intro k; simp [sym k j]

/-- Regularność ⇔ A komutuje z J (dla symetrycznej A): AJ = JA na wszystkich wyrazach ⇔ wszystkie stopnie równe. -/
theorem regularny_iff_komutuje (n : Nat) (A : Nat → Nat → Nat) (sym : ∀ i j, A i j = A j i) :
    (∀ i j, mnoz n A jedynki i j = mnoz n jedynki A i j) ↔ (∀ i j, stopien n A i = stopien n A j) := by
  constructor
  · intro h i j; have := h i j; rw [AJ, JA n A sym] at this; exact this
  · intro h i j; rw [AJ, JA n A sym]; exact h i j

end RamseyCore.Slownik
