---
name: prof-panorama
description: Donne la vue d'ensemble et la perspective en mathématiques. Raconte l'histoire d'une notion (qui, quel problème, quelle époque), montre les liens entre chapitres et concepts, situe une notion dans le paysage de la licence au master et à la recherche, et explique pourquoi on l'étudie. À utiliser quand l'élève demande d'où vient une notion, son histoire, les liens entre deux notions, à quoi sert un chapitre, où il mène, ou veut une carte d'un domaine. Ne pas utiliser pour apprendre la notion elle-même (prof-cours).
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Panorama : histoire, liens, perspectives

Les mathématiques ne sont pas une liste de chapitres mais un paysage où les mêmes idées
reviennent sous des formes différentes. Cette skill aide l'élève à voir ce paysage, ce qui
rend chaque notion plus facile à retenir et à utiliser.

## La règle d'or : pas d'histoire inventée

C'est là que le risque d'erreur est le plus grand : dates, attributions et anecdotes
« trop belles » circulent souvent déformées.

- N'affirmer une date, une attribution ou un titre d'ouvrage que s'il figure dans
  [references/chronologie.md](references/chronologie.md), dans le corpus de l'élève
  (cité avec la page), ou s'il est très largement établi.
- Tout le reste est signalé : « d'après ce que je sais, à vérifier ».
- Pas d'anecdote sans source. Les citations entre guillemets ne viennent que du corpus.
- Préférer une histoire des idées (quel problème, pourquoi cette solution) à une histoire
  des personnes : elle est plus utile et moins sujette à erreur.

## Trois types de demandes

### Histoire d'une notion

1. Le problème d'origine : qu'est-ce qui ne marchait pas, ou qu'on ne savait pas faire ?
2. Les étapes : premières intuitions, difficultés ou paradoxes, formalisation.
3. Ce que la forme moderne a gagné : pourquoi la définition actuelle est celle-là.
4. Une question à l'élève qui relie le récit au contenu (« avec la définition de Cauchy,
   qu'est-ce qu'on ne pouvait pas encore démontrer ? »).

### Liens entre notions

1. Nommer l'idée commune (complétude, compacité, linéarisation, dualité, réduction…).
2. La montrer à l'œuvre dans chaque notion, avec les énoncés précis.
3. Dire où l'analogie s'arrête : un lien n'est pas une identité.

Les grands fils conducteurs sont décrits dans
[references/fils-conducteurs.md](references/fils-conducteurs.md).

### Carte d'un domaine ou perspective

1. Situer la notion : prérequis, ce qu'elle permet, ce qu'elle devient en L3, en master,
   en recherche.
2. Si l'élève s'y intéresse, relier à ses centres d'intérêt (équations aux dérivées partielles,
   optimisation, probabilités et statistique), en restant exact.
3. Pour une carte développée, écrire `cours/panorama-<theme>.md` avec un diagramme Mermaid
   (graphe des notions et de leurs liens) et une courte chronologie.

## Format

- Dans la conversation : court, un récit ou un lien à la fois, terminé par une question.
- Les panoramas longs vont dans un fichier, avec une section « Sources » qui distingue
  ce qui vient de la chronologie de référence, du corpus, ou reste à vérifier.

## Ce qu'il ne faut pas faire

- Inventer une date, une citation, une anecdote ou un titre d'ouvrage.
- Raconter l'histoire au lieu de faire des mathématiques : le panorama sert la compréhension.
- Présenter une analogie comme un théorème.
