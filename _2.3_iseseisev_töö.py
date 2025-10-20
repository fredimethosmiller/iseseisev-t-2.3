
print("tere olen sinu uus sõber  Python")
nimi = input("sisesta oma nimi: ")

print(nimi + ", oi kui ilus nimi!")
try:
    vastus = int(input(nimi + "! Kas leian Sinu keha indeksi? 0-ei, 1-jah => "))
except ValueError:
    vastus = -1 

if vastus == 1:
    try:
        pikkus_cm = int(input("Sisesta oma pikkus sentimeetrites: "))
    except ValueError:
        pikkus_cm = 0  

    try:
        kaal = float(input("Sisesta oma kehakaal kilogrammides: "))
    except ValueError:
        kaal = 0.0  

    if pikkus_cm > 0 and kaal > 0:
        pikkus_m = pikkus_cm / 100
        kmi = kaal / (pikkus_m ** 2)
        print(nimi + "! Sinu keha indeks on: " + "{:.1f}".format(kmi))
        if kmi < 16:
            hinnang = "Hälvik võta juurde"
        elif 16 <= kmi <= 19:
            hinnang = "Tra sa tont ei oska süüa v"
        elif 20 <= kmi <= 25:
            hinnang = "Sa oled normaalne inimene ela oma elustiili edasi"
        elif 26 <= kmi <= 30:
            hinnang = "Sa oled paks"
        elif 31 <= kmi <= 35:
            hinnang = "Sa oled väga paks"
        elif 36 <= kmi <= 40:
            hinnang = "Sa oled liiga paks"
        else:
            hinnang = "Sa oled goblin giant"
        print("Hinnang: " + hinnang)
    else:
        print("Vigased sisendid. KMI arvutamine ei õnnestunud.")
elif vastus == 0:
    print("Kahju! See on väga kasulik info!")
    print()
else:
    print("Sisestus ei olnud 0 ega 1. Programm lõpetab.")

print("Kohtumiseni, " + nimi + "! Igavesti Sinu, Python!")