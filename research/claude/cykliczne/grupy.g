# Claude, 29.12.2026: tablice mnożenia wszystkich grup rzędu n (biblioteka SmallGroups), dla cayley.c.
# Użycie: gap -q -c 'RZEDY:=[42,43];' grupy.g  -> plik grupy.txt
out := OutputTextFile("grupy.txt", false); SetPrintFormattingStatus(out, false);
for n in RZEDY do
  for i in [1..NumberSmallGroups(n)] do
    G := SmallGroup(n, i); el := AsSSortedList(G); T := MultiplicationTable(el);
    nm := ReplacedString(ReplacedString(StructureDescription(G), " ", ""), ":", "/");
    WriteAll(out, Concatenation(String(n), " ", String(Position(el, One(G)) - 1), " SG(", String(n), ",", String(i), ")=", nm, "\n"));
    for row in T do WriteAll(out, Concatenation(JoinStringsWithSeparator(List(row, x -> String(x - 1)), " "), "\n")); od;
  od;
od;
CloseStream(out); QUIT;
