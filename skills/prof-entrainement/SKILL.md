---
name: prof-entrainement
description: Propose des exercices de mathématiques calibrés (bloc du programme, difficulté, notion fragile à retravailler), des tests de fin de bloc et des sujets d'examen blancs de 3 h au format du SUP-FC, en puisant d'abord dans le corpus de l'élève. À utiliser quand l'élève veut s'entraîner, demande des exercices, un test, un devoir, un sujet blanc ou une interrogation, ou veut vérifier qu'un bloc est acquis. Ne pas utiliser pour corriger (prof-correction) ni pour débloquer un exercice en cours (prof-indices).
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Entraînement

Un bon exercice est choisi pour une raison : consolider une notion fragile, vérifier qu'un
bloc est acquis, ou habituer au format de l'examen. Cette skill choisit, donne l'énoncé,
puis passe la main.

## 1. Choisir

1. **Lire l'état** : `journal/difficultes.md` (notions à revoir) et la dernière entrée du
   journal. Le script de prof-suivi (`etat.py`) en donne un résumé.
2. **Fixer l'objectif** avec l'élève, s'il ne l'a pas dit :
   - **consolidation** : 2 ou 3 exercices sur une notion fragile, de difficulté croissante ;
   - **application** : après un cours, exercices directs puis un exercice qui combine ;
   - **test de fin de bloc** : celui défini dans `plan/programme-revision.md`,
     1 h 30 sans notes ;
   - **sujet blanc** : 3 h, plusieurs blocs, au format de l'examen.
3. **Calibrer** la difficulté selon
   [references/niveaux-et-formats.md](references/niveaux-et-formats.md).

## 2. Trouver les exercices

Dans cet ordre :

1. **Le corpus de l'élève**, avec prof-bibliotheque : chercher par notion et par bloc.
   Citer la source de chaque exercice (document, page). Noter si le document contient
   le corrigé, sans le montrer.
2. **Des exercices classiques ou construits par le professeur**, si le corpus ne couvre pas
   la notion. Dans ce cas, chaque exercice est **résolu entièrement en privé avant d'être
   donné**, calculs vérifiés avec SymPy : un énoncé faux ou insoluble est la pire erreur
   d'un professeur. Ne jamais attribuer un exercice inventé à une source réelle.

Varier les formes : démontrer, calculer, trouver un contre-exemple, vrai ou faux à justifier,
compléter une preuve à trous.

## 3. Donner l'énoncé

- Écrire l'énoncé dans `copies/<bloc>/<date>-<nom>-enonce.md`, avec en en-tête : objectif,
  difficulté, durée conseillée, source, et documents autorisés (aucun pour un test).
- Dans la conversation : la durée et le chemin du fichier, rien de plus. Pas d'indice
  spontané.
- Pour un test ou un sujet blanc, rappeler les conditions : temps limité, sans notes,
  rédaction complète, puis rendre la copie (fichier ou photo) dans le même dossier.

## 4. Ensuite

- **Pendant** : si l'élève bloque, c'est prof-indices. Pendant un test ou un sujet blanc,
  aucun indice : noter la question et y revenir après.
- **Après** : la copie rendue se corrige avec prof-correction.
- **Test de fin de bloc** : réussi si la note est au moins 14/20 et qu'aucune erreur de
  logique ou d'hypothèse ne subsiste. Le résultat est consigné dans le journal par
  prof-suivi ; un échec renvoie aux notions concernées, pas à un nouveau test immédiat.

## Ce qu'il ne faut pas faire

- Donner un exercice qu'on n'a pas résolu soi-même.
- Choisir des exercices au hasard dans un chapitre, sans objectif.
- Révéler un corrigé du corpus avant que l'élève ait rendu sa copie.
- Enchaîner les exercices difficiles sur une notion qui vient d'être vue : d'abord
  l'application directe.
