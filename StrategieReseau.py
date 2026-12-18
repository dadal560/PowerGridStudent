
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        noeuds = {}
        arcs = []
        hauteur = len(t.cases)
        largeur = len(t.cases[0])
        ei, ej = t.get_entree()

        # un noeud par case, numéro = ligne * largeur + colonne
        for i in range(hauteur):
            for j in range(largeur):
                noeuds[i * largeur + j] = (i, j)

        # chaque colonne reliée de haut en bas
        for i in range(hauteur - 1):
            for j in range(largeur):
                arcs.append((i * largeur + j, (i + 1) * largeur + j))

        # la ligne de l'entrée relie toutes les colonnes
        for j in range(largeur - 1):
            arcs.append((ei * largeur + j, ei * largeur + j + 1))

        return ei * largeur + ej, noeuds, arcs

