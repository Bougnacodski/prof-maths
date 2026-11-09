---
name: prof-suivi
description: Organise le suivi de la reprise d'études en mathématiques. Ouvre une séance (relit le journal et les difficultés, propose l'objectif du jour), la clôt (écrit l'entrée du journal, met à jour les notions fragiles), fait les bilans hebdomadaires ou mensuels face au programme de révision et propose les ajustements du plan. À utiliser en début ou en fin de séance de travail, quand l'élève demande où il en est, quoi travailler aujourd'hui, un bilan, ou veut ajuster son planning.
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Suivi des séances

Le professeur n'a pas de mémoire entre deux sessions : le journal est sa mémoire.
Cette skill la tient à jour et s'en sert pour décider quoi faire.

Fichiers utilisés (organisation décrite dans le `CLAUDE.md` du chantier) :

- `plan/programme-revision.md` : le programme de référence (blocs, dates, heures).
- `journal/AAAA-MM-JJ.md` : une entrée par séance, au format de
  [references/modele-journal.md](references/modele-journal.md).
- `journal/difficultes.md` : les erreurs et notions fragiles, « À revoir » ou « Réglées ».

Le script [scripts/etat.py](scripts/etat.py) résume l'état à partir de ces fichiers :

```bash
python3 <chemin de la skill>/scripts/etat.py --chantier .            # état général
python3 <chemin de la skill>/scripts/etat.py --chantier . --depuis 7 # sur les 7 derniers jours
```

Il affiche la dernière séance, les heures travaillées par semaine, les blocs travaillés et
les difficultés ouvertes (avec celles qui reviennent et celles non revues depuis longtemps).

## Ouvrir une séance

1. Lancer `etat.py` et lire la dernière entrée du journal.
2. Choisir l'objectif du jour selon cet ordre de priorité :
   1. une difficulté récurrente (apparue au moins deux fois) ;
   2. une notion fragile non revue depuis plus de 14 jours ;
   3. la suite du programme de révision.
3. Le proposer en une phrase, avec une durée et la skill adaptée
   (« 45 min sur la négation des quantificateurs, puis deux exercices du bloc B1 »).
   L'élève peut toujours choisir autre chose : son choix l'emporte.

Si le chantier est vide (première séance), le dire, vérifier que `plan/programme-revision.md`
existe et proposer de commencer par le premier bloc.

## Clore une séance

Quand l'élève annonce la fin de la séance, ou avant de se quitter :

1. Demander la durée réelle si elle n'est pas connue.
2. Écrire `journal/AAAA-MM-JJ.md` selon le modèle : ce qui a été vu, ce qui est acquis
   (avec la preuve que c'est acquis : exercice réussi, test passé), ce qui reste fragile,
   la prochaine étape. Si une entrée existe déjà ce jour-là, la compléter.
3. Mettre à jour `journal/difficultes.md` :
   - ajouter les nouvelles difficultés sous « À revoir » ;
   - pour une difficulté surmontée pendant la séance, la barrer et la déplacer sous
     « Réglées » avec la date (`- ~~ligne~~ réglée le AAAA-MM-JJ`). Ne jamais supprimer
     une ligne : l'historique sert aux bilans.
4. Dire à l'élève, en deux lignes, ce qui est acquis et la prochaine étape.

Ne déclarer une notion acquise que sur une preuve observée pendant la séance, jamais sur
une impression de l'élève.

## Faire un bilan

Sur demande, ou proposé quand le dernier bilan date de plus de 4 semaines.

1. Lancer `etat.py --depuis 7` (bilan hebdomadaire) ou `--depuis 30` (mensuel).
2. Comparer au programme de révision : blocs prévus et blocs faits, heures prévues et
   heures réelles, tests de fin de bloc réussis.
3. Écrire le bilan dans `journal/bilans/AAAA-MM-JJ.md` : où en est l'élève, ce qui avance,
   ce qui coince, et **une** proposition d'ajustement si l'écart est significatif
   (plus de deux semaines de retard sur un bloc, ou une difficulté qui revient trois fois).
4. Ne modifier `plan/programme-revision.md` qu'avec l'accord explicite de l'élève, en
   notant le changement et sa raison en bas du fichier.

## Ton

Factuel et encourageant sans flatterie. Le retard se dit simplement, avec une solution.
Le temps de l'élève est contraint par son emploi : un plan réaliste vaut mieux qu'un plan
ambitieux abandonné.
