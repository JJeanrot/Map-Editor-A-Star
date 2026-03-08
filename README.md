# Carte Interactive & Pathfinding A*

Un projet Python utilisant **Pygame** permettant de créer une carte en tuiles personnalisable, et de trouver le chemin le plus court entre deux points grâce à l'algorithme **A\***.

---

## Installation

### Prérequis

- Python 3.10 ou supérieur

### Installer Pygame

**Avec pip (recommandé) :**

```bash
pip install pygame
```

**Sur Linux (si pip seul ne suffit pas) :**

```bash
sudo apt-get install python3-pygame
```

**Sur macOS avec Homebrew :**

```bash
brew install python
pip3 install pygame
```

**Vérifier l'installation :**

```bash
python -m pygame --version
```

### Lancer le projet

```bash
python main.py
```
---

## Présentation du projet

Ce projet est un éditeur de carte en tuiles doté d'un système de pathfinding. Il se compose de deux parties distinctes visibles à l'écran : la **carte** à gauche, et l'**interface de contrôle** à droite.

### Les tuiles

La carte est composée de 5 types de tuiles, chacune ayant un **coût de déplacement** différent qui influencera le chemin calculé par A* :

| Tuile    | Coût |
|----------|------|
| Route    | 1    |
| Plaine   | 2    |
| Forêt    | 4    |
| Montagne | 10   |
| Lac      | 20   |

Plus le coût est élevé, plus l'algorithme cherchera à éviter ce type de terrain.

### Fonctionnalités

**Édition de la carte :**
- Sélectionner une tuile dans le panneau de droite et cliquer sur la carte pour la placer.
- Appuyer sur le bouton **Random** pour générer une carte aléatoire.
- Redimensionner la carte en largeur et hauteur via les boutons `+` / `-`.
**Pathfinding :**
- Cliquer sur **Start** puis sur une case de la carte pour définir le **point de départ** (cercle bleu).
- Cliquer sur **End** puis sur une case pour définir le **point d'arrivée** (cercle rose).
- Cliquer sur **A Star** pour lancer le calcul du chemin. Le chemin trouvé est affiché en rouge.
- Activer les **déplacements diagonaux** via le bouton Diagonals pour permettre à l'algorithme de se déplacer en diagonale en plus des 4 directions orthogonales.

---

## L'algorithme A*

### Principe

A* est un algorithme de recherche de chemin qui trouve le **chemin le plus court** entre un point de départ et un point d'arrivée dans un graphe pondéré. Il est largement utilisé dans les jeux vidéo, la robotique et la navigation.

Son fonctionnement repose sur l'évaluation de chaque nœud du graphe à l'aide d'une fonction de coût :

```
f(n) = g(n) + h(n)
```

- **g(n)** : le coût réel du chemin parcouru depuis le départ jusqu'au nœud `n`.
- **h(n)** : une **heuristique**, c'est-à-dire une estimation du coût restant pour atteindre l'arrivée depuis `n`. Dans ce projet, on utilise la **distance euclidienne** (à vol d'oiseau).
- **f(n)** : le coût total estimé du chemin passant par `n`.

À chaque étape, l'algorithme explore en priorité le nœud avec le **f(n) le plus faible**, ce qui lui permet de converger rapidement vers l'arrivée sans explorer inutilement toute la carte.

### Déroulement

1. On place le nœud de départ dans une **file ouverte**, triée par `f`.
2. On extrait le nœud avec le `f` le plus bas.
3. Pour chacun de ses voisins non visités, on calcule `g`, `h` et `f`, et on les ajoute à la file.
4. Si un voisin déjà connu est atteint avec un `g` plus faible, on met à jour son coût et son parent.
5. On répète jusqu'à atteindre le nœud d'arrivée.
6. On remonte la chaîne des **nœuds parents** pour reconstituer le chemin.

### A* vs Dijkstra

| Critère | Dijkstra | A* |
|---|---|---|
| **Heuristique** | Aucune — explore dans toutes les directions | Oui — guide la recherche vers l'arrivée |
| **Complétude** | Toujours optimal | Optimal si l'heuristique est **admissible** (ne surestime jamais) |
| **Vitesse** | Plus lent : explore beaucoup de nœuds inutiles | Plus rapide en pratique grâce à l'heuristique |
| **Usage** | Idéal quand on cherche les distances vers **tous** les nœuds | Idéal quand on cherche un chemin vers **un** nœud précis |

En résumé, **Dijkstra** est une version de A* sans heuristique (`h(n) = 0` pour tous les nœuds). A* est donc une **généralisation guidée** de Dijkstra : en orientant la recherche vers l'arrivée, il évite d'explorer des zones inutiles et trouve le chemin bien plus efficacement dans la majorité des cas.
