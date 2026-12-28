import Lake
open Lake DSL

package RamseyCore

@[default_target]
lean_lib RamseyCore where
  -- Claude 22.12.2026: wszystkie moduły RamseyCore.*, także importowane przez korzenie (czysty checkout budował się z błędem)
  globs := #[.submodules `RamseyCore]
  roots := #[`RamseyCore.Walks, `RamseyCore.Witnesses, `RamseyCore.Exoo42, `RamseyCore.Recursion, `RamseyCore.Parity, `RamseyCore.Exact, `RamseyCore.R55Lower, `RamseyCore.Goodman, `RamseyCore.Sieve, `RamseyCore.Sieve57, `RamseyCore.SafePrime, `RamseyCore.Circ41, `RamseyCore.WalkSeq, `RamseyCore.Gluing, `RamseyCore.VerifiedBlocks43, `RamseyCore.PentagonExamples, `RamseyCore.ProfileGraph43, `RamseyCore.PentagonPacking, `RamseyCore.PentagonFour, `RamseyCore.Sklejanie, `RamseyCore.Ladunki, `RamseyCore.Calosc, `RamseyCore.R45Stopnie, `RamseyCore.Zamrozenie, `RamseyCore.ZeroLadunek, `RamseyCore.Trojkolor, `RamseyCore.Ext656]
