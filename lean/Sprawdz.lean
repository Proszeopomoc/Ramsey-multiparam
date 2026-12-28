-- Kontrola aksjomatów kluczowych twierdzeń (uruchamiana przez .github/workflows/lean.yml).
-- Poprawny wynik: same standardowe aksjomaty (propext, Classical.choice, Quot.sound), bez sorryAx.
import RamseyCore.Sklejanie
import RamseyCore.Ladunki
import RamseyCore.Exact
import RamseyCore.Calosc
import RamseyCore.R45Stopnie
import RamseyCore.Zamrozenie
import RamseyCore.ZeroLadunek
import RamseyCore.Trojkolor
import RamseyCore.Ext656
#print axioms RamseyCore.ramsey_step
#print axioms RamseyCore.ramsey_step_parity
#print axioms RamseyCore.R34_eq_9
#print axioms RamseyCore.R35_eq_14
#print axioms RamseyCore.R44_eq_18
#print axioms RamseyCore.forced_regular
#print axioms RamseyCore.perfect_gluing
#print axioms RamseyCore.R35_crystal
#print axioms RamseyCore.charge_identity
#print axioms RamseyCore.R55_charge_form
#print axioms RamseyCore.R55_one_unknown
#print axioms RamseyCore.R45_le_32
#print axioms RamseyCore.R55_le_50
#print axioms RamseyCore.R55_window
#print axioms RamseyCore.charge_range
#print axioms RamseyCore.charge_range_AM
#print axioms RamseyCore.charge_seven_iff
#print axioms RamseyCore.charge_four_iff
#print axioms RamseyCore.charge_seven_iff_pentagons
#print axioms RamseyCore.charge_form_gives_R55
#print axioms RamseyCore.R45_degree_window
#print axioms RamseyCore.R45_even_vertex
#print axioms RamseyCore.R45_of_noGlue
#print axioms RamseyCore.c13_isolated
#print axioms RamseyCore.p17_isolated
#print axioms RamseyCore.zero_charge_frozen
#print axioms RamseyCore.R33_boundary_isolated
#print axioms RamseyCore.R35_boundary_isolated
#print axioms RamseyCore.R44_boundary_isolated
#print axioms RamseyCore.R333_eq_17
#print axioms RamseyCore.K16_frozen
#print axioms RamseyCore.gf16_isolated
#print axioms RamseyCore.Ext656.R55_of_complete
#print axioms RamseyCore.Ext656.cat_good
