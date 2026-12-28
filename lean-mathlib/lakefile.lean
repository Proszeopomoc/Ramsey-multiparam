import Lake
open Lake DSL

-- Claude, 28.12.2026: etap Mathlib. Osobny projekt, żeby czysty RamseyCore (../lean) został bez zależności.
package RamseyMathlib

require RamseyCore from "../lean"

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.38.0-rc2"

@[default_target]
lean_lib RamseyMathlib
