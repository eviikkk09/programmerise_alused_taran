# Tase 1 · Lihtsad ülesanded
# Üks loend ja tavalised loendi funktsioonid.
#ÜL1. Kordustega nimed 🔁
# Antud on loend, kus nimed korduvad. Koosta programm, mis väljastab nimed ilma kordusteta.
nimed=["Veronika", "Vika", "Sveta", "Lena", "Vika", "Veronika"]#nimed korduvad 
kordusteta_nimed = [] #seal panime nimed millised ei korda 
for nimi in nimed:
    if nimi not in kordusteta_nimed:
        kordusteta_nimed.append(nimi)
print("Nimed ilma kordusteta:", kordusteta_nimed)#programm kirjatab vastus ekranis
#ÜL2  Vanused 🎂
# Koosta vanuste loend ja leia:
# suurim vanus,
# väikseim vanus,
# kogusumma,
# keskmine.
vanused = [14, 16, 15, 17, 14, 18]#vanused
suurim_vanus = max(vanused) #otsime suurim vanus
väiksed_vanus = min(vanused) #otsime väiksed vanus
vanused_summa = sum(vanused) #otsime summa kõikide vanusele
keskmine_vanus = vanused_summa / len(vanused)
print("Suurim vanus:", suurim_vanus)#programm kirjutab kõige suur vanus
print("Vähim vanus:", väiksed_vanus)#programm kirjutab kõige väiksem vanus
print("Vanuste summa:", vanused_summa)#programm kirjutab summa kõikide vanusele
print("Keskmine vanus:", keskmine_vanus)#programm kirjutab keskmine vaus 
#ÜL3. Tärnide lintdiagramm ⭐
# Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:
arvud = [18, 19, 32, 41, 52, 12]
for arv in arvud:#programm loeb kõik arv
    print("*" * arv)#programm kirjutad * mitu korda, kui arv näitab.
#ÜL9. Postiindeks 📮
# Eesti postiindeksis on 5 numbrit. Esimene number näitab piirkonda:

# 1. number	Piirkond
# 1	Tallinn
# 2	Narva, Narva-Jõesuu
# 3	Kohtla-Järve
# 4	Ida-Virumaa, Lääne-Virumaa, Jõgevamaa
# 5	Tartu linn
# 6	Tartumaa, Põlvamaa, Võrumaa, Valgamaa
# 7	Viljandimaa, Järvamaa, Harjumaa, Raplamaa
# 8	Pärnumaa
# 9	Läänemaa, Hiiumaa, Saaremaa
# Kontrolli kasutaja sisestatud postiindeksit ja näita, millisesse piirkonda see kuulub. Erireegel:

# Tallinn, Narva, Kohtla-Järve → „Mine merre!“
# teised → „Mine metsa!“

#küsime postiindeks kasutajatele ja koristame lisatühikud
kohad={
    "1": "Tallinn",
    "2": "Narva, Narva-Jõesuu",
    "3": "Kohtla-Järve",
    "4": "Ida-Virumaa, Lääne-Virumaa, Jõgevamaa",
    "5": "Tartu",
    "6": "Tartumaa, Põlvamaa, Võrumaa, Valgamaa",
    "7": "Viljandimaa, Järvamaa, Harjumaa, Raplamaa",
    "8": "Pärnumaa",
    "9": "Läänemaa, Hiiumaa, Saaremaa"}
indeks = input("Sisesta index (5 numbrit): ")
#me kontrollime seal on 5 numbrid ja esimene number ei ole 0
if len(indeks)==5 and indeks.isdigit() and indeks[0] in kohad:
    esimene=indeks[0]
    koht=kohad[esimene]
    print("Piirkond:", koht)
#Kui esimene number 1, 2, 3 siis programm kirjutab "minne merre" "minne metsa"
    if esimene=="1" or esimene=="2" or esimene=="3":
        print("Mine merre!")
    else:
        print("Mine metsa!")
else:
    #kui inimene kirjutab valesti siis:
    print("Viga! Kirjuta 5 numbrit.")