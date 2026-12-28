-- Kontrola aksjomatów kluczowych twierdzeń (uruchamiana przez .github/workflows/lean.yml).
-- Poprawny wynik: same standardowe aksjomaty (propext, Classical.choice, Quot.sound), bez sorryAx.
import RamseyCore.Sklejanie
import RamseyCore.Ladunki
import RamseyCore.Exact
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
