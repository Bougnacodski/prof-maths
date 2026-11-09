# Modèle d'entrée de journal

Fichier : `journal/AAAA-MM-JJ.md`. L'en-tête est lu par `scripts/etat.py` :
garder exactement ces clés.

```markdown
---
date: 2026-11-12
duree_min: 90
blocs: B0, B1
skills: prof-cours, prof-indices
---

# Séance du 12 novembre 2026

## Vu
- Négation des propositions à plusieurs quantificateurs (fiche `cours/B0-quantificateurs.md`).
- Exercice : toute fonction est somme d'une paire et d'une impaire.

## Acquis
- Négation des quantificateurs : 4 négations justes sur 4 sans aide.

## Fragile
- Analyse-synthèse : a eu besoin d'un indice de niveau 3 pour séparer les deux étapes.

## Prochaine étape
- Deux exercices d'analyse-synthèse, puis début du bloc B1 (borne supérieure).
```

## Format de `journal/difficultes.md`

```markdown
# Difficultés et notions fragiles

## À revoir
- 2026-11-12 · B0 · analyse-synthèse · logique · confond l'analyse (unicité) et la synthèse (existence)

## Réglées
- ~~2026-11-05 · B0 · négation · logique · inverse ∀ et ∃ en niant~~ réglée le 2026-11-12
```

Chaque ligne : date · bloc · sujet · nature (logique, hypothèse, rédaction, calcul,
compréhension, ou blocage pour prof-indices) · détail.
Le sujet sert à repérer les difficultés récurrentes : utiliser des sujets courts et stables
(« analyse-synthèse », « TVI », « quantificateurs »).
