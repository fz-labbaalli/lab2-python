import unicodedata


def garder_lettres(chaine):
    forme = unicodedata.normalize("NFD", chaine.lower())
    return "".join(filter(str.isalnum, forme))


def est_symetrique(chaine):
    lettres = garder_lettres(chaine)
    moitie = len(lettres) // 2
    return bool(lettres) and lettres[:moitie] == lettres[::-1][:moitie]


def main():
    print("=== Analyse de texte ===")
    saisie = input("Entrez un mot ou une phrase : ")
    reponse = "oui" if est_symetrique(saisie) else "non"

    print("Longueur   :", len(saisie))
    print("Majuscules :", saisie.upper())
    print("Minuscules :", saisie.lower())
    print("Inversé    :", saisie[::-1])
    print("Palindrome :", reponse)
    print("Original   :", saisie, "(inchangé)")


if __name__ == "__main__":
    main()
