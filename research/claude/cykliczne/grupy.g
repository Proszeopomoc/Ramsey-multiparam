# Claude, 29.12.2026: tablice mnożenia wszystkich grup rzędu n (biblioteka SmallGroups), dla cayley.c.
# Użycie: gap -q -c 'RZEDY:=[42,43];' grupy.g  -> plik grupy.txt
out := "grupy.txt"; PrintTo(out, "");
for n in RZEDY do
  for i in [1..NumberSmallGroups(n)] do
    G := SmallGroup(n, i); el := AsSSortedList(G); T := MultiplicationTable(el);
    nm := ReplacedString(ReplacedString(StructureDescription(G), " ", ""), ":", "/");
    AppendTo(out, n, " ", Position(el, One(G)) - 1, " SG(", n, ",", i, ")=", nm, "\n");
    for row in T do AppendTo(out, JoinStringsWithSeparator(List(row, x -> String(x - 1)), " "), "\n"); od;
  od;
od;
QUIT;
