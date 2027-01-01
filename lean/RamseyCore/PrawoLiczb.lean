import RamseyCore.ParzystyStopien
import RamseyCore.Tozsamosc

/-!
  Prawo liczb (pomysł M. Machury: liczyć na liczbach z tabeli, nie solverem i nie kolorowaniem; Claude, 1.01.2027). Lean 4 core, bez solvera.
  Górna granica R(s,t) ≤ n wynika z CZTERECH liczb tabeli: p ≥ R(s-1,t), q ≥ R(s,t-1), a ≥ R(s-2,t), b ≥ R(s,t-2),
  jeśli dla każdego podziału d + m = n - 1 (d < p, m < q):   n·d + d·(a-1) < m·(m-b) + 2·d².
  Źródło: tożsamość zliczająca McKaya–Radziszowskiego (m = 2) i granice stopni w sąsiedztwach. Sprawdzenie warunku to `decide`.
  `prawo_tabel`: to samo z dokładniejszymi tabelami krawędzi EA, EB (np. z pełnych list grafów), podanymi jako założenia.
-/
namespace RamseyCore

/-- uporządkowane czerwone pary w U = suma czerwonych stopni = 2·(liczba czerwonych krawędzi) -/
def eW (red : Nat → Nat → Bool) (U : List Nat) : Nat := (U.map (fun x => (redNbhd red U x).length)).sum

theorem sumaF_filtr (p : Nat → Bool) (f : Nat → Nat) : ∀ V : List Nat,
    ((V.filter p).map f).sum = (V.map (fun x => if p x then f x else 0)).sum
  | [] => rfl
  | a :: V => by
    have ih := sumaF_filtr p f V
    by_cases h : p a = true
    · simp [h, ih]
    · simp [h, ih]

theorem sumaF_eq {f g : Nat → Nat} : ∀ V : List Nat, (∀ x ∈ V, f x = g x) → (V.map f).sum = (V.map g).sum
  | [], _ => rfl
  | a :: V, h => by
    simp only [List.map_cons, List.sum_cons]
    rw [h a (List.mem_cons_self ..), sumaF_eq V (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem sumaF_le {f g : Nat → Nat} : ∀ V : List Nat, (∀ x ∈ V, f x ≤ g x) → (V.map f).sum ≤ (V.map g).sum
  | [], _ => Nat.le_refl _
  | a :: V, h => by
    have h1 := h a (List.mem_cons_self ..)
    have h2 := sumaF_le V (fun x hx => h x (List.mem_cons_of_mem a hx))
    simp only [List.map_cons, List.sum_cons]; omega

theorem sumaF_lt {f g : Nat → Nat} : ∀ V : List Nat, V ≠ [] → (∀ x ∈ V, f x < g x) → (V.map f).sum < (V.map g).sum
  | [], h, _ => absurd rfl h
  | a :: V, _, h => by
    have h1 := h a (List.mem_cons_self ..)
    have h2 := sumaF_le V (fun x hx => Nat.le_of_lt (h x (List.mem_cons_of_mem a hx)))
    simp only [List.map_cons, List.sum_cons]; omega

theorem sumaF_plus (f g : Nat → Nat) : ∀ V : List Nat, (V.map (fun x => f x + g x)).sum = (V.map f).sum + (V.map g).sum
  | [] => rfl
  | a :: V => by simp only [List.map_cons, List.sum_cons, sumaF_plus f g V]; omega

theorem sumaF_razy (c : Nat) (f : Nat → Nat) : ∀ V : List Nat, (V.map (fun x => c * f x)).sum = c * (V.map f).sum
  | [] => by simp
  | a :: V => by simp only [List.map_cons, List.sum_cons, sumaF_razy c f V, Nat.mul_add]

theorem stopR_dl {red : Nat → Nat → Bool} (hs : Symm red) (V : List Nat) (x : Nat) :
    stopR red V x = (redNbhd red V x).length := by
  unfold redNbhd stopR
  rw [dl_filtra]
  exact sumaF_eq V (fun y _ => by simp only [ib]; rw [hs y x])

/-- podwójna suma po filtrze -/
theorem podwojna (red : Nat → Nat → Bool) (V : List Nat) (p : Nat → Bool) :
    eW red (V.filter p) = (V.map (fun x => (V.map (fun y => ib (p x && p y && (y != x && red x y)))).sum)).sum := by
  unfold eW redNbhd
  rw [sumaF_filtr]
  apply sumaF_eq
  intro x _
  by_cases hx : p x = true
  · simp only [hx, if_true, Bool.true_and]
    rw [dl_filtra, sumaF_filtr]
    apply sumaF_eq
    intro y _
    by_cases hy : p y = true
    · simp [hy, ib]
    · simp [hy, ib]
  · simp only [Bool.not_eq_true] at hx
    have z : ∀ W : List Nat, (W.map (fun y => ib (p x && p y && (y != x && red x y)))).sum = 0 := by
      intro W
      induction W with
      | nil => rfl
      | cons a W ih => simp only [List.map_cons, List.sum_cons, ih]; simp [hx, ib]
    rw [z V]; simp [hx]

theorem eP_eW (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : eP red V v = eW red (redNbhd red V v) := by
  unfold redNbhd
  rw [podwojna]
  unfold eP
  refine sumaF_eq V (fun x _ => sumaF_eq V (fun y _ => ?_))
  have : (x != y) = (y != x) := Bool.eq_iff_iff.mpr (by simp only [bne_iff_ne]; exact ⟨Ne.symm, Ne.symm⟩)
  rw [this]
  cases (y != x) <;> cases (x != v) <;> cases (y != v) <;> cases red v x <;> cases red v y <;> cases red x y <;> rfl

theorem eM_eW (red : Nat → Nat → Bool) (V : List Nat) (v : Nat) : eM red V v = eW red (blueNbhd red V v) := by
  unfold blueNbhd
  rw [podwojna]
  unfold eM
  refine sumaF_eq V (fun x _ => sumaF_eq V (fun y _ => ?_))
  have : (x != y) = (y != x) := Bool.eq_iff_iff.mpr (by simp only [bne_iff_ne]; exact ⟨Ne.symm, Ne.symm⟩)
  rw [this]
  cases (y != x) <;> cases (x != v) <;> cases (y != v) <;> cases red v x <;> cases red v y <;> cases red x y <;> rfl

/-- bilans: w niepustym V istnieje wierzchołek, w którym strona niebieska nie przeważa -/
theorem bilans {red : Nat → Nat → Bool} (hs : Symm red) (V : List Nat) (hne : V ≠ []) :
    ∃ v ∈ V, eW red (blueNbhd red V v) + 2 * ((redNbhd red V v).length * (redNbhd red V v).length)
      ≤ V.length * (redNbhd red V v).length + eW red (redNbhd red V v) := by
  apply Classical.byContradiction
  intro h
  have h' : ∀ v ∈ V, V.length * (redNbhd red V v).length + eW red (redNbhd red V v)
      < eW red (blueNbhd red V v) + 2 * ((redNbhd red V v).length * (redNbhd red V v).length) := by
    intro v hv
    apply Classical.byContradiction
    intro hn
    exact h ⟨v, hv, by omega⟩
  have T := tozsamosc2 hs V
  have S := sumaF_lt V hne h'
  rw [sumaF_plus, sumaF_plus, sumaF_razy, sumaF_razy] at S
  rw [sumaF_eq V (fun x _ => eM_eW red V x), sumaF_eq V (fun x _ => eP_eW red V x),
    sumaF_eq V (fun x _ => stopR_dl hs V x),
    sumaF_eq (f := fun x => stopR red V x * stopR red V x) V (fun x _ => by rw [stopR_dl hs V x])] at T
  omega

/-- rozmiary sąsiedztw -/
theorem rozmiary (s t p q : Nat) (hp : Ramsey (s + 1) (t + 2) p) (hq : Ramsey (s + 2) (t + 1) q)
    {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup) (hr : ¬ HasRed red V (s + 2))
    (hb : ¬ HasBlue red V (t + 2)) {v : Nat} (hv : v ∈ V) :
    (redNbhd red V v).length < p ∧ (blueNbhd red V v).length < q ∧
      (redNbhd red V v).length + (blueNbhd red V v).length + 1 = V.length := by
  have g1 := redNbhd_good (s + 1) (t + 1) red hs V hr hb v hv
  have g2 := blueNbhd_good (s + 1) (t + 1) red hs V hr hb v hv
  refine ⟨?_, ?_, ?_⟩
  · apply Nat.lt_of_not_le; intro h
    rcases hp red hs _ (nodup_filter _ V hV) h with h | h
    · exact g1.1 h
    · exact g1.2 h
  · apply Nat.lt_of_not_le; intro h
    rcases hq red hs _ (nodup_filter _ V hV) h with h | h
    · exact g2.1 h
    · exact g2.2 h
  · have h3 := red_blue_split red V v
    have h4 := len_others V hV v hv
    unfold redNbhd blueNbhd
    omega

/-- **Prawo z tabelami krawędzi.** EA: góra dla 2e w typie (s-1,t); EB: dół dla 2e w typie (s,t-1). -/
theorem prawo_tabel (s t p q n : Nat) (EA EB : Nat → Nat) (hn : 0 < n)
    (hp : Ramsey (s + 1) (t + 2) p) (hq : Ramsey (s + 2) (t + 1) q)
    (hA : ∀ red, Symm red → ∀ U : List Nat, U.Nodup → ¬ HasRed red U (s + 1) → ¬ HasBlue red U (t + 2) → eW red U ≤ EA U.length)
    (hB : ∀ red, Symm red → ∀ U : List Nat, U.Nodup → ¬ HasRed red U (s + 2) → ¬ HasBlue red U (t + 1) → EB U.length ≤ eW red U)
    (hF : ∀ d, d < p → ∀ m, m < q → d + m + 1 = n → n * d + EA d < EB m + 2 * (d * d)) :
    Ramsey (s + 2) (t + 2) n := by
  intro red hs V hV hl
  apply Classical.byContradiction
  intro hno
  let W := V.take n
  have hWn : W.Nodup := List.Nodup.sublist (List.take_sublist n V) hV
  have hWl : W.length = n := by simp [W]; omega
  have hWV : ∀ x ∈ W, x ∈ V := fun x hx => List.mem_of_mem_take hx
  have hr : ¬ HasRed red W (s + 2) := fun h => hno (Or.inl (twarda_rosnie_red red W V hWV _ h))
  have hb : ¬ HasBlue red W (t + 2) := fun h => hno (Or.inr (twarda_rosnie_blue red W V hWV _ h))
  have hne : W ≠ [] := by intro h; rw [h] at hWl; simp at hWl; omega
  obtain ⟨v, hv, hbil⟩ := bilans hs W hne
  obtain ⟨r1, r2, r3⟩ := rozmiary s t p q hp hq hs hWn hr hb hv
  have g1 := redNbhd_good (s + 1) (t + 1) red hs W hr hb v hv
  have g2 := blueNbhd_good (s + 1) (t + 1) red hs W hr hb v hv
  have a1 := hA red hs _ (nodup_filter _ W hWn) g1.1 g1.2
  have b1 := hB red hs _ (nodup_filter _ W hWn) g2.1 g2.2
  have F := hF _ r1 _ r2 (by omega)
  rw [hWl] at hbil
  unfold redNbhd blueNbhd at *
  omega

/-- góra z liczby a = R(s-2,t): każdy czerwony stopień wewnątrz ≤ a - 1 -/
theorem gora_z_liczby (s t a : Nat) (ha : Ramsey s (t + 2) a) (red : Nat → Nat → Bool) (hs : Symm red)
    (U : List Nat) (hU : U.Nodup) (hr : ¬ HasRed red U (s + 1)) (hb : ¬ HasBlue red U (t + 2)) :
    eW red U ≤ U.length * (a - 1) := by
  unfold eW
  rw [← suma_stala_lista (fun _ => a - 1) (a - 1) U (fun _ _ => rfl)]
  apply sumaF_le
  intro x hx
  have g := redNbhd_good s (t + 1) red hs U hr hb x hx
  have : (redNbhd red U x).length < a := by
    apply Nat.lt_of_not_le; intro h
    rcases ha red hs _ (nodup_filter _ U hU) h with h | h
    · exact g.1 h
    · exact g.2 h
  omega

/-- dół z liczby b = R(s,t-2): każdy niebieski stopień wewnątrz ≤ b - 1, więc czerwony ≥ |U| - b -/
theorem dol_z_liczby (s t b : Nat) (hbR : Ramsey (s + 2) t b) (red : Nat → Nat → Bool) (hs : Symm red)
    (U : List Nat) (hU : U.Nodup) (hr : ¬ HasRed red U (s + 2)) (hb : ¬ HasBlue red U (t + 1)) :
    U.length * (U.length - b) ≤ eW red U := by
  unfold eW
  rw [← suma_stala_lista (fun _ => U.length - b) (U.length - b) U (fun _ _ => rfl)]
  apply sumaF_le
  intro x hx
  have g := blueNbhd_good (s + 1) t red hs U hr hb x hx
  have : (blueNbhd red U x).length < b := by
    apply Nat.lt_of_not_le; intro h
    rcases hbR red hs _ (nodup_filter _ U hU) h with h | h
    · exact g.1 h
    · exact g.2 h
  have h3 := red_blue_split red U x
  have h4 := len_others U hU x hx
  unfold redNbhd blueNbhd at *
  omega

/-- **PRAWO LICZB.** R(s+2,t+2) ≤ n z czterech liczb tabeli i jednej nierówności. -/
theorem prawo_liczb (s t p q a b n : Nat) (hn : 0 < n)
    (hp : Ramsey (s + 1) (t + 2) p) (hq : Ramsey (s + 2) (t + 1) q) (ha : Ramsey s (t + 2) a) (hb : Ramsey (s + 2) t b)
    (hF : ∀ d, d < p → ∀ m, m < q → d + m + 1 = n → n * d + d * (a - 1) < m * (m - b) + 2 * (d * d)) :
    Ramsey (s + 2) (t + 2) n :=
  prawo_tabel s t p q n (fun d => d * (a - 1)) (fun m => m * (m - b)) hn hp hq
    (fun red hs U hU h1 h2 => gora_z_liczby s t a ha red hs U hU h1 h2)
    (fun red hs U hU h1 h2 => dol_z_liczby s t b hb red hs U hU h1 h2) hF

/-- R(4,5) ≤ 30 z samych liczb 14, 18, 5, 9 (bez solvera, bez listy grafów). -/
theorem R45_le_30 : Ramsey 4 5 30 :=
  prawo_liczb 2 3 14 18 5 9 30 (by decide) R35_le_14 R44_le_18 (ramsey_two 4) (ramsey_symm _ _ _ R34_le_9) (by decide)

/-- Minimalne 2e (czerwone) w grafach (4,4) na m = 13..17 wierzchołkach; liczby z pełnych list McKaya. ZAŁOŻENIE, nie twierdzenie Lean. -/
def tab44 (m : Nat) : Nat := if m = 17 then 136 else if m = 16 then 120 else if m = 15 then 100 else if m = 14 then 82 else if m = 13 then 66 else 0

def Tabela44 : Prop := ∀ red, Symm red → ∀ U : List Nat, U.Nodup → ¬ HasRed red U 4 → ¬ HasBlue red U 4 → tab44 U.length ≤ eW red U

/-- R(4,5) ≤ 28 z liczb tabeli i pięciu liczb krawędzi (4,4). -/
theorem R45_le_28 (T : Tabela44) : Ramsey 4 5 28 :=
  prawo_tabel 2 3 14 18 28 (fun d => d * 4) tab44 (by decide) R35_le_14 R44_le_18
    (fun red hs U hU h1 h2 => gora_z_liczby 2 3 5 (ramsey_two 4) red hs U hU h1 h2) (fun red hs U hU h1 h2 => T red hs U hU h1 h2) (by decide)

/-- Przy 27 wierzchołkach same liczby zostawiają JEDEN przypadek: wierzchołek z 12 czerwonymi i 14 niebieskimi sąsiadami,
    w którym niebieska strona ma najwyżej 42 czerwone krawędzie. -/
theorem R45_27_jeden_przypadek (T : Tabela44) (red : Nat → Nat → Bool) (hs : Symm red) (V : List Nat) (hV : V.Nodup)
    (hl : V.length = 27) (hr : ¬ HasRed red V 4) (hb : ¬ HasBlue red V 5) :
    ∃ v ∈ V, (redNbhd red V v).length = 12 ∧ (blueNbhd red V v).length = 14 ∧ eW red (blueNbhd red V v) ≤ 84 := by
  have hne : V ≠ [] := by intro h; rw [h] at hl; simp at hl
  obtain ⟨v, hv, hbil⟩ := bilans hs V hne
  obtain ⟨r1, r2, r3⟩ := rozmiary 2 3 14 18 R35_le_14 R44_le_18 hs hV hr hb hv
  have g1 := redNbhd_good 3 4 red hs V hr hb v hv
  have g2 := blueNbhd_good 3 4 red hs V hr hb v hv
  have a1 := gora_z_liczby 2 3 5 (ramsey_two 4) red hs _ (nodup_filter _ V hV) g1.1 g1.2
  have b1 := T red hs _ (nodup_filter _ V hV) g2.1 g2.2
  refine ⟨v, hv, ?_⟩
  rw [hl] at hbil r3
  change eW red (redNbhd red V v) ≤ (redNbhd red V v).length * (5 - 1) at a1
  change tab44 (blueNbhd red V v).length ≤ eW red (blueNbhd red V v) at b1
  generalize eW red (blueNbhd red V v) = y at *
  generalize eW red (redNbhd red V v) = x at *
  generalize (redNbhd red V v).length = d at *
  generalize (blueNbhd red V v).length = m at *
  have hm : m = 26 - d := by omega
  subst hm
  have hd : d = 9 ∨ d = 10 ∨ d = 11 ∨ d = 12 ∨ d = 13 := by omega
  rcases hd with h | h | h | h | h <;> subst h <;> simp [tab44] at b1 hbil ⊢ <;> omega

/-- czerwone i niebieskie pary razem: m(m-1) -/
theorem eW_dopelnienie (red : Nat → Nat → Bool) (U : List Nat) (hU : U.Nodup) :
    eW red U + eW (fun x y => !red x y) U = U.length * (U.length - 1) := by
  unfold eW
  rw [← sumaF_plus, ← suma_stala_lista (fun _ => U.length - 1) (U.length - 1) U (fun _ _ => rfl)]
  apply sumaF_eq
  intro x hx
  have h3 := red_blue_split red U x
  have h4 := len_others U hU x hx
  have h5 : (redNbhd (fun x y => !red x y) U x).length = (U.filter (fun y => y != x && !red x y)).length := rfl
  show (redNbhd red U x).length + (redNbhd (fun x y => !red x y) U x).length = U.length - 1
  rw [h5]
  unfold redNbhd
  omega

/-- **Prawo liczb dla (5,5).** E2 m: góra dla 2·(krawędzi czerwonych) w grafach typu (4,5) na m wierzchołkach.
    Jeśli dla każdego podziału d + m = n - 1:  n·d + E2 d + E2 m < m(m-1) + 2d², to R(5,5) ≤ n. Zostaje sama arytmetyka. -/
theorem prawo_55 (n : Nat) (E2 : Nat → Nat) (hn : 0 < n) (h45 : Ramsey 4 5 25)
    (hE : ∀ red, Symm red → ∀ U : List Nat, U.Nodup → ¬ HasRed red U 4 → ¬ HasBlue red U 5 → eW red U ≤ E2 U.length)
    (hF : ∀ d, d < 25 → ∀ m, m < 25 → d + m + 1 = n → n * d + E2 d + E2 m < m * (m - 1) + 2 * (d * d)) :
    Ramsey 5 5 n := by
  refine prawo_tabel 3 3 25 25 n E2 (fun m => m * (m - 1) - E2 m) hn h45 (ramsey_symm _ _ _ h45) hE ?_ ?_
  · intro red hs U hU hr hb
    have h1 : ¬ HasRed (fun x y => !red x y) U 4 := fun h => hb (hasRed_compl h)
    have h2 : ¬ HasBlue (fun x y => !red x y) U 5 := fun h => hr (hasBlue_compl h)
    have a := hE _ (compl_symm hs) U hU h1 h2
    have b := eW_dopelnienie red U hU
    show U.length * (U.length - 1) - E2 U.length ≤ eW red U
    omega
  · intro d hd m hm h
    have := hF d hd m hm h
    show n * d + E2 d < m * (m - 1) - E2 m + 2 * (d * d)
    omega

/-- **Filtr** (bez żadnych założeń o grafie): w każdym kolorowaniu n ≥ 1 wierzchołków istnieje wierzchołek, przy którym
    2·(czerwone krawędzie w czerwonym sąsiedztwie) + 2·(niebieskie w niebieskim) ≥ m(m-1) + 2d² - n·d.
    Wystarczy więc wykluczyć sklejenia par (A, C) spełniających tę jedną nierówność. -/
theorem filtr {red : Nat → Nat → Bool} (hs : Symm red) (V : List Nat) (hV : V.Nodup) (hne : V ≠ []) :
    ∃ v ∈ V, (blueNbhd red V v).length * ((blueNbhd red V v).length - 1) + 2 * ((redNbhd red V v).length * (redNbhd red V v).length)
      ≤ V.length * (redNbhd red V v).length + eW red (redNbhd red V v) + eW (fun x y => !red x y) (blueNbhd red V v) := by
  obtain ⟨v, hv, h⟩ := bilans hs V hne
  have e := eW_dopelnienie red (blueNbhd red V v) (nodup_filter _ V hV)
  exact ⟨v, hv, by omega⟩

end RamseyCore
