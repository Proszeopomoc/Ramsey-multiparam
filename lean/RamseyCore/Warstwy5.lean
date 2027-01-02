import RamseyCore.Gram

/-!
  Skąd skok rzędu 4 → 5 → 6 (hipoteza M. Machury; Claude, 2.01.2027).
  Przy wpisanym 43 tabela 5×5 to iloczyny skalarne pięciu wektorów o wyrazach CAŁKOWITYCH w wymiarze 4:
    u₁=(1,0,0,0), u₂=(1,1,0,0), u₃=(1,2,1,0), u₄=(1,3,2,2), u₅=(1,4,5,1).
  Współrzędne: 1 = jeden wierzchołek; s-1 = zakazana klika; R(3,s)-2s+1 = nadwyżka ponad trywialne bloki; czwarta nowa przy (4,4).
  Przy 5 nowy wymiar ma wielkość x - 43, więc znika dokładnie dla 43. Przy 6 musi powstać, bo R(6,6) ≥ 102.
  To opis tabeli, a nie dowód R(5,5) = 43. Lean 4 core.
-/
namespace RamseyCore

def uw : Nat → Nat × Nat × Nat × Nat
  | 1 => (1,0,0,0) | 2 => (1,1,0,0) | 3 => (1,2,1,0) | 4 => (1,3,2,2) | 5 => (1,4,5,1) | _ => (0,0,0,0)

def il (a b : Nat × Nat × Nat × Nat) : Nat := a.1*b.1 + a.2.1*b.2.1 + a.2.2.1*b.2.2.1 + a.2.2.2*b.2.2.2

/-- cała tabela 5×5 (z założonym 43) z pięciu wektorów -/
theorem tabela_z_wektorow :
    [il (uw 2) (uw 2), il (uw 2) (uw 3), il (uw 2) (uw 4), il (uw 2) (uw 5), il (uw 3) (uw 3), il (uw 3) (uw 4), il (uw 3) (uw 5),
     il (uw 4) (uw 4), il (uw 4) (uw 5), il (uw 5) (uw 5)] = [2, 3, 4, 5, 6, 9, 14, 18, 25, 43] ∧
    ([1,2,3,4,5].map (fun t => il (uw 1) (uw t))) = [1,1,1,1,1] := by decide

/-- cztery kwadraty i piąty o współczynniku x - 43: nowy wymiar przy 5 znika dokładnie dla x = 43 -/
theorem suma_kwadratow (x p q s u v : Int) :
    Forma5 x p q s u v = (p+q+s+u+v)*(p+q+s+u+v) + (q+2*s+3*u+4*v)*(q+2*s+3*u+4*v)
      + (s+2*u+5*v)*(s+2*u+5*v) + (2*u+v)*(2*u+v) + (x-43)*(v*v) := by
  simp only [Forma5]; grind

/-- pierwsza warstwa: po odjęciu jedynek zostają limity układów 0/1 (największa liczba kolumn jednego koloru) -/
theorem limity_z_tabeli : ([6, 9, 14, 18, 25].map (· - 1)) = [5, 8, 13, 17, 24] := by decide

/-- gdyby przy 6 nie powstał nowy wymiar: u₆=(1,5,7,w), R(4,6)=30+2w ≤ 40, więc R(6,6)=75+w² ≤ 100, a wiadomo R(6,6) ≥ 102 -/
theorem skok_przy_6 (w r46 r66 : Nat) (h : r46 = 30 + 2*w) (h1 : r46 ≤ 40) (h2 : 102 ≤ r66) : 75 + w*w < r66 := by
  have : w ≤ 5 := by omega
  have := Nat.mul_le_mul this this
  omega

/-- przy 3 i 4 nowy wymiar powstaje: bez niego byłoby R(3,3)=5 i R(4,4)=14, a jest 6 i 18 -/
theorem skok_przy_3_i_4 : 1*1 + 2*2 = 6 - 1 ∧ 1*1 + 3*3 + 2*2 = 18 - 4 := by decide

/-- warunek M. Machury: wymiar ma pasować do R. Jeśli wiersz 5 jest całkowity i dodaje najwyżej jedną współrzędną z, to x = 43 + z²;
    przy znanych granicach 43..46 zostają tylko 43 i 44 -/
theorem wymiar_pasuje (x z : Nat) (h : x = 1*1 + 4*4 + 5*5 + 1*1 + z*z) (h2 : x ≤ 46) : x = 43 ∨ x = 44 := by
  have hz : z < 2 := by
    apply Nat.lt_of_not_le; intro h3
    have := Nat.mul_le_mul h3 h3
    omega
  have : z = 0 ∨ z = 1 := by omega
  rcases this with e | e <;> subst e <;> omega

/-- przewidywanie do obalenia: przy wierszach całkowitych R(4,t) ma tę samą parzystość co t -/
theorem parzystosc_wiersza_4 (t a w r : Int) (h : r = 1 + 3*(t-1) + 2*a + 2*w) : r % 2 = t % 2 := by omega

/-- GPT (na podstawie pomysłu M. Machury „bo zmieni się kara”): przy R(5,5) = 50 - c i karze (4,5) równej 7 mamy x - 43 = 7 - c,
    czyli nowy wymiar przy 5 znika dokładnie wtedy, gdy kara (5,5) jest równa karze (4,5). -/
theorem kara_i_rzad (x c : Int) (h : x = 50 - c) : x = 43 ↔ c = 7 := by omega

/-- Ogólnie kara zachowująca rząd to 8 - (k-5)²/4, gdzie k = c(4,5). Jedyną nieujemną karą k, dla której równa się ona k, jest 7. -/
theorem kara_7_jedyna (k : Int) (hk : 0 ≤ k) (h : 32 - (k-5)*(k-5) = 4*k) : k = 7 := by
  have e : (k-7)*(k+1) = 0 := by grind
  rcases Int.mul_eq_zero.mp e with h | h <;> omega

/-- wzór K(n) = 3n - 8 nie przechodzi do n = 6: przy R(5,5)=43 kara zachowująca rząd to 37 + 2w - w² z w = 3, 4, 5, czyli 34, 29, 22, a nie 10 -/
theorem K6_nie_10 (w : Nat) (h1 : 3 ≤ w) (h2 : w ≤ 5) : 2*(56+w) - (75 + w*w) ≠ 10 := by
  have : w = 3 ∨ w = 4 ∨ w = 5 := by omega
  rcases this with h | h | h <;> subst h <;> decide

end RamseyCore
