import unittest

from calc import appliquer
from conversion import celsius_en_f, celsius_en_k, fahrenheit_en_c
from texte import est_symetrique


class Lab2Test(unittest.TestCase):
    def test_calculs(self):
        for symbole, voulu in zip("+-*/", (6.5, 2.5, 9, 2.25)):
            self.assertEqual(appliquer(4.5, 2, symbole), voulu)

    def test_zero(self):
        with self.assertRaises(ValueError):
            appliquer(5, 0, "/")

    def test_symbole_inconnu(self):
        with self.assertRaises(ValueError):
            appliquer(5, 2, "^")

    def test_ebullition(self):
        self.assertAlmostEqual(celsius_en_f(100), 212)
        self.assertAlmostEqual(fahrenheit_en_c(212), 100)
        self.assertAlmostEqual(celsius_en_k(100), 373.15)

    def test_moins_quarante(self):
        self.assertAlmostEqual(celsius_en_f(-40), -40)

    def test_palindromes(self):
        self.assertTrue(all(map(est_symetrique, (
            "Kayak", "Ésope reste ici et se repose", "12321"))))

    def test_autres_textes(self):
        self.assertFalse(any(map(est_symetrique, ("Python", "", "!!"))))


if __name__ == "__main__":
    unittest.main()
