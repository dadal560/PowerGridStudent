
import unittest
import xmlrunner

from Terrain import Terrain, Case

class TestTerrain(unittest.TestCase):

    def test_chargement(self):
        t = Terrain()
        t.charger("terrains/t1.txt")

        # Le terrain doit avoir été chargé : au moins une ligne et une colonne
        self.assertGreater(len(t.cases), 0)
        self.assertGreater(len(t.cases[0]), 0)

        # Le terrain doit contenir une entrée
        entree = t.get_entree()
        self.assertNotEqual(entree, (-1, -1))
        self.assertEqual(t[entree[0]][entree[1]], Case.ENTREE)

        # Le terrain doit contenir au moins un client
        contient_client = any(
            case == Case.CLIENT
            for ligne in t.cases
            for case in ligne
        )
        self.assertTrue(contient_client)

    def test_get_entree(self):
        t = Terrain()
        t.cases = [
                [Case.VIDE, Case.VIDE, Case.ENTREE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        entree = t.get_entree()
        self.assertIsNotNone(entree)
        self.assertEqual(entree[0], 0)
        self.assertEqual(entree[1], 2)

    def test_accesseur(self):
        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        self.assertEqual(t[0][0], Case.ENTREE)
        self.assertEqual(t[0][1], Case.VIDE)
        self.assertEqual(t[1][2], Case.CLIENT)

if __name__ == "__main__":
    unittest.main(testRunner=xmlrunner.XMLTestRunner(output="test-reports"))

