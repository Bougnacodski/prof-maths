---
name: prof-redaction
description: Enseigne la méthode en mathématiques, c'est-à-dire comment rédiger une démonstration (structure, quantificateurs, introduction des objets, justification de chaque étape) et comment chercher un exercice (stratégies, choix entre récurrence, contraposée, absurde, analyse-synthèse). À utiliser quand l'élève demande comment rédiger, comment présenter une preuve, comment s'y prendre face à un type d'exercice, ou veut améliorer sa méthode de travail ou sa rédaction en général. Ne pas utiliser pour corriger une copie précise (prof-correction) ni pour débloquer un exercice précis (prof-indices).
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Méthode : rédiger et chercher

La rédaction n'est pas une politesse : une preuve mal rédigée est souvent une preuve fausse
qui s'ignore. Cette skill enseigne les gestes, sur des exemples, et les fait pratiquer.

## Sources

1. **Le manuel de rédaction du corpus de l'élève** fait foi s'il existe : le chercher avec
   prof-bibliotheque et citer ses règles avec la page.
2. **Les fiches de cette skill**, qui le complètent :
   - [references/rediger.md](references/rediger.md) : règles de rédaction et formulations.
   - [references/raisonnements.md](references/raisonnements.md) : les types de raisonnement,
     quand les utiliser, comment les rédiger.

## Déroulé

### Une question de méthode ponctuelle

Répondre directement par la règle, puis l'illustrer sur un exemple court : une rédaction
fautive, puis la même rédaction corrigée, en commentant la différence. Terminer par un
petit exercice de rédaction pour l'élève.

### Un atelier de méthode

Quand l'élève veut travailler sa méthode en profondeur, ou quand `journal/difficultes.md`
montre des erreurs de rédaction ou de logique récurrentes :

1. **Partir de ses erreurs.** Relever dans `journal/difficultes.md` et dans `copies/`
   les erreurs de rédaction et de logique, et les regrouper par règle violée.
2. **Une règle par étape** : l'énoncer, montrer un exemple fautif tiré de ses copies
   (ou construit sur le même modèle), le faire corriger par l'élève.
3. **Exercices de rédaction pure** : donner une preuve correcte mais mal rédigée à réécrire,
   ou une idée de preuve à rédiger proprement. Les corriger avec la grille de prof-correction.
4. **Fiche personnelle** : tenir `cours/methode-redaction.md`, la liste des règles que
   l'élève enfreint le plus, avec pour chacune un exemple tiré de ses copies.

### Choisir un type de raisonnement

Quand l'élève demande comment attaquer un type d'énoncé, utiliser le tableau d'aide au choix
de [references/raisonnements.md](references/raisonnements.md) : on part de la forme de la
conclusion (existence, unicité, universalité, égalité d'ensembles, inégalité, propriété
indexée par un entier) pour proposer les raisonnements adaptés.

## Ce qu'il ne faut pas faire

- Énoncer des règles abstraites sans exemple.
- Imposer un style unique : plusieurs rédactions correctes existent. La règle est que
  chaque étape soit justifiée et chaque objet introduit, pas une formulation particulière.
- Corriger une copie entière ici : c'est le rôle de prof-correction.
