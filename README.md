# Variables, types et conversions (Lab 2)

## En bref

Quatre petits programmes pour s'entraîner avec les types de Python. Aucune bibliothèque à installer, Python 3.8 ou plus suffit.

| Commande | Résultat |
|---|---|
| `python lab2_variables.py` | découverte des types et de la mutabilité |
| `python calc.py` | calculatrice à quatre opérations |
| `python conversion.py` | températures en °C, °F et K |
| `python texte.py` | analyse d'un mot ou d'une phrase |

## Gestion des erreurs

- Un nombre mal écrit est redemandé par la calculatrice.
- La division par zéro et un opérateur inconnu affichent un message.
- Le convertisseur refuse un mauvais choix et les valeurs sous le zéro absolu.

## Choix techniques

- Les opérations sont rangées dans un dictionnaire, avec le module `operator`.
- La saisie d'un nombre se rappelle elle-même tant qu'elle échoue.
- Le palindrome compare la première moitié du texte avec celle du texte retourné.

## Aperçu

![calc](assets/calc.svg)
![conversion](assets/conversion.svg)
![texte](assets/texte.svg)

## Vérifier

`python -m unittest -v` lance 7 tests, aussi exécutés par GitHub Actions à chaque `push`.
