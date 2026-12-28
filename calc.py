from operator import add, mul, sub, truediv

OPERATIONS = {"+": add, "-": sub, "*": mul, "/": truediv}


def appliquer(gauche, droite, symbole):
    if symbole not in OPERATIONS:
        raise ValueError(f"opérateur inconnu « {symbole} »")
    try:
        return OPERATIONS[symbole](gauche, droite)
    except ZeroDivisionError:
        raise ValueError("division par zéro impossible") from None


def saisir_valeur(message):
    try:
        return float(input(message).strip().replace(",", "."))
    except ValueError:
        print("  Saisie invalide, merci d'entrer un nombre.")
        return saisir_valeur(message)


def un_calcul():
    gauche = saisir_valeur("Premier nombre : ")
    symbole = input("Opération (+, -, *, /) : ").strip()
    droite = saisir_valeur("Deuxième nombre : ")
    try:
        total = appliquer(gauche, droite, symbole)
        print(f"  {gauche:g} {symbole} {droite:g} = {total:g}")
    except ValueError as souci:
        print(f"  Erreur : {souci}.")


def main():
    print("=== Mini-calculatrice ===")
    encore = "o"
    while encore == "o":
        un_calcul()
        encore = input("Autre calcul ? (o/n) ").strip().lower()
    print("À bientôt !")


if __name__ == "__main__":
    main()
