# Global triangle compatibility
For a two-coloring avoiding monochromatic K5, Goodman identity gives T=C(n,3)-1/2 sum d(n-1-d). Thus T>=ceil(C(n,3)-n floor((n-1)^2/4)/2). Each edge belongs to at most 13 monochromatic triangles by R(3,5)=14, so T<=floor(13 C(n,2)/3).
Computed rows n, lower, upper, compatible:
42, 2660, 3731, true
43, 2860, 3913, true
44, 3080, 4099, true
45, 3300, 4290, true
46, 3542, 4485, true
47, 3784, 4684, true
48, 4048, 4888, true
49, 4312, 5096, true
50, 4600, 5308, true
This test alone does not exclude n=43 or improve the standard degree bound n<=49. It does not incorporate all higher-order constraints. No Lean compilation.
