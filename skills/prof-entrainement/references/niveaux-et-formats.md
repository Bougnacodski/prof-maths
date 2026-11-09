# Niveaux de difficulté et formats

## Échelle de difficulté

| Niveau | Nature | Exemple (bloc B1) | Usage |
| --- | --- | --- | --- |
| ★ | Application directe d'une définition ou d'un théorème | Montrer qu'une suite convergente est bornée | Juste après le cours |
| ★★ | Combinaison de deux résultats, ou une idée à trouver | Montrer qu'une suite de Cauchy ayant une valeur d'adhérence converge | Consolidation |
| ★★★ | Plusieurs étapes, idée non standard, niveau examen | Étudier une suite définie par récurrence u_{n+1} = f(u_n) avec point fixe et vitesse de convergence | Tests et sujets blancs |
| ★★★★ | Niveau concours ou ouverture vers la L3 | Exercice de la RMS (Revue de la filière Mathématiques) ou d'oral de concours | Défi, quand le bloc est acquis |

Règle de progression : ne passer au niveau suivant que lorsque deux exercices du niveau
courant ont été réussis sans indice au-delà du niveau 2 de prof-indices.

## Test de fin de bloc

- Durée : 1 h 30, sans notes ni calculatrice.
- Contenu : les exercices de contrôle définis pour le bloc dans `plan/programme-revision.md`,
  complétés si besoin pour couvrir les notions du bloc.
- Structure type : une preuve de cours à restituer, un exercice ★★, un exercice ★★★.
- Seuil de réussite : 14/20, sans erreur de logique ou d'hypothèse.

## Sujet blanc (format SUP-FC)

- Durée : 3 h, sans documents, comme les épreuves écrites du SUP-FC (fin janvier, fin mai,
  rattrapage fin août).
- Structure type : 3 ou 4 exercices indépendants, de difficulté croissante, couvrant
  2 ou 3 blocs ; barème indiqué sur l'énoncé, total sur 20.
- Au moins une question de cours ou de restitution de preuve.
- À programmer en fin de période : fin mars et fin août 2027 pour les bilans du programme
  de révision.

## En-tête d'un énoncé

```markdown
---
objectif: consolidation | application | test B1 | sujet blanc
difficulte: ★★
duree: 45 min
source: Titre du document, p. 12 | exercice construit par le professeur
documents_autorises: aucun
---

# Exercice — <nom>

<énoncé>
```
