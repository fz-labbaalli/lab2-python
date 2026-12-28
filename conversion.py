PLANCHER = -273.15


def celsius_en_f(degres):
    return degres * 9 / 5 + 32


def fahrenheit_en_c(degres):
    return (degres - 32) * 5 / 9


def celsius_en_k(degres):
    return degres - PLANCHER


VERS_CELSIUS = {"1": float, "2": lambda v: fahrenheit_en_c(float(v))}


def main():
    print("=== Conversion de températures ===")
    print("1. Celsius → Fahrenheit et Kelvin")
    print("2. Fahrenheit → Celsius et Kelvin")

    mode = input("Votre choix : ").strip()
    if mode not in VERS_CELSIUS:
        print("Choix invalide.")
        return

    brut = input("Température : ").strip().replace(",", ".")
    try:
        degres = VERS_CELSIUS[mode](brut)
    except ValueError:
        print("Saisie invalide, merci d'entrer un nombre.")
        return

    if degres < PLANCHER:
        print("Impossible : température sous le zéro absolu.")
        return

    print("{:.2f}°C = {:.2f}°F = {:.2f}K".format(
        degres, celsius_en_f(degres), celsius_en_k(degres)))


if __name__ == "__main__":
    main()
