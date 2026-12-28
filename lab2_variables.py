entier, decimal, chaine, drapeau = 42, 3.14, "Python", True

print(entier, "→", type(entier))
print(decimal, "→", type(decimal))
print(chaine, "→", type(chaine))
print(drapeau, "→", type(drapeau))

reponse = input("Quel âge as-tu ? ")
print("Tu as saisi :", reponse, "→", type(reponse))
try:
    age = int(reponse)
    print("Après conversion :", age, "→", type(age))
    print("Dans 5 ans tu auras", age + 5, "ans.")
except ValueError:
    print("Saisie invalide, merci d'entrer un entier.")

total = 10
repere = id(total)
total = total + 5
print("nombre :", total, "| même objet ?", repere == id(total))

valeurs = [1, 2, 3]
repere = id(valeurs)
valeurs += [4]
print("liste :", valeurs, "| même objet ?", repere == id(valeurs))

texte_decimal = "7.5"
print(float(texte_decimal), str(1234), int(3.99), round(3.99))
print(bool("False"))
print(isinstance(entier, int))
