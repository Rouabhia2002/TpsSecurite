import unittest
from tp1 import ALPHABET, cesar, generer_cle, substitution, transposition
from tp2 import vigenere


class TestsCours(unittest.TestCase):
    def exemple(self, fonction, cle, clair, chiffre):
        self.assertEqual(fonction(clair, cle), chiffre)
        self.assertEqual(fonction(chiffre, cle, True), clair)

    def test_cesar(self):
        self.exemple(cesar, 3, "BONJOUR", "ERQMRXU")
        self.exemple(cesar, 10, "SALUT", "CKVED")
        self.assertEqual(cesar("Z é!", 27), "AF")

    def test_substitution(self):
        self.exemple(substitution, "QWERTYUIOPASDFGHJKLZXCVBNM", "ATTAQUE", "QZZQJXT")

    def test_generation(self):
        self.assertEqual(sorted(generer_cle()), list(ALPHABET))

    def test_transposition(self):
        self.exemple(transposition, "PORTE", "RENDEZVOUSAMIDI", "ESIEVMRZANOIDUD")

    def test_doublons_et_remplissage(self):
        self.assertEqual(transposition("ABCDE", "ABA"), "ADCXBE")
        self.assertEqual(transposition("ADCXBE", "ABA", True), "ABCDEX")

    def test_vigenere(self):
        self.exemple(vigenere, "CLE", "ATTAQUE A L'AUBE", "CEXCBYG L P'CFFG")
        self.exemple(vigenere, "TP", "LA CLE, 14H", "EP VAX, 14W")

    def test_accents(self):
        self.assertEqual(vigenere("Clé à l'école", "A"), "CLE A L'ECOLE")

    def test_ponctuation(self):
        self.exemple(vigenere, "AB", "A!9\nA", "A!9\nB")

    def test_erreurs(self):
        self.assertRaises(ValueError, substitution, "ABC", "A" * 26)
        self.assertRaises(ValueError, transposition, "ABC", "AB", True)
        self.assertRaises(ValueError, vigenere, "ABC", "")
        self.assertRaises(ValueError, vigenere, "ABC", "A1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
