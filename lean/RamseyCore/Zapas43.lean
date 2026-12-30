import RamseyCore.Krawedzie114

/-!
  Zapas tożsamości „excess” dla K43 (Claude, 30.12.2026), Lean 4 core.

  * `excess43` (bez żadnych założeń, dla KAŻDEGO 2-kolorowania K43):
      Σ_a Σ_b x(a,b) + 3 · Σ_a r_a b_a = 74046,
    gdzie x(a,b) = liczba jednobarwnych trójkątów abc w kolorze ab (`Xe`), r_a, b_a = stopnie czerwony i niebieski.
    Dla ustalonego a: Σ_b x(a,b) = 2·(e_R(N_R(a)) + e_B(N_B(a))) (pary uporządkowane w sąsiedztwie tego samego koloru),
    więc to jest tożsamość Goodmana/„excess” (McKay–Radziszowski; Angeltveit–McKay) w postaci zliczającej.
  * `zapas43`: warunki konieczne, które ta tożsamość narzuca hipotetycznemu dobremu K43 (stopnie 18..24, parzysta suma
    stopni, liczba krawędzi w sąsiedztwach między granicami tablicowymi), są NIESPRZECZNE: jawne rozwiązanie istnieje.
    Granice (`Emin45`, `Emax45`) to najwęższe możliwe przedziały z literatury (McKay–Radziszowski 1995, Tab. 3; katalog
    (4,5,24); Angeltveit–McKay 2024): prawdziwe e(4,5,r) ≤ Emin45 r i prawdziwe E(4,5,r) ≥ Emax45 r, więc niesprzeczność
    przy tych liczbach daje niesprzeczność przy prawdziwych. Same liczby tablicowe nie są dowodzone w Lean.
    Wniosek: ta metoda (sama arytmetyka trójkątów i krawędzi sąsiedztw) nie może wykluczyć n = 43;
    rachunek dla n ≤ 48: research/claude/zapas/ (gałąź claude/krzywa-przezycia).
-/

namespace RamseyCore

/-- tożsamość „excess” dla dowolnego 2-kolorowania K43 -/
theorem excess43 (red : Nat → Nat → Bool) (hs : Symm red) :
    sumTo 43 (fun a => sumTo 43 (fun b => Xe red 43 a b))
      + 3 * sumTo 43 (fun a => rdegN red 43 a * bdegN red 43 a) = 74046 := by
  have hg := goodman 43 red hs
  have hD := T3_distinct43
  have hsplit : T3 43 (fun a b c => if distinct3 a b c then (1 : Int) else 0)
      = T3 43 (fun a b c => if monoB red a b c then (1 : Int) else 0) + T3 43 (M red) := by
    calc T3 43 (fun a b c => if distinct3 a b c then (1 : Int) else 0)
        = T3 43 (fun a b c => (fun a b c => if monoB red a b c then (1 : Int) else 0) a b c + M red a b c) :=
          congrArg (T3 43) (funext fun a => funext fun b => funext fun c => rozklad_trojek red a b c)
      _ = _ := T3_add 43 _ (M red)
  have hSX : sumTo 43 (fun a => sumTo 43 (fun b => Xe red 43 a b))
      = T3 43 (fun a b c => if monoB red a b c then (1 : Int) else 0) := rfl
  omega

/-- najwęższe dopuszczalne wartości: górna granica minimum krawędzi grafu (4,5) na r wierzchołkach -/
def Emin45 : Nat → Int
  | 18 => 50 | 19 => 57 | 20 => 68 | 21 => 77 | 22 => 88 | 23 => 102 | 24 => 116 | _ => 0

/-- najwęższe dopuszczalne wartości: dolna granica maksimum krawędzi grafu (4,5) na r wierzchołkach -/
def Emax45 : Nat → Int
  | 18 => 85 | 19 => 92 | 20 => 100 | 21 => 107 | 22 => 114 | 23 => 122 | 24 => 132 | _ => 0

/-- **zapas**: warunki konieczne tożsamości dla K43 mają rozwiązanie (d = stopień czerwony, e = e_R(N_R) + e_B(N_B)) -/
theorem zapas43 : ∃ d e : Nat → Nat,
    (∀ a, a < 43 → 18 ≤ d a ∧ d a ≤ 24 ∧
      Emin45 (d a) + Emin45 (42 - d a) ≤ (e a : Int) ∧ (e a : Int) ≤ Emax45 (d a) + Emax45 (42 - d a)) ∧
    (∃ m, sumTo 43 (fun a => (d a : Int)) = 2 * m) ∧
    2 * sumTo 43 (fun a => (e a : Int)) + 3 * sumTo 43 (fun a => (d a : Int) * (42 - (d a : Int))) = 74046 := by
  refine ⟨fun a => if a = 0 then 20 else 21, fun a => if a = 0 then 180 else 200, ?_, ⟨451, by decide⟩, by decide⟩
  intro a _
  by_cases h : a = 0
  · simp only [h]; decide
  · simp only [h]; decide

/-- zapas liczbowo: przy stopniach 21 (najkorzystniejszych dla sprzeczności) suma górnych granic przekracza
    wymaganą wartość o 43·214·2 + 3·43·441 − 74046 = 1247 (w jednostkach par uporządkowanych), czyli ≈ 14,5 na wierzchołek
    w jednostkach krawędzi -/
theorem zapas43_liczba : 2 * (43 * (Emax45 21 + Emax45 21)) + 3 * (43 * 441) - 74046 = 1247 := by decide

end RamseyCore
