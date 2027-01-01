/-!
  Tabela liczb Ramseya jako macierz Grama. Pomysł (wyznacznik 4(x-43), wektory, rząd 4): GPT, na podstawie przemyśleń M. Machury i wyników tej pracy, 1.01.2027.
  Formalizacja i twierdzenia `gram_43_wiersz5`, `gram_43_granica`: Claude. Lean 4 core.
  a = R(3,t), b = R(4,t), c = R(5,t), r = R(t,t), x = R(5,5). `Forma` to w^T M w dla wierszy 1,2,3,4,5,t.
  Założenie „forma ≥ 0” (tabela jest macierzą Grama) to HIPOTEZA, nie twierdzenie o liczbach Ramseya.
-/
namespace RamseyCore

/-- Forma kwadratowa bloku 5×5 tabeli z niewiadomą x. -/
def Forma5 (x p q s u v : Int) : Int :=
  p*(p + q + s + u + v) + q*(p + 2*q + 3*s + 4*u + 5*v) + s*(p + 3*q + 6*s + 9*u + 14*v)
  + u*(p + 4*q + 9*s + 18*u + 25*v) + v*(p + 5*q + 14*s + 25*u + x*v)

/-- Forma kwadratowa wierszy 1..5 i t. -/
def Forma (x t a b c r p q s u v z : Int) : Int :=
  Forma5 x p q s u v + 2*z*(p + t*q + a*s + b*u + c*v) + r*z*z

/-- Wektor (-4,11,-8,-1,2) daje dokładnie 4(x-43). -/
theorem forma_wektor (x : Int) : Forma5 x (-4) 11 (-8) (-1) 2 = 4*(x - 43) := by
  simp only [Forma5]; omega

/-- Jeśli blok 5×5 jest macierzą Grama, to x ≥ 43. -/
theorem gram_dolna (x : Int) (h : ∀ p q s u v, 0 ≤ Forma5 x p q s u v) : 43 ≤ x := by
  have := h (-4) 11 (-8) (-1) 2
  rw [forma_wektor] at this; omega

/-- Jeśli x = 43 i wiersze 1..5,t tworzą macierz Grama (w DOWOLNYM wymiarze), to R(5,t) jest wymuszone. -/
theorem gram_43_wiersz5 (t a b c r : Int)
    (h : ∀ p q s u v z, 0 ≤ Forma 43 t a b c r p q s u v z) :
    2*c = 4 - 11*t + 8*a + b := by
  have key : ∀ k : Int, 0 ≤ k*(2*(-4 + 11*t - 8*a - b + 2*c)) + r := by
    intro k
    have h1 := h (-4*k) (11*k) (-8*k) (-k) (2*k) 1
    have e : Forma 43 t a b c r (-4*k) (11*k) (-8*k) (-k) (2*k) 1
        = k*(2*(-4 + 11*t - 8*a - b + 2*c)) + r := by
      simp only [Forma, Forma5]; grind
    omega
  generalize hL : -4 + 11*t - 8*a - b + 2*c = L at key
  have r0 : 0 ≤ r := by have := key 0; omega
  have : L = 0 := by
    rcases Int.lt_trichotomy L 0 with n | n | n
    · have k1 := key (r+1)
      have m : (r+1)*(2*L) ≤ (r+1)*(-2) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
      omega
    · exact n
    · have k1 := key (-(r+1))
      have m : (r+1)*2 ≤ (r+1)*(2*L) := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
      have e : -(r+1)*(2*L) = -((r+1)*(2*L)) := Int.neg_mul _ _
      omega
  omega

/-- Wniosek z monotoniczności R(4,t) ≤ R(5,t): przy x = 43 wiersz 4 rośnie najwyżej jak 8·R(3,t). -/
theorem gram_43_granica (t a b c r : Int) (mono : b ≤ c)
    (h : ∀ p q s u v z, 0 ≤ Forma 43 t a b c r p q s u v z) :
    b ≤ 8*a + 4 - 11*t := by
  have := gram_43_wiersz5 t a b c r h; omega

/-- Model rzędu 4 (GPT): 4·R(6,6) = 300 + (y-30)², y = R(4,6) z 36..40, jest sprzeczny z R(6,6) ≥ 102. -/
theorem rzad4_sprzeczny_66 (y z : Int) (h1 : 36 ≤ y) (h2 : y ≤ 40) (hz : 102 ≤ z) :
    4*z ≠ 300 + (y-30)*(y-30) := by
  have m : (y-30)*(y-30) ≤ 10*10 := Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
  omega

/-- Nowy wymiar przy 6 (pomysł M. Machury): dla x = 43, 2R(5,6) = 82 + y i 4R(6,6) ≥ 300 + (y-30)²
    wiersze 1..6 SĄ macierzą Grama; y = R(4,6), c = R(5,6), r = R(6,6). -/
theorem gram_szosty_wymiar (y c r : Int) (hc : 2*c = 82 + y) (hr : 300 + (y-30)*(y-30) ≤ 4*r) :
    ∀ p q s u v z, 0 ≤ Forma 43 6 18 y c r p q s u v z := by
  intro p q s u v z
  have sq : ∀ a : Int, 0 ≤ a*a := fun a => by
    rcases Int.le_total 0 a with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have h1 := sq (2*(p+q+s+u+v+z))
  have h2 := sq (2*(q+2*s+3*u+4*v+5*z))
  have h3 := sq (2*(s+2*u+5*v+7*z))
  have h4 := sq (4*u+2*v+(y-30)*z)
  have h5 := Int.mul_nonneg (show 0 ≤ 4*r - (300 + (y-30)*(y-30)) by omega) (sq z)
  have e : 4 * Forma 43 6 18 y c r p q s u v z =
      (2*(p+q+s+u+v+z))*(2*(p+q+s+u+v+z)) + (2*(q+2*s+3*u+4*v+5*z))*(2*(q+2*s+3*u+4*v+5*z))
      + (2*(s+2*u+5*v+7*z))*(2*(s+2*u+5*v+7*z)) + (4*u+2*v+(y-30)*z)*(4*u+2*v+(y-30)*z)
      + (4*r - (300 + (y-30)*(y-30)))*(z*z) := by
    simp only [Forma, Forma5]; grind
  omega

/-- Hipoteza rzędu (M. Machura), część prawdziwa: pierwsze 4 wiersze są niezależne już na 4 kolumnach,
    więc plansza 4×t ma rząd 4 dla każdego t ≥ 4, niezależnie od dalszych liczb. -/
theorem rzad_4 (p q s u : Int) (h1 : p+q+s+u = 0) (h2 : p+2*q+3*s+4*u = 0)
    (h3 : p+3*q+6*s+9*u = 0) (h4 : p+4*q+9*s+18*u = 0) : p = 0 ∧ q = 0 ∧ s = 0 ∧ u = 0 := by
  omega

/-- Plansza 5×5: wiersze są zależne (rząd 4) tylko dla x = 43; dla każdego innego x rząd wynosi 5. -/
theorem rzad_5 (x p q s u v : Int) (hx : x ≠ 43) (h1 : p+q+s+u+v = 0) (h2 : p+2*q+3*s+4*u+5*v = 0)
    (h3 : p+3*q+6*s+9*u+14*v = 0) (h4 : p+4*q+9*s+18*u+25*v = 0)
    (h5 : p+5*q+14*s+25*u+x*v = 0) : p = 0 ∧ q = 0 ∧ s = 0 ∧ u = 0 ∧ v = 0 := by
  have e : (x-43)*v = 0 := by
    have : (x-43)*v = x*v - 43*v := Int.sub_mul _ _ _
    omega
  have hv : v = 0 := by
    rcases Int.mul_eq_zero.mp e with h | h
    · omega
    · exact h
  omega

/-- Bez założenia Grama: przy x = 43 kolumna t nie podnosi rzędu planszy 5×t dokładnie wtedy,
    gdy 2R(5,t) = 4 - 11t + 8R(3,t) + R(4,t). Tu: jedyna (z dokładnością do skali) zależność wierszy. -/
theorem rzad_5_kolumna (t a b c p q s u v : Int) (h1 : p+q+s+u+v = 0) (h2 : p+2*q+3*s+4*u+5*v = 0)
    (h3 : p+3*q+6*s+9*u+14*v = 0) (h4 : p+4*q+9*s+18*u+25*v = 0) :
    2*(p + q*t + s*a + u*b + v*c) = v*(2*c - (4 - 11*t + 8*a + b)) := by
  have hv : v = 2*(-u) := by omega
  have hs : s = 8*u := by omega
  have hq : q = -11*u := by omega
  have hp : p = 4*u := by omega
  subst hv hs hq hp
  grind

/-- Hipoteza „przekątna decyduje o rzędzie” (M. Machura) psuje się po 43: jeśli x = 43, a 2R(5,6) ≠ 82 + R(4,6),
    to plansza 6×6 ma pełny rząd 6 dla KAŻDEGO r = R(6,6); decyduje pole (5,6), nie przekątna. -/
theorem rzad_6_bez_przekatnej (y c r p q s u v z : Int) (hd : 2*c ≠ 82 + y)
    (h1 : p+q+s+u+v+z = 0) (h2 : p+2*q+3*s+4*u+5*v+6*z = 0) (h3 : p+3*q+6*s+9*u+14*v+18*z = 0)
    (h4 : p+4*q+9*s+18*u+25*v+y*z = 0) (h5 : p+5*q+14*s+25*u+43*v+c*z = 0)
    (h6 : p+6*q+18*s+y*u+c*v+r*z = 0) : p = 0 ∧ q = 0 ∧ s = 0 ∧ u = 0 ∧ v = 0 ∧ z = 0 := by
  have e1 : (2*c - 82 - y)*z = 0 := by grind
  have hz : z = 0 := by
    rcases Int.mul_eq_zero.mp e1 with h | h
    · omega
    · exact h
  subst hz
  have hv : v = 2*(-u) := by grind
  have hs : s = 8*u := by omega
  have hq : q = -11*u := by omega
  have hp : p = 4*u := by omega
  subst hv hs hq hp
  have e2 : (2*c - 82 - y)*u = 0 := by grind
  have hu : u = 0 := by
    rcases Int.mul_eq_zero.mp e2 with h | h
    · omega
    · exact h
  omega

/-- Nadwyżka przy (4,4) w karach: a = c(3,4), b = c(4,4). Kombinacja wierszy zeruje kolumny 1..3,
    a w kolumnie 4 zostaje 1 + 4a - a² - b. Dla a = 1, b = 0 (prawdziwe kary) jest to 4. -/
theorem nadwyzka_4 (a b k : Int) (hk : k = 3 - a) :
    (2-k) + (2*k-3) + (-k) + 1 = 0 ∧ (2-k) + (2*k-3)*2 + (-k)*3 + 4 = 0 ∧
    (2-k) + (2*k-3)*3 + (-k)*6 + (10-a) = 0 ∧
    (2-k) + (2*k-3)*4 + (-k)*(10-a) + (2*(10-a)-b) = 1 + 4*a - a*a - b := by
  subst hk
  refine ⟨by omega, by omega, by omega, by grind⟩

/-- Nadwyżka przy (5,5) w karach: a = c(4,5), b = c(5,5), R(4,5) = 32-a, R(5,5) = 2(32-a)-b.
    Poczwórna nadwyżka to 32 - (a-5)² - 4b; dla a = 7 jest to 4(7-b). -/
theorem nadwyzka_5 (a b k : Int) (hk : k = 9 - a) :
    (-8) + (24-k) + (2*k-20) + (-k) + 4 = 0 ∧
    (-8) + (24-k)*2 + (2*k-20)*3 + (-k)*4 + 4*5 = 0 ∧
    (-8) + (24-k)*3 + (2*k-20)*6 + (-k)*9 + 4*14 = 0 ∧
    (-8) + (24-k)*4 + (2*k-20)*9 + (-k)*18 + 4*(32-a) = 0 ∧
    (-8) + (24-k)*5 + (2*k-20)*14 + (-k)*(32-a) + 4*(2*(32-a)-b) = 32 - (a-5)*(a-5) - 4*b := by
  subst hk
  refine ⟨by omega, by omega, by omega, by omega, by grind⟩

/-- Wymuszony wiersz 5 (x = 43, Gram) i Erdős–Szekeres z parzystością: R(6,6) ≤ 122; y = R(4,6) ≤ 40. -/
theorem gram_43_R66 (y c r : Int) (hy : y ≤ 40) (hc : 2*c = 82 + y) (es : r ≤ 2*c)
    (par : c % 2 = 0 → r ≤ 2*c - 1) : r ≤ 122 ∧ (y = 38 → r ≤ 119) ∧ (y = 36 → r ≤ 118) := by
  refine ⟨by omega, fun h => ?_, by omega⟩
  have := par (by omega); omega

/-- Wynik GPT, bez żadnego założenia o R(5,5) i bez struktury Grama: dla 36 ≤ y = R(4,6) ≤ 41 i r = R(6,6) ≥ 102
    wiersze 1,2,3,4,6 są niezależne na kolumnach 1,2,3,4,6, więc tabela 6×6 ma rząd co najmniej 5. -/
theorem rzad_6_co_najmniej_5 (y r p q s u z : Int) (hy1 : 36 ≤ y) (hy2 : y ≤ 41) (hr : 102 ≤ r)
    (h1 : p+q+s+u+z = 0) (h2 : p+2*q+3*s+4*u+6*z = 0) (h3 : p+3*q+6*s+9*u+18*z = 0)
    (h4 : p+4*q+9*s+18*u+y*z = 0) (h6 : p+6*q+18*s+y*u+r*z = 0) :
    p = 0 ∧ q = 0 ∧ s = 0 ∧ u = 0 ∧ z = 0 := by
  have e : (4*r - 300 - (y-30)*(y-30))*z = 0 := by grind
  have hy : y = 36 ∨ y = 37 ∨ y = 38 ∨ y = 39 ∨ y = 40 ∨ y = 41 := by omega
  have hz : z = 0 := by
    rcases Int.mul_eq_zero.mp e with h | h
    · rcases hy with h' | h' | h' | h' | h' | h' <;> subst h' <;> omega
    · exact h
  subst hz
  omega

end RamseyCore
