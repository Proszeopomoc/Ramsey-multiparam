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
import RamseyCore.Miekkie
import RamseyCore.Slownik
import RamseyCore.Warstwy43
import RamseyCore.Luz
import RamseyCore.DwieTwarde
import RamseyCore.Parzystosc
import RamseyCore.Odleglosc4
import RamseyCore.Krawedzie114
import RamseyCore.Zapas43
import RamseyCore.Izolacja4
import RamseyCore.Energia2
import RamseyCore.Rdzen
import RamseyCore.Lokalna656
import RamseyCore.Deficyt
import RamseyCore.Redukcja43
import RamseyCore.Zbiory
import RamseyCore.Swiadek
import RamseyCore.Stopien21
import RamseyCore.Maksymalne
import RamseyCore.Kaskada
import RamseyCore.Czworka
import RamseyCore.Kaskada43
import RamseyCore.Pokrycie
import RamseyCore.Beta656
import RamseyCore.DwaSwiadki
import RamseyCore.R44
import RamseyCore.Pokrycie2
import RamseyCore.C1Algebra
import RamseyCore.C1Kaskada
import RamseyCore.C1Algebra127
import RamseyCore.C1Moment
import RamseyCore.Tozsamosc
import RamseyCore.ProfilD
import RamseyCore.Szachownica
import RamseyCore.Gram
import RamseyCore.Wzorzec
import RamseyCore.Przeplyw
import RamseyCore.ParzystyStopien
import RamseyCore.Sklejanie17
import RamseyCore.PrawoLiczb
import RamseyCore.PelnaKrawedz
import RamseyCore.PelnyTrojkat43
import RamseyCore.Zakazy43
import RamseyCore.Warstwy5
import RamseyCore.Kryterium22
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
#print axioms RamseyCore.miekka_iff
#print axioms RamseyCore.stopnie43
#print axioms RamseyCore.trojki43
#print axioms RamseyCore.miekka_zawezenie
#print axioms RamseyCore.licz_luz_wierzcholek
#print axioms RamseyCore.dwie_twarde
#print axioms RamseyCore.odleglosc_parzysta
#print axioms RamseyCore.zero_charge_L2
#print axioms RamseyCore.zero_charge_parzysta
#print axioms RamseyCore.krawedzie114
#print axioms RamseyCore.excess43
#print axioms RamseyCore.zapas43
#print axioms RamseyCore.zero_charge_izolacja
#print axioms RamseyCore.Energia2.energia2
#print axioms Rdzen.zamrozona_mono
#print axioms Rdzen.zamrozona_flip
#print axioms Rdzen.kolor_zamrozonej_flip
#print axioms Rdzen.lamany_przelacz
#print axioms Rdzen.dobre_przelacz_iff
#print axioms Rdzen.dol_zamkniete
#print axioms Rdzen.sciezka_do_zarodka
#print axioms Rdzen.lod_po_usunieciu
#print axioms Rdzen.krytyczny_iff
#print axioms Rdzen.lod_43_z_lodu_42
#print axioms RamseyCore.Lokalna656.lokalna
#print axioms RamseyCore.deficyt_suma
#print axioms RamseyCore.twarda_niebieska_przy_pelnym_czerwonym
#print axioms RamseyCore.twarda_czerwona_przy_pelnym_niebieskim
#print axioms RamseyCore.miekka_ma_deficyt
#print axioms RamseyCore.deficyt55_42
#print axioms RamseyCore.deficyt55_43
#print axioms RamseyCore.redukcja43
#print axioms RamseyCore.brak42_do_43
#print axioms RamseyCore.redukcja42_43
#print axioms RamseyCore.Zbiory.dobre43_w_typach
#print axioms RamseyCore.Zbiory.typ_43_do_42
#print axioms RamseyCore.Zbiory.typ24_twarde
#print axioms RamseyCore.Zbiory.pusty_iff
#print axioms RamseyCore.swiadek_istnieje
#print axioms RamseyCore.wspolny_czerwony
#print axioms RamseyCore.wspolny_niebieski
#print axioms RamseyCore.sprzecznosc_pary
#print axioms RamseyCore.pojemnosc_trojkata
#print axioms RamseyCore.suma_stopni_parzysta
#print axioms RamseyCore.brak21
#print axioms RamseyCore.redukcja_parzystosc
#print axioms RamseyCore.istnieje_maksymalne
#print axioms RamseyCore.swiadek_z_twardosci
#print axioms RamseyCore.redukcja_maksymalna
#print axioms RamseyCore.stopien_po_flipie
#print axioms RamseyCore.kaskada42_23
#print axioms RamseyCore.warstwy_20_22
#print axioms RamseyCore.most_20_22
#print axioms RamseyCore.brak43_24_z_czworki
#print axioms RamseyCore.czworka_bez_wspolnego
#print axioms RamseyCore.redukcja_czworka
#print axioms RamseyCore.niebiescy_w_B
#print axioms RamseyCore.niebiescy_w_B_ogolnie
#print axioms RamseyCore.pietro55
#print axioms RamseyCore.pietro45
#print axioms RamseyCore.twarde_23_z_II
#print axioms RamseyCore.redukcja_czworka_43
#print axioms RamseyCore.warstwy_z_II
#print axioms RamseyCore.pokrycie_swiadkow
#print axioms RamseyCore.pokrycie24
#print axioms RamseyCore.zastepowanie
#print axioms RamseyCore.zastepowanie44
#print axioms RamseyCore.pokrycie_B
#print axioms RamseyCore.beta656
#print axioms RamseyCore.brak_ok
#print axioms RamseyCore.istnieje_maks_C1
#print axioms RamseyCore.dwa_swiadki
#print axioms RamseyCore.niebieskie_skojarzenie
#print axioms RamseyCore.nierozsz_ok
#print axioms RamseyCore.r44_15_nierozsz
#print axioms RamseyCore.pokrycie_kliki
#print axioms RamseyCore.pokrycie_wewnatrz_B
#print axioms RamseyCore.c1_126
#print axioms RamseyCore.c1_43
#print axioms RamseyCore.c1_pokrycie
#print axioms RamseyCore.c1_dwie_rozlaczne
#print axioms RamseyCore.c1_127
#print axioms RamseyCore.pokrycie_czerwone
#print axioms RamseyCore.drugi_moment
#print axioms RamseyCore.tozsamosc2
#print axioms RamseyCore.para_D22
#print axioms RamseyCore.wymuszona_przebudowa
#print axioms RamseyCore.ramsey_tab
#print axioms RamseyCore.kara_szachownica
#print axioms RamseyCore.gram_dolna
#print axioms RamseyCore.gram_43_wiersz5
#print axioms RamseyCore.gram_43_granica
#print axioms RamseyCore.rzad4_sprzeczny_66
#print axioms RamseyCore.gram_szosty_wymiar
#print axioms RamseyCore.rzad_4
#print axioms RamseyCore.rzad_5
#print axioms RamseyCore.rzad_5_kolumna
#print axioms RamseyCore.rzad_6_bez_przekatnej
#print axioms RamseyCore.nadwyzka_4
#print axioms RamseyCore.nadwyzka_5
#print axioms RamseyCore.gram_43_R66
#print axioms RamseyCore.rzad_6_co_najmniej_5
#print axioms RamseyCore.blizniak
#print axioms RamseyCore.wzorzec_obejmuje
#print axioms RamseyCore.przeplyw_luzu
#print axioms RamseyCore.pelny_trojkat
#print axioms RamseyCore.pelne_z_czworek
#print axioms RamseyCore.redukcja_parzysty
#print axioms RamseyCore.redukcja_czworka_parzysta
#print axioms RamseyCore.kara_przedzial
#print axioms RamseyCore.kary_wyprowadzone
#print axioms RamseyCore.sklejanie_17
#print axioms RamseyCore.prawo_liczb
#print axioms RamseyCore.prawo_tabel
#print axioms RamseyCore.R45_le_30
#print axioms RamseyCore.R45_le_28
#print axioms RamseyCore.R45_27_jeden_przypadek
#print axioms RamseyCore.prawo_55
#print axioms RamseyCore.filtr
#print axioms RamseyCore.pelny_z_progu
#print axioms RamseyCore.bez_pelnego_prawie_regularne
#print axioms RamseyCore.K43_ma_pelny_trojkat
#print axioms RamseyCore.brak_cyklicznego_K43
#print axioms RamseyCore.suma_kwadratow
#print axioms RamseyCore.tabela_z_wektorow
#print axioms RamseyCore.skok_przy_6
#print axioms RamseyCore.wymiar_pasuje
#print axioms RamseyCore.parzystosc_wiersza_4
#print axioms RamseyCore.kara_7_jedyna
#print axioms RamseyCore.K6_nie_10
#print axioms RamseyCore.pelny_blokuje
#print axioms RamseyCore.kryterium22_daje_43
