import RamseyCore.C1Algebra
import RamseyCore.Warstwy43

/-!
  Odległość profili D(u, v) i wymuszona przebudowa w K43 (twierdzenie i dowód GPT, 1.01.2027; formalizacja Claude). Lean 4 core.

  D(u, v) = liczba wierzchołków w ≠ u, v, do których u i v mają krawędzie różnych kolorów.
  * `suma_D`: Σ_u Σ_v D(u, v) = 2 Σ_w d_R(w) d_B(w)   (pary uporządkowane; każde w rozdziela pary czerwony/niebieski)
  * `parzystosc_D`: dla u ≠ v: D(u, v) ≡ d_R(u) + d_R(v) (mod 2)
  * `para_D22`: przy R(4,5) = 25 w każdym dobrym K43 istnieją u ≠ v z D(u, v) ≥ 22.
    Dowód: Σ D ≥ 2·43·432 = 37 152 (okno stopni 18–24), a gdyby wszystkie D ≤ 21, to pary o stopniach tej samej
    parzystości (≥ 882 uporządkowanych, bo 43 jest nieparzyste) mają D ≤ 20 i Σ D ≤ 21·1806 − 882 = 37 044.
  Wniosek (`przebudowa`): G − v z profilem u zamienionym na profil v to G − u, więc dobre K43 daje dobre K42,
  w którym przy jednym wierzchołku można jednocześnie zmienić ≥ 22 krawędzi.
-/

namespace RamseyCore

def dR (red : Nat → Nat → Bool) (V : List Nat) (x : Nat) : Nat := (V.filter (fun y => y != x && red x y)).length
def dB (red : Nat → Nat → Bool) (V : List Nat) (x : Nat) : Nat := (V.filter (fun y => y != x && !red x y)).length
def Dp (red : Nat → Nat → Bool) (V : List Nat) (u v : Nat) : Nat :=
  (V.filter (fun w => w != u && w != v && red u w != red v w)).length

def ind1 (b : Bool) : Nat := if b then 1 else 0

theorem suma_mul_r {α : Type} (f : α → Nat) (c : Nat) : ∀ L : List α, (L.map (fun x => f x * c)).sum = (L.map f).sum * c
  | [] => by simp
  | a :: L => by simp [suma_mul_r f c L, Nat.add_mul]

theorem dl_ind1 (p : Nat → Bool) (L : List Nat) : (L.filter p).length = (L.map (fun y => ind1 (p y))).sum := by
  rw [dl_ind]; rfl

/-- w liście bez powtórzeń v występuje dokładnie raz -/
theorem raz {V : List Nat} (hV : V.Nodup) {v : Nat} (hv : v ∈ V) : (V.map (fun w => ind1 (w == v))).sum = 1 := by
  induction V with
  | nil => simp at hv
  | cons x V ih =>
    have hx := List.nodup_cons.mp hV
    simp only [List.map_cons, List.sum_cons]
    rcases List.mem_cons.mp hv with h | h
    · subst h
      have : (V.map (fun w => ind1 (w == v))).sum = 0 := by
        rw [suma_eq _ (fun _ => 0) _ (fun w hw => by
          have : w ≠ v := fun e => hx.1 (e ▸ hw)
          simp [ind1, this]), suma_zero]
      rw [this]; simp [ind1]
    · have hxv : x ≠ v := fun e => hx.1 (e ▸ h)
      have e : ind1 (x == v) = 0 := by simp [ind1, hxv]
      rw [e, ih hx.2 h]

/-- **Σ D = 2 Σ d_R d_B** -/
theorem suma_D {red : Nat → Nat → Bool} (hs : Symm red) (V : List Nat) :
    (V.map (fun u => (V.map (fun v => Dp red V u v)).sum)).sum =
      2 * (V.map (fun w => dR red V w * dB red V w)).sum := by
  unfold Dp
  simp only [dl_ind1]
  -- Σ_u Σ_v Σ_w = Σ_w Σ_u Σ_v
  rw [suma_eq _ (fun u => (V.map (fun w => (V.map (fun v =>
      ind1 (w != u && w != v && red u w != red v w))).sum)).sum) _ (fun u _ => suma_zamiana _ _ _), suma_zamiana]
  rw [← suma_mul_c]
  apply suma_eq; intro w _
  have pkt : ∀ u v, ind1 (w != u && w != v && red u w != red v w) =
      ind1 (u != w && red w u) * ind1 (v != w && !red w v) + ind1 (u != w && !red w u) * ind1 (v != w && red w v) := by
    intro u v
    rw [hs u w, hs v w]
    rw [bne_symm w u, bne_symm w v]
    cases (u != w) <;> cases (v != w) <;> cases red w u <;> cases red w v <;> rfl
  rw [suma_eq _ (fun u => (V.map (fun v => ind1 (u != w && red w u) * ind1 (v != w && !red w v) +
      ind1 (u != w && !red w u) * ind1 (v != w && red w v))).sum) _ (fun u _ => suma_eq _ _ _ (fun v _ => pkt u v))]
  rw [suma_eq _ (fun u => ind1 (u != w && red w u) * dB red V w + ind1 (u != w && !red w u) * dR red V w) _ (fun u _ => by
    rw [suma_dod, suma_mul_c, suma_mul_c, dB, dR, dl_ind1, dl_ind1])]
  rw [suma_dod, suma_mul_r, suma_mul_r, ← dl_ind1, ← dl_ind1]
  unfold dR dB; rw [Nat.mul_comm (List.length _) (List.length (V.filter (fun y => y != w && !red w y)))]
  omega

/-- **parzystość**: d_R(u) + d_R(v) = D(u, v) + 2·(wspólni czerwoni) + 2·[uv czerwona] -/
theorem parzystosc_D {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup) {u v : Nat}
    (hu : u ∈ V) (hv : v ∈ V) (huv : u ≠ v) : (dR red V u + dR red V v) % 2 = Dp red V u v % 2 := by
  unfold dR Dp; simp only [dl_ind1]
  have pkt : ∀ w, ind1 (w != u && red u w) + ind1 (w != v && red v w) =
      ind1 (w != u && w != v && red u w != red v w) + 2 * ind1 (w != u && w != v && red u w && red v w)
        + ind1 (w == v && red u v) + ind1 (w == u && red v u) := by
    intro w
    by_cases h1 : w = u
    · subst h1; simp [ind1, huv]
    · by_cases h2 : w = v
      · subst h2; simp [ind1, h1]
      · have e1 : (w == u) = false := by simp [h1]
        have e2 : (w == v) = false := by simp [h2]
        have e3 : (w != u) = true := by simp [h1]
        have e4 : (w != v) = true := by simp [h2]
        simp only [ind1, e1, e2, e3, e4, Bool.true_and, Bool.false_and]
        cases red u w <;> cases red v w <;> rfl
  have hs1 := suma_eq _ _ V (fun w _ => pkt w)
  rw [suma_dod, suma_dod, suma_dod, suma_dod, suma_mul_c] at hs1
  have r1 : (V.map (fun w => ind1 (w == v && red u v))).sum = ind1 (red u v) := by
    rw [suma_eq _ (fun w => ind1 (w == v) * ind1 (red u v)) _ (fun w _ => by
      unfold ind1; cases (w == v) <;> cases red u v <;> rfl), suma_mul_r, raz hV hv, Nat.one_mul]
  have r2 : (V.map (fun w => ind1 (w == u && red v u))).sum = ind1 (red u v) := by
    rw [suma_eq _ (fun w => ind1 (w == u) * ind1 (red u v)) _ (fun w _ => by
      rw [hs v u]; unfold ind1; cases (w == u) <;> cases red u v <;> rfl), suma_mul_r, raz hV hu, Nat.one_mul]
  omega

theorem iloczyn_432 (d : Nat) (h1 : 18 ≤ d) (h2 : d ≤ 24) : 432 ≤ d * (42 - d) := by
  have : d = 18 ∨ d = 19 ∨ d = 20 ∨ d = 21 ∨ d = 22 ∨ d = 23 ∨ d = 24 := by omega
  rcases this with h | h | h | h | h | h | h <;> subst h <;> decide

theorem kwadraty_925 : ∀ e, e ≤ 43 → 925 ≤ e * e + (43 - e) * (43 - e) := by
  have : (List.range 44).all (fun e => decide (925 ≤ e * e + (43 - e) * (43 - e))) = true := by decide
  intro e he
  have := List.all_eq_true.mp this e (List.mem_range.mpr (by omega))
  simpa using this

/-- **para_D22** (GPT): w każdym dobrym K43 (przy R(4,5) = 25) są u ≠ v z D(u, v) ≥ 22 -/
theorem para_D22 (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hn : V.length = 43) (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) :
    ∃ u ∈ V, ∃ v ∈ V, u ≠ v ∧ 22 ≤ Dp red V u v := by
  apply Classical.byContradiction; intro hne
  have hD : ∀ u ∈ V, ∀ v ∈ V, u ≠ v → Dp red V u v ≤ 21 := by
    intro u hu v hv huv
    apply Classical.byContradiction; intro h
    exact hne ⟨u, hu, v, hv, huv, by omega⟩
  have okno : ∀ w ∈ V, 18 ≤ dR red V w ∧ dR red V w ≤ 24 ∧ dR red V w + dB red V w = 42 :=
    fun w hw => stopnie43 h45 red hs V hV hn hr hb w hw
  -- dolna granica
  have low := suma_le (fun _ => 432) (fun w => dR red V w * dB red V w) V (fun w hw => by
    obtain ⟨h1, h2, h3⟩ := okno w hw
    have : dB red V w = 42 - dR red V w := by omega
    rw [this]; exact iloczyn_432 _ h1 h2)
  rw [suma_stala', hn] at low
  have hS := suma_D hs V
  -- górna granica, punktowo
  let par := fun x => dR red V x % 2 == 0
  have pkt : ∀ u ∈ V, ∀ v ∈ V, Dp red V u v + ind1 (u != v && (par u == par v)) ≤ 21 * ind1 (u != v) := by
    intro u hu v hv
    by_cases huv : u = v
    · subst huv
      have : Dp red V u u = 0 := by
        unfold Dp; rw [List.length_eq_zero_iff, List.filter_eq_nil_iff]; intro w _; simp
      simp [this, ind1]
    · have h21 := hD u hu v hv huv
      have hpar := parzystosc_D hs hV hu hv huv
      have hne' : (u != v) = true := by simp [huv]
      rw [hne']
      by_cases hp : (par u == par v) = true
      · rw [hp]; simp only [ind1, Bool.true_and, ite_true]
        have hp' : (dR red V u % 2 == 0) = (dR red V v % 2 == 0) := by simpa [par] using hp
        have hm : dR red V u % 2 = dR red V v % 2 := by
          rcases Nat.mod_two_eq_zero_or_one (dR red V u) with h | h <;>
            rcases Nat.mod_two_eq_zero_or_one (dR red V v) with h' | h' <;> simp [h, h'] at hp' ⊢
        omega
      · have : (par u == par v) = false := by cases h : (par u == par v); rfl; exact absurd h hp
        rw [this]; simp only [ind1, Bool.true_and, Bool.false_eq_true, ite_true, ite_false]; omega
  have up := suma_le (fun u => (V.map (fun v => Dp red V u v + ind1 (u != v && (par u == par v)))).sum)
    (fun u => (V.map (fun v => 21 * ind1 (u != v))).sum) V (fun u hu => suma_le _ _ _ (fun v hv => pkt u hu v hv))
  have up2 : (V.map (fun u => (V.map (fun v => Dp red V u v)).sum)).sum +
      (V.map (fun u => (V.map (fun v => ind1 (u != v && (par u == par v)))).sum)).sum ≤
      21 * (V.map (fun u => (V.map (fun v => ind1 (u != v))).sum)).sum := by
    have := up; simp only [suma_dod, suma_mul_c] at this; exact this
  -- liczba par uporządkowanych
  have npar : (V.map (fun u => (V.map (fun v => ind1 (u != v))).sum)).sum = 43 * 42 := by
    rw [suma_eq _ (fun _ => 42) _ (fun u hu => by
      rw [← dl_ind1]; have := dl_bez hV hu
      have e : V.filter (fun v => u != v) = V.filter (· != u) := by
        apply List.filter_congr; intro x _; exact bne_symm u x
      rw [e]; omega), suma_stala', hn]
  -- pary tej samej parzystości
  let E := (V.filter (fun x => par x)).length
  have hEO : E + (V.filter (fun x => !par x)).length = 43 := by
    have := len_split (fun x => par x) V; omega
  have nsame : (V.map (fun u => (V.map (fun v => ind1 (u != v && (par u == par v)))).sum)).sum + 43
      = E * E + (43 - E) * (43 - E) := by
    have h1 : ∀ u ∈ V, (V.map (fun v => ind1 (u != v && (par u == par v)))).sum + 1
        = if par u then E else 43 - E := by
      intro u hu
      have e1 := suma_eq (fun v => ind1 (u != v && (par u == par v)) + ind1 (v == u))
        (fun v => ind1 (par v == par u)) V (fun v _ => by
          by_cases h : v = u
          · subst h; simp [ind1]
          · have : (u != v) = true := by simp; exact Ne.symm h
            simp [ind1, this, h]; cases par u <;> cases par v <;> rfl)
      rw [suma_dod, raz hV hu] at e1
      have e2 : (V.map (fun v => ind1 (par v == par u))).sum = if par u then E else 43 - E := by
        rw [← dl_ind1]
        cases hpu : par u
        · simp only [Bool.false_eq_true, ite_false]
          have : (V.filter (fun x => par x == false)).length = (V.filter (fun x => !par x)).length := by
            congr 1 <;> (apply List.filter_congr; intro x _; cases par x <;> rfl)
          omega
        · simp only [ite_true]
          show (V.filter (fun x => par x == true)).length = (V.filter (fun x => par x)).length
          congr 1 <;> (apply List.filter_congr; intro x _; cases par x <;> rfl)
      omega
    have s1 := suma_eq _ _ V h1
    rw [suma_dod, suma_stala', hn] at s1
    have s2 : (V.map (fun u => if par u then E else 43 - E)).sum = E * E + (43 - E) * (43 - E) := by
      rw [suma_eq _ (fun u => E * ind1 (par u) + (43 - E) * ind1 (!par u)) _ (fun u _ => by
        cases par u <;> simp [ind1]), suma_dod, suma_mul_c, suma_mul_c, ← dl_ind1, ← dl_ind1]
      have : (V.filter (fun u => !par u)).length = 43 - E := by omega
      rw [this]
    omega
  have k925 := kwadraty_925 E (by omega)
  omega

theorem nodup_map_na (f : Nat → Nat) : ∀ L : List Nat, (∀ x ∈ L, ∀ y ∈ L, f x = f y → x = y) → L.Nodup → (L.map f).Nodup
  | [], _, _ => List.nodup_nil
  | a :: L, h, hn => by
    have hn' := List.nodup_cons.mp hn
    simp only [List.map_cons]
    refine List.nodup_cons.mpr ⟨fun hm => ?_, nodup_map_na f L (fun x hx y hy e => h x (List.mem_cons_of_mem _ hx) y
      (List.mem_cons_of_mem _ hy) e) hn'.2⟩
    obtain ⟨b, hb, e⟩ := List.mem_map.mp hm
    have := h a (List.mem_cons_self ..) b (List.mem_cons_of_mem _ hb) e.symm
    exact hn'.1 (this ▸ hb)

/-- przebudowa: u dostaje profil v (f u = v, poza tym f = id) -/
def podstaw (red : Nat → Nat → Bool) (u v : Nat) : Nat → Nat → Bool :=
  fun x y => red (if x = u then v else x) (if y = u then v else y)

theorem podstaw_symm {red : Nat → Nat → Bool} (hs : Symm red) (u v : Nat) : Symm (podstaw red u v) :=
  fun x y => hs _ _

theorem klika_podstaw {red : Nat → Nat → Bool} {V : List Nat} (hV : V.Nodup) {u v : Nat} (hu : u ∈ V) (hv : v ∈ V)
    (huv : u ≠ v) (c : Bool) {K : List Nat} (hKW : ∀ x ∈ K, x ∈ V.erase v) (hK : K.Nodup)
    (hc : ∀ x ∈ K, ∀ y ∈ K, x ≠ y → podstaw red u v x y = c) :
    ∃ K' : List Nat, (∀ x ∈ K', x ∈ V) ∧ K'.length = K.length ∧ K'.Nodup ∧ ∀ x ∈ K', ∀ y ∈ K', x ≠ y → red x y = c := by
  let f := fun x => if x = u then v else x
  have hvW : v ∉ V.erase v := fun h => ((List.Nodup.mem_erase_iff hV).mp h).1 rfl
  have finj : ∀ x ∈ K, ∀ y ∈ K, f x = f y → x = y := by
    intro x hx y hy e
    simp only [f] at e
    by_cases h1 : x = u <;> by_cases h2 : y = u <;> simp only [h1, h2, ite_true, ite_false] at e
    · rw [h1, h2]
    · exact absurd (e ▸ hKW y hy) hvW
    · exact absurd (e ▸ hKW x hx) hvW
    · exact e
  refine ⟨K.map f, fun x hx => ?_, by simp, ?_, fun x hx y hy hxy => ?_⟩
  · obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hx
    simp only [f]; split
    · exact hv
    · exact List.mem_of_mem_erase (hKW a ha)
  · exact nodup_map_na f K finj hK
  · obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hx
    obtain ⟨b, hb, rfl⟩ := List.mem_map.mp hy
    have hab : a ≠ b := fun e => hxy (e ▸ rfl)
    exact hc a ha b hb hab

/-- **przebudowa**: w dobrym K_n zamiana profilu u na profil v na V ∖ {v} daje dobre kolorowanie -/
theorem przebudowa {red : Nat → Nat → Bool} {V : List Nat} (hV : V.Nodup) {u v : Nat} (hu : u ∈ V) (hv : v ∈ V)
    (huv : u ≠ v) (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) :
    ¬ HasRed (podstaw red u v) (V.erase v) 5 ∧ ¬ HasBlue (podstaw red u v) (V.erase v) 5 := by
  constructor
  · rintro ⟨K, hKW, hl, hK⟩
    obtain ⟨K', h1, h2, h3, h4⟩ := klika_podstaw hV hu hv huv true hKW hK.1 hK.2
    exact hr ⟨K', h1, by omega, h3, h4⟩
  · rintro ⟨K, hKW, hl, hK⟩
    obtain ⟨K', h1, h2, h3, h4⟩ := klika_podstaw hV hu hv huv false hKW hK.1 hK.2
    exact hb ⟨K', h1, by omega, h3, h4⟩

/-- liczba krawędzi przy u zmienionych przez przebudowę = D(u, v) -/
theorem przebudowa_zmiany {red : Nat → Nat → Bool} {V : List Nat} (hV : V.Nodup) (u v : Nat) :
    ((V.erase v).filter (fun w => w != u && podstaw red u v u w != red u w)).length = Dp red V u v := by
  rw [hV.erase_eq_filter, List.filter_filter]
  unfold Dp; congr 1; apply List.filter_congr; intro w _
  unfold podstaw
  by_cases h1 : w = u
  · simp [h1]
  · by_cases h2 : w = v
    · simp [h2]
    · have e1 : (w != u) = true := by simp [h1]
      have e2 : (w != v) = true := by simp [h2]
      simp only [e1, e2, ite_true, h1, ite_false, Bool.true_and]
      cases red v w <;> cases red u w <;> rfl

/-- **wniosek**: jeśli istnieje dobre K43, to istnieje dobre K42 (V ∖ {v} z przebudową), w którym przy wierzchołku u
    jednocześnie zmieniono co najmniej 22 krawędzie (przy R(4,5) = 25) -/
theorem wymuszona_przebudowa (h45 : Ramsey 4 5 25) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hn : V.length = 43) (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) :
    ∃ u ∈ V, ∃ v ∈ V, u ≠ v ∧ (V.erase v).length = 42 ∧ ¬ HasRed red (V.erase v) 5 ∧ ¬ HasBlue red (V.erase v) 5 ∧
      ¬ HasRed (podstaw red u v) (V.erase v) 5 ∧ ¬ HasBlue (podstaw red u v) (V.erase v) 5 ∧
      22 ≤ ((V.erase v).filter (fun w => w != u && podstaw red u v u w != red u w)).length := by
  obtain ⟨u, hu, v, hv, huv, h22⟩ := para_D22 h45 hs hV hn hr hb
  obtain ⟨p1, p2⟩ := przebudowa hV hu hv huv hr hb
  refine ⟨u, hu, v, hv, huv, by rw [List.length_erase_of_mem hv]; omega, ?_, ?_, p1, p2, by rw [przebudowa_zmiany hV]; exact h22⟩
  · rintro ⟨K, h1, h2, h3⟩; exact hr ⟨K, fun x hx => List.mem_of_mem_erase (h1 x hx), h2, h3⟩
  · rintro ⟨K, h1, h2, h3⟩; exact hb ⟨K, fun x hx => List.mem_of_mem_erase (h1 x hx), h2, h3⟩

end RamseyCore
