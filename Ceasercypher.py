def caesar(text, posun):
    abeceda = "abcdefghijklmnopqrstuvwxyz"
    vysledok = ""

    for znak in text:

        if znak in abeceda:
            index=abeceda.index(znak)
            novy_index=(index+posun) % 26
            vysledok += abeceda[novy_index]
        else:
            vysledok+=znak
    return vysledok
print(caesar("abc",7))
#Na dekódovanie použijeme tú istú funkciu ale s opačným posunom napr.: print(caesar("khoor",-3)
