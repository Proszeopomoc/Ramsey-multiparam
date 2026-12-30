/-
Claude, 30.12.2026 (na prośbę M. Machury): matematyczne wyjaśnienie kostek i odcięcia lodu.

Abstrakcyjny problem więzów: krawędzie typu `E`, kolorowanie `c : E → Bool`, więzy `w` (zbiór krawędzi i zakazany kolor):
więz jest złamany, gdy wszystkie jego krawędzie mają zakazany kolor. Dla Ramseya (s,t): więz = s-zbiór wierzchołków z kolorem
czerwonym lub t-zbiór z niebieskim.

* Więz `w` wymusza krawędź `e` względem zbioru `K`: `e ∈ w`, `e` nie ma koloru zakazanego, a każda inna krawędź `w` ma kolor
  zakazany i leży w `K` (zmiana `e` złamałaby `w`).
* `K` jest samopodtrzymujący, gdy każdą krawędź `K` wymusza jakiś więz względem `K`.
* Krawędź jest zamrożona, gdy leży w pewnym zbiorze samopodtrzymującym. (Suma takich zbiorów jest taka sama, więc to największy
  „rdzeń”; wybielanie z `wybielanie.c` daje dokładnie jego dopełnienie — gwiazdki — bo wybielanie nigdy nie stawia gwiazdki
  krawędzi zbioru samopodtrzymującego, a krawędzie bez gwiazdki w punkcie stałym tworzą zbiór samopodtrzymujący; to standardowy
  dowód na papierze, tu nieformalizowany.)
* Krawędź jest miękka, gdy żaden więz nie wymusza jej względem „wszystkiego” (jej zmiana niczego nie łamie).

Twierdzenia:
* `zamrozona_mono` — mniej więzów ⇒ mniej zamrożonych (np. podgraf G − v ma więzy podzbiorem więzów G);
* `zamrozona_flip` — zmiana miękkiej krawędzi w dobrym kolorowaniu nie zmienia rdzenia: te same krawędzie zamrożone;
* `kolor_zamrozonej_flip` — i te same kolory na rdzeniu; stąd cała składowa przejść leży w jednej podkostce (kostce).
-/
namespace Rdzen

structure Wiez (E : Type) where
  kraw : E → Prop
  kol : Bool

variable {E : Type}

def Wymusza (c : E → Bool) (w : Wiez E) (K : E → Prop) (e : E) : Prop :=
  w.kraw e ∧ c e ≠ w.kol ∧ ∀ f, w.kraw f → f ≠ e → c f = w.kol ∧ K f

def Podtrzymuje (C : Wiez E → Prop) (c : E → Bool) (K : E → Prop) : Prop :=
  ∀ e, K e → ∃ w, C w ∧ Wymusza c w K e

def Zamrozona (C : Wiez E → Prop) (c : E → Bool) (e : E) : Prop :=
  ∃ K, Podtrzymuje C c K ∧ K e

def Dobre (C : Wiez E → Prop) (c : E → Bool) : Prop :=
  ∀ w, C w → ¬ ∀ f, w.kraw f → c f = w.kol

def Miekka (C : Wiez E → Prop) (c : E → Bool) (e : E) : Prop :=
  ¬ ∃ w, C w ∧ Wymusza c w (fun _ => True) e

/-- Mniej więzów ⇒ każda krawędź zamrożona przy mniejszym zbiorze więzów jest zamrożona przy większym. -/
theorem zamrozona_mono {C C' : Wiez E → Prop} {c : E → Bool} (h : ∀ w, C' w → C w) {e : E}
    (hz : Zamrozona C' c e) : Zamrozona C c e := by
  obtain ⟨K, hK, he⟩ := hz
  exact ⟨K, fun g hg => by
    obtain ⟨w, hw, hf⟩ := hK g hg
    exact ⟨w, h w hw, hf⟩, he⟩

/-- Wniosek: jeśli krawędź jest zamrożona w mniejszym układzie (np. w G − v), to układ większy nie jest „wodą”. -/
theorem nie_woda_mono {C C' : Wiez E → Prop} {c : E → Bool} (h : ∀ w, C' w → C w) {e : E}
    (hz : Zamrozona C' c e) : ¬ (∀ f, ¬ Zamrozona C c f) :=
  fun hw => hw e (zamrozona_mono h hz)

/-- Krawędź miękka nie leży w żadnym zbiorze samopodtrzymującym. -/
theorem miekka_nie_w_K {C : Wiez E → Prop} {c : E → Bool} {e : E} (hm : Miekka C c e) {K : E → Prop}
    (hK : Podtrzymuje C c K) : ¬ K e := by
  intro he
  obtain ⟨w, hw, h1, h2, h3⟩ := hK e he
  exact hm ⟨w, hw, h1, h2, fun f hf hfe => ⟨(h3 f hf hfe).1, trivial⟩⟩

variable [DecidableEq E]

def flip (c : E → Bool) (e : E) : E → Bool := fun f => if f = e then !c e else c f

theorem flip_ne {c : E → Bool} {e f : E} (h : f ≠ e) : flip c e f = c f := by
  simp [flip, h]

theorem flip_flip (c : E → Bool) (e : E) : flip (flip c e) e = c := by
  funext f
  by_cases h : f = e
  · subst h; simp [flip]
  · simp [flip, h]

/-- Zmiana miękkiej krawędzi zachowuje każdy zbiór samopodtrzymujący, więc każdą krawędź zamrożoną. -/
theorem zamrozona_flip_jedna {C : Wiez E → Prop} {c : E → Bool} {e : E} (hm : Miekka C c e) {f : E}
    (hz : Zamrozona C c f) : Zamrozona C (flip c e) f := by
  obtain ⟨K, hK, hf⟩ := hz
  refine ⟨K, fun g hg => ?_, hf⟩
  have hge : g ≠ e := fun h => miekka_nie_w_K hm hK (h ▸ hg)
  obtain ⟨w, hw, h1, h2, h3⟩ := hK g hg
  refine ⟨w, hw, h1, ?_, fun x hx hxg => ?_⟩
  · rw [flip_ne hge]; exact h2
  · obtain ⟨hc, hk⟩ := h3 x hx hxg
    have hxe : x ≠ e := fun h => miekka_nie_w_K hm hK (h ▸ hk)
    exact ⟨by rw [flip_ne hxe]; exact hc, hk⟩

/-- W dobrym kolorowaniu krawędź miękka zostaje miękka po swojej zmianie. -/
theorem miekka_po_flipie {C : Wiez E → Prop} {c : E → Bool} {e : E} (hd : Dobre C c) (hm : Miekka C c e) :
    Miekka C (flip c e) e := by
  rintro ⟨w, hw, h1, h2, h3⟩
  apply hd w hw
  intro f hf
  by_cases hfe : f = e
  · subst hfe
    have : flip c f f = !c f := by simp [flip]
    rw [this] at h2
    cases hc : c f <;> cases hk : w.kol <;> simp_all
  · have := (h3 f hf hfe).1
    rwa [flip_ne hfe] at this

/-- **Rdzeń nie zmienia się przy zmianie miękkiej krawędzi** (dobre kolorowanie): te same krawędzie zamrożone. -/
theorem zamrozona_flip {C : Wiez E → Prop} {c : E → Bool} {e : E} (hd : Dobre C c) (hm : Miekka C c e) (f : E) :
    Zamrozona C c f ↔ Zamrozona C (flip c e) f := by
  constructor
  · exact zamrozona_flip_jedna hm
  · intro h
    have := zamrozona_flip_jedna (miekka_po_flipie hd hm) h
    rwa [flip_flip] at this

/-- …i te same kolory na rdzeniu: zmieniana krawędź nigdy nie jest zamrożona. -/
theorem kolor_zamrozonej_flip {C : Wiez E → Prop} {c : E → Bool} {e : E} (hm : Miekka C c e) {f : E}
    (hz : Zamrozona C c f) : flip c e f = c f := by
  obtain ⟨K, hK, hf⟩ := hz
  exact flip_ne (fun h => miekka_nie_w_K hm hK (h ▸ hf))

/-! ## A1–A3: klaster jako kompleks niezależności hipergrafu konfliktów

Baza `y`, zbiór krawędzi wolnych `Fr` (dowolny; w zastosowaniu: krawędzie niezamrożone rdzenia) i podzbiór `X ⊆ Fr`
krawędzi do zmiany. `przelacz y X` zmienia kolor dokładnie na `X`.
* A1 (`lamany_przelacz`): więz `w` jest złamany po zmianie `X` ⇔ dla każdej jego krawędzi: `f ∈ X` ⇔ `y f ≠ kol`.
* Krawędź konfliktu więzu `w` względem `y`: jego krawędzie w kolorze innym niż zakazany (`Konflikt`).
  `y` jest zarodkiem dla `Fr`, gdy w każdym groźnym więzie (wszystkie krawędzie niewolne mają już kolor zakazany)
  każda wolna krawędź ma w `y` kolor inny niż zakazany.
* A2 (`dobre_przelacz_iff`): dla zarodka `y` kolorowanie `przelacz y X` jest dobre ⇔ `X` nie zawiera żadnej krawędzi konfliktu,
  czyli `X` jest zbiorem niezależnym hipergrafu konfliktów H (pełna kostka ⇔ H bez krawędzi zawartych w `Fr`).
* A3 (`dol_zamkniete`, `sciezka_do_zarodka`): zbiór dobrych `X` jest zamknięty w dół; z każdego dobrego `przelacz y X`
  prowadzi do `y` ciąg zmian pojedynczych krawędzi przez same dobre kolorowania (klaster jest spójny, `y` jest jego minimum).
-/

def przelacz (y X : E → Bool) : E → Bool := fun f => xor (y f) (X f)

def Lamany (c : E → Bool) (w : Wiez E) : Prop := ∀ f, w.kraw f → c f = w.kol

omit [DecidableEq E] in
theorem lamany_przelacz (y X : E → Bool) (w : Wiez E) :
    Lamany (przelacz y X) w ↔ ∀ f, w.kraw f → (X f = true ↔ y f ≠ w.kol) := by
  unfold Lamany przelacz
  constructor
  · intro h f hf
    have := h f hf
    revert this
    cases y f <;> cases X f <;> cases w.kol <;> decide
  · intro h f hf
    have := h f hf
    revert this
    cases y f <;> cases X f <;> cases w.kol <;> decide

def Konflikt (y : E → Bool) (w : Wiez E) (f : E) : Prop := w.kraw f ∧ y f ≠ w.kol

/-- Więz jest groźny, gdy wszystkie jego krawędzie niewolne mają już kolor zakazany (tylko taki może zostać złamany przez
zmianę krawędzi wolnych). Zarodek: w każdym groźnym więzie każda wolna krawędź ma kolor przeciwny do zakazanego. -/
def Grozny (y : E → Bool) (Fr : E → Prop) (w : Wiez E) : Prop := ∀ f, w.kraw f → ¬ Fr f → y f = w.kol

def Zarodek (C : Wiez E → Prop) (y : E → Bool) (Fr : E → Prop) : Prop :=
  ∀ w, C w → Grozny y Fr w → ∀ f, w.kraw f → Fr f → y f ≠ w.kol

omit [DecidableEq E] in
theorem lamany_iff_konflikt {C : Wiez E → Prop} {y X : E → Bool} {Fr : E → Prop} (hz : Zarodek C y Fr)
    (hX : ∀ f, X f = true → Fr f) {w : Wiez E} (hw : C w) :
    Lamany (przelacz y X) w ↔ ∀ f, Konflikt y w f → X f = true := by
  rw [lamany_przelacz]
  constructor
  · intro h f ⟨hf, hne⟩
    exact (h f hf).2 hne
  · intro h
    have hg : Grozny y Fr w := by
      intro f hf hnf
      by_cases hk : y f = w.kol
      · exact hk
      · exact absurd (hX f (h f ⟨hf, hk⟩)) hnf
    intro f hf
    constructor
    · intro hx
      exact hz w hw hg f hf (hX f hx)
    · intro hne
      exact h f ⟨hf, hne⟩

omit [DecidableEq E] in
/-- **A2.** Dla zarodka: dobre ⇔ `X` jest zbiorem niezależnym hipergrafu konfliktów. -/
theorem dobre_przelacz_iff {C : Wiez E → Prop} {y X : E → Bool} {Fr : E → Prop} (hz : Zarodek C y Fr)
    (hX : ∀ f, X f = true → Fr f) :
    Dobre C (przelacz y X) ↔ ∀ w, C w → ¬ ∀ f, Konflikt y w f → X f = true := by
  constructor
  · intro hd w hw hk
    exact hd w hw ((lamany_iff_konflikt hz hX hw).2 hk)
  · intro h w hw hl
    exact h w hw ((lamany_iff_konflikt hz hX hw).1 hl)

omit [DecidableEq E] in
/-- **A3.** Zamknięcie w dół: mniejszy podzbiór zmienianych krawędzi też daje dobre kolorowanie. -/
theorem dol_zamkniete {C : Wiez E → Prop} {y X X' : E → Bool} {Fr : E → Prop} (hz : Zarodek C y Fr)
    (hX : ∀ f, X f = true → Fr f) (hsub : ∀ f, X' f = true → X f = true)
    (hd : Dobre C (przelacz y X)) : Dobre C (przelacz y X') := by
  have hX' : ∀ f, X' f = true → Fr f := fun f h => hX f (hsub f h)
  rw [dobre_przelacz_iff hz hX'] 
  intro w hw hk
  exact (dobre_przelacz_iff hz hX).1 hd w hw (fun f hf => hsub f (hk f hf))

omit [DecidableEq E] in
theorem przelacz_zero (y : E → Bool) : przelacz y (fun _ => false) = y := by
  funext f; simp [przelacz]

/-- Wskaźnik listy krawędzi. -/
def ind (L : List E) : E → Bool := fun f => decide (f ∈ L)

/-- **A3 (spójność).** Zmiany z listy `L` odwracamy po jednej (`L.drop k` dla k = 0, 1, …): każde kolorowanie po drodze jest
dobre, a na końcu (`k = L.length`) jest sam zarodek `y`. Kolejne kolorowania różnią się na jednej krawędzi. -/
theorem sciezka_do_zarodka {C : Wiez E → Prop} {y : E → Bool} {Fr : E → Prop} (hz : Zarodek C y Fr)
    (L : List E) (hL : ∀ f ∈ L, Fr f) (hd : Dobre C (przelacz y (ind L))) :
    (∀ k, Dobre C (przelacz y (ind (L.drop k)))) ∧ Dobre C y := by
  have hX : ∀ f, ind L f = true → Fr f := fun f h => hL f (by simpa [ind] using h)
  refine ⟨fun k => dol_zamkniete hz hX (fun f h => ?_) hd, ?_⟩
  · simp only [ind, decide_eq_true_eq] at h ⊢
    exact List.mem_of_mem_drop h
  · have := dol_zamkniete (X' := fun _ => false) hz hX (fun f h => by simp at h) hd
    rwa [przelacz_zero] at this

/-! ## Odporność lodu: usunięcie wierzchołka jako zawężenie więzów

Usunięcie wierzchołka `v` zostawia tylko więzy, które go omijają: `C_v w := C w ∧ omija w`. (Krawędzie przy `v` znikają, ale
żaden więz z `C_v` ich nie zawiera, więc dla krawędzi bez `v` nic się nie zmienia.)
* `lod_po_usunieciu` — jeśli niepusty zbiór samopodtrzymujący `K` używa tylko więzów omijających `v`, to po usunięciu `v`
  krawędzie `K` dalej są zamrożone (lód przeżywa usunięcie `v`);
* `krytyczny_iff` — `v` jest krytyczny (po usunięciu wszystko jest wolne) wtedy i tylko wtedy, gdy każdy zbiór samopodtrzymujący
  oparty na więzach omijających `v` jest pusty, czyli każde podtrzymanie rdzenia przechodzi przez `v`;
* `lod_43_z_lodu_42` — jeśli po usunięciu jakiegoś wierzchołka zostaje lód, to całość jest lodem (np. hipotetyczny graf na 43
  wierzchołkach, którego podgraf na 42 jest lodem, sam jest lodem). Wniosek z `zamrozona_mono`.
-/

def Zawez (C : Wiez E → Prop) (omija : Wiez E → Prop) : Wiez E → Prop := fun w => C w ∧ omija w

omit [DecidableEq E] in
theorem lod_po_usunieciu {C : Wiez E → Prop} {omija : Wiez E → Prop} {c : E → Bool} {K : E → Prop}
    (hK : Podtrzymuje (Zawez C omija) c K) {e : E} (he : K e) : Zamrozona (Zawez C omija) c e :=
  ⟨K, hK, he⟩

omit [DecidableEq E] in
theorem krytyczny_iff {C : Wiez E → Prop} {omija : Wiez E → Prop} {c : E → Bool} :
    (∀ e, ¬ Zamrozona (Zawez C omija) c e) ↔
      ∀ K : E → Prop, Podtrzymuje (Zawez C omija) c K → ∀ e, ¬ K e := by
  constructor
  · intro h K hK e he
    exact h e ⟨K, hK, he⟩
  · intro h e ⟨K, hK, he⟩
    exact h K hK e he

omit [DecidableEq E] in
theorem lod_43_z_lodu_42 {C : Wiez E → Prop} {omija : Wiez E → Prop} {c : E → Bool} {e : E}
    (hz : Zamrozona (Zawez C omija) c e) : Zamrozona C c e :=
  zamrozona_mono (fun _ hw => hw.1) hz

end Rdzen
