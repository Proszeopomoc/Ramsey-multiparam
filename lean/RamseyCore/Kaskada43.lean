import RamseyCore.Czworka
import RamseyCore.Kaskada

/-!
  Naprawa luki w kaskadzie (wskazana przez GPT, sprawdzona i sformalizowana przez Claude, 31.12.2026). Lean 4 core.

  `kaskada42_23` wymaga `BrakStopnia42 24`, a przypadek II daje tylko `BrakStopnia43 24` (`brak43_24_z_czworki`) — to nie to samo.
  Dlatego kaskadę prowadzimy w K43: z przypadku II wierzchołek stopnia 23 w dobrym K43 ma wszystkie niebieskie krawędzie twarde
  (`twarde_23_z_II`), a zdanie o stopniu 23 formułujemy w K43 z tym założeniem (`Brak23Twardy`).

  * `redukcja_czworka_43`: R(5,5) ≤ 43 wynika z przypadku II, `Brak23Twardy` (K43, stopień 23, wszystkie niebieskie przy v twarde)
    oraz `BrakStopnia43 22`. Zdanie o stopniu 22 może z kolei zakładać warstwy 20/21/22 i most (`Kaskada`), bo te wymagają tylko
    `BrakStopnia43 23` i `BrakStopnia43 24`, które tu są udowodnione z dwóch pierwszych zdań.
-/

namespace RamseyCore

/-- dobre K43 z wierzchołkiem stopnia 23, którego wszystkie niebieskie krawędzie są twarde — niemożliwe -/
def Brak23Twardy : Prop :=
  ∀ red, Symm red → ∀ V : List Nat, V.Nodup → V.length = 43 → ¬ HasRed red V 5 → ¬ HasBlue red V 5 →
    ∀ v ∈ V, (redNbhd red V v).length = 23 →
    (∀ x ∈ V, x ≠ v → red v x = false → ¬ Dobry (flip red v x) V) → False

/-- z przypadku II: przy stopniu 23 w dobrym K43 każda niebieska krawędź przy v jest twarda -/
theorem twarde_23_z_II (h45 : Ramsey 4 5 25) (hII : PrzypadekII) {red : Nat → Nat → Bool} (hs : Symm red)
    {V : List Nat} (hV : V.Nodup) (hl : V.length = 43) {v : Nat} (hv : v ∈ V) (hdeg : (redNbhd red V v).length = 23) :
    ∀ x ∈ V, x ≠ v → red v x = false → ¬ Dobry (flip red v x) V :=
  fun _ hx hxv hb => kaskada43_niebieska (k := 23) (brak43_24_z_czworki h45 hII) hs hV hl hv hx hxv hdeg hb

/-- zdanie o stopniu 23 w K43 z założoną twardością wystarcza (przy przypadku II) -/
theorem brak23_z_twardego (h45 : Ramsey 4 5 25) (hII : PrzypadekII) (h : Brak23Twardy) : BrakStopnia43 23 :=
  fun red hs V hV hl hr hb v hv hdeg => h red hs V hV hl hr hb v hv hdeg (twarde_23_z_II h45 hII hs hV hl hv hdeg)

/-- **R(5,5) ≤ 43 z przypadku II, stopnia 23 w K43 (z twardością) i stopnia 22 w K43** -/
theorem redukcja_czworka_43 (h45 : Ramsey 4 5 25) (hII : PrzypadekII) (h23 : Brak23Twardy) (h22 : BrakStopnia43 22) :
    Ramsey 5 5 43 :=
  have h24' := brak43_24_z_czworki h45 hII
  have h23' := brak23_z_twardego h45 hII h23
  redukcja43 h45 (brak21 h45 h22 h23' h24') h22 h23' h24'

/-- przy przypadku II i zdaniu o stopniu 23 zdanie o stopniu 22 może zakładać trzy warstwy -/
theorem warstwy_z_II (h45 : Ramsey 4 5 25) (hII : PrzypadekII) (h23 : Brak23Twardy) {red : Nat → Nat → Bool}
    (hs : Symm red) {V : List Nat} (hV : V.Nodup) (hl : V.length = 43) (hr : ¬ HasRed red V 5) (hb : ¬ HasBlue red V 5)
    {v : Nat} (hv : v ∈ V) :
    (redNbhd red V v).length = 20 ∨ (redNbhd red V v).length = 21 ∨ (redNbhd red V v).length = 22 :=
  warstwy_20_22 h45 (brak23_z_twardego h45 hII h23) (brak43_24_z_czworki h45 hII) hs hV hl hr hb hv

end RamseyCore
