import RamseyCore.Stopien21
import RamseyCore.Exact

/-!
  Czerwona K4 w niebieskim sąsiedztwie (propozycja GPT na podstawie notatek M. Machury: kryształ (4,4,17) i R(4,4) = 18;
  sprawdzona i sformalizowana przez Claude, 31.12.2026). Lean 4 core.

  Redukcja potrzebuje wykluczenia stopnia 24 tylko w K43. Tam B (niebieskie sąsiedztwo v) ma 18 wierzchołków
  i nie ma niebieskiej K4 (z v dałaby niebieską K5), więc z R(4,4) = 18 (`R44_le_18`, udowodnione w Lean) B zawiera
  czerwoną K4 Q. Usunięcie wierzchołka B spoza Q daje dobre K42 ze stopniem 24, w którym B (17 wierzchołków) zawiera
  czerwoną K4. Przypadek „B bez czerwonej K4” (B = kryształ (4,4,17)) w ogóle nie jest potrzebny.

  * `brak43_24_z_czworki`: z `PrzypadekII` (brak dobrego K42 ze stopniem 24 i czerwoną K4 w B) wynika `BrakStopnia43 24`.
  * `sklej_czerwone`: czerwone kliki S, T połączone czerwono, |S| + |T| = 5 ⇒ czerwona K5. Stąd tabela przecięć:
    dla j wierzchołków Q wspólne czerwone sąsiedztwo w A nie zawiera czerwonej K_{5−j}; w szczególności
    S₁ ∩ S₂ ∩ S₃ ∩ S₄ = ∅ (`czworka_bez_wspolnego`).
  * `redukcja_czworka`: R(5,5) ≤ 43 wynika z `PrzypadekII`, `BrakStopnia42 23` i `BrakStopnia43 22`.
-/

namespace RamseyCore

/-- przypadek II: dobre K42, wierzchołek v czerwonego stopnia 24, czerwona K4 wśród niebieskich sąsiadów v — niemożliwe -/
def PrzypadekII : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 42 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∀ v ∈ V, (redNbhd red V v).length = 24 →
    ∀ Q : List Nat, Q.length = 4 → RedClique red Q → (∀ x ∈ Q, x ∈ V ∧ x ≠ v ∧ red v x = false) → False

/-- lista bez powtórzeń zawarta w Q nie jest dłuższa od Q -/
theorem dl_podzbioru : ∀ (L Q : List Nat), L.Nodup → (∀ x ∈ L, x ∈ Q) → L.length ≤ Q.length
  | [], _, _, _ => Nat.zero_le _
  | a :: L, Q, hn, h => by
    have ha := h a (List.mem_cons_self ..)
    have hL : ∀ x ∈ L, x ∈ Q.erase a := fun x hx =>
      (List.mem_erase_of_ne (fun (e : x = a) => (List.nodup_cons.mp hn).1 (e ▸ hx))).mpr (h x (List.mem_cons_of_mem a hx))
    have ih := dl_podzbioru L (Q.erase a) (List.nodup_cons.mp hn).2 hL
    rw [List.length_erase_of_mem ha] at ih
    have hp : 0 < Q.length := List.length_pos_of_mem ha
    simp only [List.length_cons]; omega

/-- **K43 ze stopniem 24 ⇒ K42 ze stopniem 24 i czerwoną K4 w B** (R(4,4) = 18); więc `PrzypadekII` ⇒ `BrakStopnia43 24` -/
theorem brak43_24_z_czworki (h45 : Ramsey 4 5 25) (hII : PrzypadekII) : BrakStopnia43 24 := by
  intro red hs V hV hl hr hb v hv hdeg
  obtain ⟨_, _, d3⟩ := stopnie43 h45 red hs V hV hl hr hb v hv
  have e1 : (redNbhd red V v).length = (V.filter (fun x => x != v && red v x)).length := rfl
  let B := V.filter (fun x => x != v && !red v x)
  have hBn : B.Nodup := hV.sublist List.filter_sublist
  have hBl : B.length = 18 := by simp only [B]; omega
  have memB : ∀ x ∈ B, x ∈ V ∧ x ≠ v ∧ red v x = false := by
    intro x hx
    have h := List.mem_filter.mp hx
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at h
    exact ⟨h.1, h.2.1, h.2.2⟩
  rcases R44_le_18 red hs B hBn (by omega) with ⟨Q, hQB, hQl, hQ⟩ | ⟨S, hSB, hSl, hSn, hSc⟩
  · -- czerwona K4 Q w B; wierzchołek w ∈ B spoza Q
    have hw : ∃ w ∈ B, w ∉ Q := by
      apply Classical.byContradiction; intro hne
      have hall : ∀ x ∈ B, x ∈ Q := fun x hx => Classical.byContradiction (fun hq => hne ⟨x, hx, hq⟩)
      have := dl_podzbioru B Q hBn hall; omega
    obtain ⟨w, hwB, hwQ⟩ := hw
    obtain ⟨hwV, hwv, hrw⟩ := memB w hwB
    let V' := V.erase w
    have hV'n : V'.Nodup := List.Nodup.erase w hV
    have hV'l : V'.length = 42 := by simp [V', List.length_erase_of_mem hwV, hl]
    have hsub : ∀ x ∈ V', x ∈ V := fun x hx => List.mem_of_mem_erase hx
    have hr' : ¬ HasRed red V' 5 := fun h' => hr (twarda_rosnie_red red V' V hsub 5 h')
    have hb' : ¬ HasBlue red V' 5 := fun h' => hb (twarda_rosnie_blue red V' V hsub 5 h')
    have hv' : v ∈ V' := (List.mem_erase_of_ne (fun h => hwv h.symm)).mpr hv
    have hlen : (redNbhd red V' v).length = (redNbhd red V v).length := by
      unfold redNbhd; apply filter_erase_len; simp [hrw]
    refine hII red hs V' hV'n hV'l hr' hb' v hv' (hlen.trans hdeg) Q hQl hQ (fun x hx => ?_)
    obtain ⟨hxV, hxv, hrx⟩ := memB x (hQB x hx)
    exact ⟨(List.mem_erase_of_ne (fun (e : x = w) => hwQ (e ▸ hx))).mpr hxV, hxv, hrx⟩
  · -- niebieska K4 S w B z v daje niebieską K5
    apply hb
    refine ⟨v :: S, ?_, by simp [hSl], ?_, ?_⟩
    · intro z hz; simp only [List.mem_cons] at hz; rcases hz with rfl | hz
      · exact hv
      · exact (memB z (hSB z hz)).1
    · exact List.nodup_cons.mpr ⟨fun h => (memB v (hSB v h)).2.1 rfl, hSn⟩
    · intro a ha b hb' hab
      simp only [List.mem_cons] at ha hb'
      rcases ha with rfl | ha <;> rcases hb' with rfl | hb'
      · exact absurd rfl hab
      · exact (memB b (hSB b hb')).2.2
      · rw [hs]; exact (memB a (hSB a ha)).2.2
      · exact hSc a ha b hb' hab

/-- sklejanie klik: czerwone kliki S i T, rozłączne, wszystkie krawędzie między nimi czerwone, razem 5 wierzchołków ⇒ czerwona K5 -/
theorem sklej_czerwone {red : Nat → Nat → Bool} (hs : Symm red) {V S T : List Nat}
    (hS : RedClique red S) (hT : RedClique red T) (hST : ∀ s ∈ S, ∀ t ∈ T, red s t = true)
    (hd : ∀ s ∈ S, s ∉ T) (hl : S.length + T.length = 5) (hV : ∀ x ∈ S ++ T, x ∈ V) : HasRed red V 5 := by
  refine ⟨S ++ T, hV, by simp [hl], ?_, ?_⟩
  · exact List.nodup_append.mpr ⟨hS.1, hT.1, fun a ha b hb e => hd a ha (e ▸ hb)⟩
  · intro a ha b hb hab
    rcases List.mem_append.mp ha with ha | ha <;> rcases List.mem_append.mp hb with hb | hb
    · exact hS.2 a ha b hb hab
    · exact hST a ha b hb
    · rw [hs]; exact hST b hb a ha
    · exact hT.2 a ha b hb hab

/-- S₁ ∩ S₂ ∩ S₃ ∩ S₄ = ∅: żaden wierzchołek nie jest czerwono połączony z całą czerwoną K4 Q (w dobrym kolorowaniu) -/
theorem czworka_bez_wspolnego {red : Nat → Nat → Bool} (hs : Symm red) {V Q : List Nat} (hr : ¬ HasRed red V 5)
    (hQ : RedClique red Q) (hQl : Q.length = 4) (hQV : ∀ x ∈ Q, x ∈ V)
    {a : Nat} (ha : a ∈ V) (haQ : a ∉ Q) (hred : ∀ x ∈ Q, red a x = true) : False := by
  apply hr
  refine sklej_czerwone hs (S := [a]) (T := Q) ⟨by simp, fun x hx y hy hxy => ?_⟩ hQ ?_ ?_ (by simp [hQl]) ?_
  · simp at hx hy; exact absurd (hx.trans hy.symm) hxy
  · intro s hs' t ht; simp at hs'; subst hs'; exact hred t ht
  · intro s hs'; simp at hs'; subst hs'; exact haQ
  · intro x hx; simp at hx; rcases hx with rfl | hx
    · exact ha
    · exact hQV x hx

/-- trzy wierzchołki Q: ich wspólne czerwone sąsiedztwo nie zawiera czerwonej krawędzi -/
theorem trzy_bez_krawedzi {red : Nat → Nat → Bool} (hs : Symm red) {V P : List Nat} (hr : ¬ HasRed red V 5)
    (hP : RedClique red P) (hPl : P.length = 3) (hPV : ∀ x ∈ P, x ∈ V)
    {a b : Nat} (ha : a ∈ V) (hb : b ∈ V) (hab : a ≠ b) (haP : a ∉ P) (hbP : b ∉ P) (hrab : red a b = true)
    (hra : ∀ x ∈ P, red a x = true) (hrb : ∀ x ∈ P, red b x = true) : False := by
  apply hr
  refine sklej_czerwone hs (S := [a, b]) (T := P) ⟨by simp [hab], fun x hx y hy hxy => ?_⟩ hP ?_ ?_ (by simp [hPl]) ?_
  · simp at hx hy
    rcases hx with rfl | rfl <;> rcases hy with rfl | rfl
    · exact absurd rfl hxy
    · exact hrab
    · rw [hs]; exact hrab
    · exact absurd rfl hxy
  · intro s hs' t ht; simp at hs'; rcases hs' with rfl | rfl
    · exact hra t ht
    · exact hrb t ht
  · intro s hs'; simp at hs'; rcases hs' with rfl | rfl
    · exact haP
    · exact hbP
  · intro x hx; simp at hx; rcases hx with rfl | rfl | hx
    · exact ha
    · exact hb
    · exact hPV x hx

/-- **niebiescy sąsiedzi x w B**: dla x w niebieskim sąsiedztwie B wierzchołka v co najwyżej 13 wierzchołków B jest z x niebiesko
    połączonych (niebieski trójkąt wśród nich z x i v dałby niebieską K5; z R(3,5) = 14). Przy |B| = 17 każdy x ma ≥ 3 czerwonych
    sąsiadów w B, a ich profile w A muszą być czerwono zgodne (wspólne czerwone sąsiedztwo bez czerwonego trójkąta) -/
theorem niebiescy_w_B {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hxb : red v x = false) :
    ((V.filter (fun y => y != v && !red v y)).filter (fun y => y != x && !red x y)).length ≤ 13 := by
  let C := (V.filter (fun y => y != v && !red v y)).filter (fun y => y != x && !red x y)
  have hCn : C.Nodup := (hV.sublist List.filter_sublist).sublist List.filter_sublist
  have memC : ∀ y ∈ C, y ∈ V ∧ y ≠ v ∧ red v y = false ∧ y ≠ x ∧ red x y = false := by
    intro y hy
    have h2 := List.mem_filter.mp hy
    have h1 := List.mem_filter.mp h2.1
    have a := h1.2; have b := h2.2
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at a b
    exact ⟨h1.1, a.1, a.2, b.1, b.2⟩
  apply Classical.byContradiction; intro hlen
  rcases ramsey_symm 3 5 14 R35_eq_14.1 red hs C hCn (Nat.lt_of_not_le hlen) with ⟨S, hSC, hSl, hSc⟩ | ⟨S, hSC, hSl, hSn, hSc⟩
  · exact hr ⟨S, fun y hy => (memC y (hSC y hy)).1, hSl, hSc⟩
  · apply hb
    refine ⟨x :: v :: S, ?_, by simp [hSl], ?_, ?_⟩
    · intro z hz; simp only [List.mem_cons] at hz; rcases hz with rfl | rfl | hz
      · exact hx
      · exact hv
      · exact (memC z (hSC z hz)).1
    · simp only [List.nodup_cons, List.mem_cons, not_or]
      exact ⟨⟨hxv, fun h => (memC x (hSC x h)).2.2.2.1 rfl⟩, fun h => (memC v (hSC v h)).2.1 rfl, hSn⟩
    · intro a ha b hb' hab
      simp only [List.mem_cons] at ha hb'
      rcases ha with rfl | rfl | ha <;> rcases hb' with rfl | rfl | hb'
      · exact absurd rfl hab
      · rw [hs]; exact hxb
      · exact (memC b (hSC b hb')).2.2.2.2
      · exact hxb
      · exact absurd rfl hab
      · exact (memC b (hSC b hb')).2.2.1
      · rw [hs]; exact (memC a (hSC a ha)).2.2.2.2
      · rw [hs]; exact (memC a (hSC a ha)).2.2.1
      · exact hSc a ha b hb' hab

/-- **ogólne prawo czerwonych sąsiadów w B** (każde piętro): bez czerwonej K_s i niebieskiej K_{r+2}, dla x w niebieskim
    sąsiedztwie B wierzchołka v mniej niż m wierzchołków B jest z x niebiesko połączonych, o ile R(s, r) ≤ m
    (niebieska K_r wśród nich z x i v dałaby niebieską K_{r+2}). Zatem x ma w B co najmniej |B| − m czerwonych sąsiadów. -/
theorem niebiescy_w_B_ogolnie {s r m : Nat} (hR : Ramsey s r m) {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat}
    (hV : V.Nodup) (hr : ¬ HasRed red V s) (hb : ¬ HasBlue red V (r + 2)) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hxb : red v x = false) :
    ((V.filter (fun y => y != v && !red v y)).filter (fun y => y != x && !red x y)).length < m := by
  let C := (V.filter (fun y => y != v && !red v y)).filter (fun y => y != x && !red x y)
  have hCn : C.Nodup := (hV.sublist List.filter_sublist).sublist List.filter_sublist
  have memC : ∀ y ∈ C, y ∈ V ∧ y ≠ v ∧ red v y = false ∧ y ≠ x ∧ red x y = false := by
    intro y hy
    have h2 := List.mem_filter.mp hy
    have h1 := List.mem_filter.mp h2.1
    have a := h1.2; have b := h2.2
    simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at a b
    exact ⟨h1.1, a.1, a.2, b.1, b.2⟩
  apply Classical.byContradiction; intro hlen
  rcases hR red hs C hCn (Nat.le_of_not_lt hlen) with ⟨S, hSC, hSl, hSc⟩ | ⟨S, hSC, hSl, hSn, hSc⟩
  · exact hr ⟨S, fun y hy => (memC y (hSC y hy)).1, hSl, hSc⟩
  · apply hb
    refine ⟨x :: v :: S, ?_, by simp [hSl], ?_, ?_⟩
    · intro z hz; simp only [List.mem_cons] at hz; rcases hz with rfl | rfl | hz
      · exact hx
      · exact hv
      · exact (memC z (hSC z hz)).1
    · simp only [List.nodup_cons, List.mem_cons, not_or]
      exact ⟨⟨hxv, fun h => (memC x (hSC x h)).2.2.2.1 rfl⟩, fun h => (memC v (hSC v h)).2.1 rfl, hSn⟩
    · intro a ha b hb' hab
      simp only [List.mem_cons] at ha hb'
      rcases ha with rfl | rfl | ha <;> rcases hb' with rfl | rfl | hb'
      · exact absurd rfl hab
      · rw [hs]; exact hxb
      · exact (memC b (hSC b hb')).2.2.2.2
      · exact hxb
      · exact absurd rfl hab
      · exact (memC b (hSC b hb')).2.2.1
      · rw [hs]; exact (memC a (hSC a ha)).2.2.2.2
      · rw [hs]; exact (memC a (hSC a ha)).2.2.1
      · exact hSc a ha b hb' hab

/-- piętro (5,5): x ∈ B ma < 14 niebieskich w B (R(5,3) = 14); przy |B| = 17 — co najmniej 3 czerwonych -/
theorem pietro55 {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hxb : red v x = false) :
    ((V.filter (fun y => y != v && !red v y)).filter (fun y => y != x && !red x y)).length < 14 :=
  niebiescy_w_B_ogolnie (ramsey_symm 3 5 14 R35_eq_14.1) hs hV hr hb hv hx hxv hxb

/-- piętro (4,5): x ∈ B ma < 9 niebieskich w B (R(4,3) = 9); przy |B| = 10 — co najmniej 1 czerwonego -/
theorem pietro45 {red : Nat → Nat → Bool} (hs : Symm red) {V : List Nat} (hV : V.Nodup)
    (hr : ¬ HasRed red V 4) (hb : ¬ HasBlue red V 5) {v x : Nat} (hv : v ∈ V) (hx : x ∈ V) (hxv : x ≠ v)
    (hxb : red v x = false) :
    ((V.filter (fun y => y != v && !red v y)).filter (fun y => y != x && !red x y)).length < 9 :=
  niebiescy_w_B_ogolnie (ramsey_symm 3 4 9 R34_eq_9.1) hs hV hr hb hv hx hxv hxb

/-- wykluczenie stopnia 24 w K42 daje przypadek II (zbiór przypadku II ⊆ zbiór stopnia 24) -/
theorem brak24_do_II (h : BrakStopnia42 24) : PrzypadekII :=
  fun red hs V hV hl hr hb v hv hdeg _ _ _ _ => h red hs V hV hl hr hb v hv hdeg

/-- **R(5,5) ≤ 43 z przypadku II, stopnia 23 w K42 i stopnia 22 w K43** (stopnie 21 — parzystość, 24 — R(4,4) = 18) -/
theorem redukcja_czworka (h45 : Ramsey 4 5 25) (hII : PrzypadekII) (h23 : BrakStopnia42 23) (h22 : BrakStopnia43 22) :
    Ramsey 5 5 43 :=
  have h24' := brak43_24_z_czworki h45 hII
  have h23' := brak42_do_43 h45 23 h23
  redukcja43 h45 (brak21 h45 h22 h23' h24') h22 h23' h24'

end RamseyCore
