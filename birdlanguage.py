def translation(phrase):
    slova = phrase.split()
    vysledok = []
    vowels = "aeiouy"
    for slovo in slova:
        i = 0
        preklad= ""
        while i < len(slovo):
            if slovo[i] in vowels:
                preklad+=slovo[i]
                i+=3
            else:
                preklad+=slovo[i]
                i+=2
        vysledok.append(preklad)
    return " ".join(vysledok)
print(translation("hieeelalaooo"))









