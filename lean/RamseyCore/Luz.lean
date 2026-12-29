import RamseyCore.Miekkie

/-!
  Luz (rekonfiguracja) przy dokładaniu wierzchołków (Claude, 29.12.2026), Lean 4 core.
  Pomysł liczbowy: GPT („dodanie wierzchołka nigdy nie odblokuje zablokowanej krawędzi”); zapis i dowód: Claude.

  Krawędź {u,v} kolorowania `c` na zbiorze `V` jest **miękka** (dla rodziny (S,T)), gdy po przełożeniu jej koloru
  nadal nie ma czerwonej K_S ani niebieskiej K_T w `V`.

  * `twarda_rosnie_red/blue`: zakazana klika po przełożeniu w mniejszym zbiorze jest też w większym.
  * `miekka_zawezenie`: krawędź miękka w większym zbiorze W ⊇ V jest miękka w V
    (czyli: dołożenie wierzchołków nigdy nie odblokowuje zablokowanej krawędzi).
  * `licz_luz`: jeśli na starych krawędziach „miękka w nowym ⇒ miękka w starym”, to liczba miękkich krawędzi nowego
    grafu ≤ liczba miękkich starego + liczba nowych krawędzi; dla jednego wierzchołka: L1(G_{n+1}) ≤ L1(G_n) + n.
-/

namespace RamseyCore

/-- krawędź miękka: przełożenie nie tworzy czerwonej K_S ani niebieskiej K_T w V -/
def Miekka (c : Nat → Nat → Bool) (V : List Nat) (S T u v : Nat) : Prop :=
  ¬ HasRed (flip c u v) V S ∧ ¬ HasBlue (flip c u v) V T

theorem twarda_rosnie_red (c : Nat → Nat → Bool) (V W : List Nat) (hVW : ∀ x ∈ V, x ∈ W) (k : Nat) :
    HasRed c V k → HasRed c W k := by
  intro ⟨K, hK, hl, hc⟩
  exact ⟨K, fun x hx => hVW x (hK x hx), hl, hc⟩

theorem twarda_rosnie_blue (c : Nat → Nat → Bool) (V W : List Nat) (hVW : ∀ x ∈ V, x ∈ W) (k : Nat) :
    HasBlue c V k → HasBlue c W k := by
  intro ⟨K, hK, hl, hc⟩
  exact ⟨K, fun x hx => hVW x (hK x hx), hl, hc⟩

/-- **dołożenie wierzchołków nigdy nie odblokowuje krawędzi**: miękka w W ⊇ V ⇒ miękka w V -/
theorem miekka_zawezenie (c : Nat → Nat → Bool) (V W : List Nat) (hVW : ∀ x ∈ V, x ∈ W) (S T u v : Nat) :
    Miekka c W S T u v → Miekka c V S T u v := by
  intro ⟨hr, hb⟩
  exact ⟨fun h => hr (twarda_rosnie_red _ V W hVW S h), fun h => hb (twarda_rosnie_blue _ V W hVW T h)⟩

/-- monotoniczność długości filtra -/
theorem filtr_mono (P : List (Nat × Nat)) (p q : Nat × Nat → Bool) (h : ∀ e ∈ P, p e = true → q e = true) :
    (P.filter p).length ≤ (P.filter q).length := by
  induction P with
  | nil => simp
  | cons e P ih =>
    have ih' := ih (fun x hx => h x (List.mem_cons_of_mem e hx))
    by_cases hp : p e = true
    · have hq := h e (List.mem_cons_self ..) hp
      simp [List.filter_cons, hp, hq]; omega
    · simp only [Bool.not_eq_true] at hp
      by_cases hq : q e = true
      · simp [List.filter_cons, hp, hq]; omega
      · simp only [Bool.not_eq_true] at hq
        simp [List.filter_cons, hp, hq]; omega

/-- **bilans luzu**: stare krawędzie P, nowe Q; jeśli na starych „miękka teraz ⇒ miękka wcześniej”, to
    #miękkich(P ++ Q) ≤ #miękkich wcześniej(P) + |Q| -/
theorem licz_luz (P Q : List (Nat × Nat)) (p q : Nat × Nat → Bool) (h : ∀ e ∈ P, p e = true → q e = true) :
    ((P ++ Q).filter p).length ≤ (P.filter q).length + Q.length := by
  rw [List.filter_append, List.length_append]
  have h1 := filtr_mono P p q h
  have h2 : (Q.filter p).length ≤ Q.length := List.length_filter_le p Q
  omega

/-- dla jednego nowego wierzchołka x: nowych krawędzi jest n = |V| -/
theorem licz_luz_wierzcholek (V : List Nat) (x : Nat) (P : List (Nat × Nat)) (p q : Nat × Nat → Bool)
    (h : ∀ e ∈ P, p e = true → q e = true) :
    ((P ++ V.map (fun y => (y, x))).filter p).length ≤ (P.filter q).length + V.length := by
  have := licz_luz P (V.map (fun y => (y, x))) p q h
  simpa using this

end RamseyCore
