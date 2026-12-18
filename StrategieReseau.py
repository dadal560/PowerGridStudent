
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        noeuds: dict[int, tuple[int, int]] = {}
        arcs: list[tuple[int, int]] = []
        noeud_entree = -1
        prochain_id = 0

        # Le noeud d'entrée est placé automatiquement sur la case d'entrée
        entree = t.get_entree()
        if entree != (-1, -1):
            noeuds[0] = entree
            noeud_entree = 0
            prochain_id = 1

        nb_lignes = len(t.cases)
        nb_colonnes = len(t.cases[0]) if nb_lignes > 0 else 0

        while True:
            self._afficher(t, noeuds)
            saisie = input("Nouveau noeud (ligne colonne) ou 'q' pour terminer : ").strip()
            if saisie.lower() == "q":
                break

            try:
                ligne, colonne = (int(x) for x in saisie.split())
            except ValueError:
                print("Saisie invalide : tapez deux entiers, par exemple '1 2'.")
                continue

            if not (0 <= ligne < nb_lignes and 0 <= colonne < nb_colonnes):
                print("Coordonnées hors du terrain.")
                continue
            if (ligne, colonne) in noeuds.values():
                print("Il y a déjà un noeud sur cette case.")
                continue

            noeuds[prochain_id] = (ligne, colonne)
            nouveau = prochain_id
            prochain_id += 1
            print(f"Noeud {nouveau} ajouté en ({ligne}, {colonne}).")

            # Liaisons possibles avec les noeuds voisins (haut, bas, gauche, droite)
            for autre, (l, c) in noeuds.items():
                if autre == nouveau:
                    continue
                if abs(l - ligne) + abs(c - colonne) == 1:
                    rep = input(f"Relier au noeud {autre} en ({l}, {c}) ? (o/n) : ").strip().lower()
                    if rep == "o":
                        arc = (min(nouveau, autre), max(nouveau, autre))
                        if arc not in arcs:
                            arcs.append(arc)

        return noeud_entree, noeuds, arcs

    def _afficher(self, t: Terrain, noeuds: dict[int, tuple[int, int]]) -> None:
        symboles = {
            Case.VIDE: ".",
            Case.CLIENT: "C",
            Case.OBSTACLE: "X",
            Case.ENTREE: "E",
        }
        position_vers_id = {coords: n for n, coords in noeuds.items()}

        print()
        print("    " + "".join(f"{j:>3}" for j in range(len(t.cases[0]))))
        for i, ligne in enumerate(t.cases):
            texte = ""
            for j, case in enumerate(ligne):
                if (i, j) in position_vers_id:
                    texte += f"{position_vers_id[(i, j)]:>3}"
                else:
                    texte += f"{symboles.get(case, '?'):>3}"
            print(f"{i:>3} {texte}")
        print("Légende : numéro = noeud, C = client, X = obstacle, E = entrée, . = vide")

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

