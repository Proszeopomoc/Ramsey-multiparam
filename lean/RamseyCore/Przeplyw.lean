/-!
  Z tabeli do grafu: luz płynie z pola do pola, a kara jest jego źródłem (pytanie M. Machury: co odczytać z tabeli o zagadce 42; Claude, 1.01.2027).
  Komórka pola (s,t) = zbiór W wierzchołków czerwonych do pewnej czerwonej kliki i niebieskich do pewnej niebieskiej; |W| ≤ R(s,t) - 1.
  Luz f = R(s,t) - 1 - |W|. Lean 4 core.
-/
namespace RamseyCore

/-- Prawo przepływu: m = |W|, dr i db = liczby czerwonych i niebieskich sąsiadów u ∈ W wewnątrz W (dr + db = m - 1).
    Rst, Rr = R(s-1,t), Rb = R(s,t-1). Suma luzów po obu stronach = luz komórki + kara c(s,t) = Rr + Rb - Rst. -/
theorem przeplyw_luzu (m dr db Rst Rr Rb : Int) (h : dr + db = m - 1) :
    (Rr - 1 - dr) + (Rb - 1 - db) = (Rst - 1 - m) + (Rr + Rb - Rst) := by omega

/-- Pełny trójkąt blokuje. a,b,c: czerwony trójkąt; w₁..w₄ czerwone do a,b,c (komórka (2,5) pełna, luz 0).
    `col` na wierzchołkach razem z nowym x nie ma jednokolorowej piątki ⇒ x nie jest czerwony do a, b i c naraz.
    Piątki, których używamy, podane jawnie przez `P5` (brak piątki koloru k). -/
theorem pelny_trojkat (V : Type) (col : V → V → Bool) (k : Bool)
    (P5 : ∀ (j : Bool) (v₁ v₂ v₃ v₄ v₅ : V), ¬ (col v₁ v₂ = j ∧ col v₁ v₃ = j ∧ col v₁ v₄ = j ∧ col v₁ v₅ = j ∧
      col v₂ v₃ = j ∧ col v₂ v₄ = j ∧ col v₂ v₅ = j ∧ col v₃ v₄ = j ∧ col v₃ v₅ = j ∧ col v₄ v₅ = j) ∨
      v₁ = v₂ ∨ v₁ = v₃ ∨ v₁ = v₄ ∨ v₁ = v₅ ∨ v₂ = v₃ ∨ v₂ = v₄ ∨ v₂ = v₅ ∨ v₃ = v₄ ∨ v₃ = v₅ ∨ v₄ = v₅)
    (a b c x : V) (w : Fin 4 → V)
    (rozne : ∀ i j, i ≠ j → w i ≠ w j) (rw' : ∀ i, w i ≠ a ∧ w i ≠ b ∧ w i ≠ c ∧ w i ≠ x)
    (rt : a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ x ≠ a ∧ x ≠ b ∧ x ≠ c)
    (tr : col a b = k ∧ col a c = k ∧ col b c = k)
    (wk : ∀ i, col a (w i) = k ∧ col b (w i) = k ∧ col c (w i) = k)
    (sx : col a x = k ∧ col b x = k ∧ col c x = k) : False := by
  have nk : ∀ q : Bool, q ≠ k → q = !k := by intro q; cases q <;> cases k <;> simp
  obtain ⟨t1, t2, t3⟩ := tr; obtain ⟨s1, s2, s3⟩ := sx
  obtain ⟨r1, r2, r3, r4, r5, r6⟩ := rt
  have hx : ∀ i, col x (w i) = !k := by
    intro i
    apply nk; intro e
    obtain ⟨n1, n2, n3, n4⟩ := rw' i; obtain ⟨k1, k2, k3⟩ := wk i
    rcases P5 k a b c x (w i) with h | h
    · exact h ⟨t1, t2, s1, k1, t3, s2, k2, s3, k3, e⟩
    · rcases h with h|h|h|h|h|h|h|h|h|h
      · exact r1 h
      · exact r2 h
      · exact r4 h.symm
      · exact n1 h.symm
      · exact r3 h
      · exact r5 h.symm
      · exact n2 h.symm
      · exact r6 h.symm
      · exact n3 h.symm
      · exact n4 h.symm
  have hw : ∀ i j, i ≠ j → col (w i) (w j) = !k := by
    intro i j hij
    apply nk; intro e
    obtain ⟨n1, n2, n3, _⟩ := rw' i; obtain ⟨k1, k2, k3⟩ := wk i
    obtain ⟨m1, m2, m3, _⟩ := rw' j; obtain ⟨l1, l2, l3⟩ := wk j
    rcases P5 k a b c (w i) (w j) with h | h
    · exact h ⟨t1, t2, k1, l1, t3, k2, l2, k3, l3, e⟩
    · rcases h with h|h|h|h|h|h|h|h|h|h
      · exact r1 h
      · exact r2 h
      · exact n1 h.symm
      · exact m1 h.symm
      · exact r3 h
      · exact n2 h.symm
      · exact m2 h.symm
      · exact n3 h.symm
      · exact m3 h.symm
      · exact rozne i j hij h
  rcases P5 (!k) x (w 0) (w 1) (w 2) (w 3) with h | h
  · exact h ⟨hx 0, hx 1, hx 2, hx 3, hw 0 1 (by decide), hw 0 2 (by decide), hw 0 3 (by decide),
      hw 1 2 (by decide), hw 1 3 (by decide), hw 2 3 (by decide)⟩
  · rcases h with h|h|h|h|h|h|h|h|h|h
    · exact (rw' 0).2.2.2 h.symm
    · exact (rw' 1).2.2.2 h.symm
    · exact (rw' 2).2.2.2 h.symm
    · exact (rw' 3).2.2.2 h.symm
    · exact rozne 0 1 (by decide) h
    · exact rozne 0 2 (by decide) h
    · exact rozne 0 3 (by decide) h
    · exact rozne 1 2 (by decide) h
    · exact rozne 1 3 (by decide) h
    · exact rozne 2 3 (by decide) h

/-- Ile pełnych trójkątów jest wymuszonych: T trójkątów jednego koloru, P pełnych (4 wspólnych sąsiadów), reszta ma ≤ 3,
    a suma wspólnych sąsiadów to 4·M (każda czwórka liczona 4 razy). Wtedy P ≥ 4M - 3T. -/
theorem pelne_z_czworek (T P M : Int) (h : 4*M ≤ 4*P + 3*(T - P)) : 4*M - 3*T ≤ P := by omega

/-- Przedział kary wyprowadzony z twierdzeń (pytanie M. Machury o ogólną regułę): p = R(s-1,t), q = R(s,t-1), n = R(s,t).
    Założenia: Erdős–Szekeres z parzystością Greenwooda–Gleasona i przyrosty Burra–Erdősa–Faudree–Schelpa (1989). -/
theorem kara_przedzial (s t p q n : Int) (es : n ≤ p + q) (par : p % 2 = 0 → q % 2 = 0 → n ≤ p + q - 1)
    (b1 : q + 2*s - 3 ≤ n) (b2 : p + 2*t - 3 ≤ n) :
    0 ≤ p + q - n ∧ (p % 2 = 0 → q % 2 = 0 → 1 ≤ p + q - n) ∧ p + q - n ≤ p - (2*s - 3) ∧ p + q - n ≤ q - (2*t - 3) := by
  refine ⟨by omega, fun h1 h2 => ?_, by omega, by omega⟩
  have := par h1 h2; omega

/-- Dwa pola, w których te twierdzenia dają karę dokładnie: c(3,3) = 0 i c(3,4) = 1. -/
theorem kary_wyprowadzone (n33 n34 : Int) (e1 : n33 ≤ 6) (b1 : 3 + 2*3 - 3 ≤ n33)
    (e2 : n34 ≤ 4 + 6 - 1) (b2 : 6 + 2*3 - 3 ≤ n34) : 3 + 3 - n33 = 0 ∧ 4 + 6 - n34 = 1 := by omega

end RamseyCore
