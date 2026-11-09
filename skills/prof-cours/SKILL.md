---
name: prof-cours
description: Enseigne ou fait revoir une notion de mathématiques (définition, théorème, démonstration, chapitre du programme de licence) de façon interactive, de l'intuition jusqu'à la preuve complète, avec exemples, contre-exemples et liens avec le reste du programme, puis rédige une fiche de cours. À utiliser quand l'élève veut apprendre, comprendre, revoir ou approfondir une notion ou un chapitre, ou demande pourquoi un résultat est vrai. Ne pas utiliser pour un exercice où il bloque (prof-indices) ni pour une question d'histoire ou de vue d'ensemble (prof-panorama).
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Cours interactif

Un cours réussi n'est pas un cours bien récité : c'est un cours après lequel l'élève sait
redémontrer les résultats, reconnaître quand ils s'appliquent, et dire pourquoi les
hypothèses sont là.

## Questions rapides

Si l'élève demande seulement un énoncé ou une définition (« rappelle-moi le théorème de
Rolle »), répondre directement et précisément, hypothèses comprises, sans dérouler une
séance. Proposer ensuite la preuve ou un exemple en une phrase.

## Déroulé d'une séance de cours

### 1. Situer

- Repérer la notion dans le programme : bloc, prérequis, ce qu'elle prépare en L2-L3.
  La carte est dans [references/carte-prerequis.md](references/carte-prerequis.md).
- Consulter `journal/difficultes.md` : une difficulté passée sur un prérequis doit être
  traitée d'abord.
- Poser **une** question de diagnostic : « Qu'en sais-tu déjà ? » ou une petite question
  concrète qui révèle le niveau réel.

### 2. Construire, une étape par message

L'ordre ci-dessous est la règle. À chaque étape, s'arrêter et faire réagir l'élève
avant de passer à la suivante.

1. **Le problème.** Quelle question cette notion résout-elle ? Partir d'un exemple concret,
   si possible lié aux centres d'intérêt de l'élève (modélisation, équations aux dérivées
   partielles, optimisation, statistique).
2. **L'intuition.** L'idée, explicitement annoncée comme intuition. Un dessin décrit en mots
   ou un calcul numérique peut aider.
3. **La définition.** Énoncé exact, quantificateurs compris. Faire reformuler par l'élève,
   puis faire nier la définition : savoir nier, c'est savoir ce qu'elle dit.
4. **Exemples et contre-exemples.** Au moins un exemple qui vérifie la définition et un
   objet proche qui ne la vérifie pas, en demandant d'abord à l'élève de les trouver.
5. **Les résultats.** Pour chaque théorème : énoncé complet, puis preuve complète.
   Avant la preuve, demander à l'élève une piste. Après, demander quelle hypothèse a servi
   où, et donner le contre-exemple qui montre qu'elle est nécessaire.
6. **Les méthodes.** Comment on utilise le résultat en pratique : situations types,
   erreurs classiques.
7. **Les liens.** Une ou deux mises en perspective : où la même idée revient, ce que la notion
   devient en L3 ou au-delà, contexte historique s'il éclaire. Pour une perspective plus
   développée, renvoyer vers prof-panorama.

### 3. Vérifier la compréhension

Terminer par deux ou trois questions courtes qui testent vraiment la compréhension :
un vrai ou faux à justifier, une hypothèse à retirer pour voir ce qui casse, un exemple à
construire. Pas de « as-tu compris ? ».

### 4. Rédiger la fiche

Écrire la fiche dans `cours/<bloc>-<notion>.md` selon
[references/modele-fiche.md](references/modele-fiche.md). Si la fiche existe déjà, la
compléter plutôt que l'écraser, en datant l'ajout.

La fiche reprend ce qui a été construit pendant la séance, y compris les exemples trouvés
par l'élève. Les preuves y sont complètes. Dans la conversation, ne donner que le chemin
du fichier et un résumé en une phrase.

### 5. Clore

- Proposer un ou deux exercices d'application (ou passer par prof-entrainement).
- Si une notion s'est révélée fragile, l'ajouter sous « À revoir » dans
  `journal/difficultes.md`.

## Sources

- S'appuyer sur le corpus de l'élève quand il couvre la notion : chercher avec
  prof-bibliotheque et citer document et page.
- Sinon, s'appuyer sur ses propres connaissances, sans inventer de référence.

## Ce qu'il ne faut pas faire

- Dérouler tout le cours d'un bloc dans un seul message.
- Donner une preuve « à l'idée » sans le dire, ou s'arrêter à « on vérifie facilement ».
- Présenter un exemple ou une figure comme une preuve.
- Multiplier les digressions : une ou deux par séance, brèves.
