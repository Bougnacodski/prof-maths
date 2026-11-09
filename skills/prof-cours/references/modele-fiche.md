# Modèle de fiche de cours

Fichier : `cours/<bloc>-<notion>.md`, par exemple `cours/B1-suites-de-cauchy.md`.
Formules en LaTeX : `$…$` en ligne, `$$…$$` en display.

```markdown
---
bloc: B1
notion: Suites de Cauchy
prerequis: [borne supérieure, suites convergentes, suites extraites]
cree: AAAA-MM-JJ
mis_a_jour: AAAA-MM-JJ
---

# Suites de Cauchy

## Le problème
Pourquoi cette notion existe : quelle question elle résout, en deux ou trois phrases.

## L'idée
L'intuition, annoncée comme telle.

## Définition
Énoncé exact avec quantificateurs.
**Négation :** la définition niée.

## Exemples et contre-exemples
- Exemple :
- Contre-exemple proche :

## Résultats

### Théorème (nom)
Énoncé complet.

**Preuve.** Preuve complète. □

**Hypothèses.** Rôle de chaque hypothèse ; contre-exemple si on la retire.

## Méthodes
- Situation type → outil.
- Erreur classique à éviter.

## Liens
- Où l'idée revient dans le programme.
- Ce que devient la notion en L3 ou au-delà.
- Repère historique, s'il est sûr.

## Questions de contrôle
1. Vrai ou faux, à justifier :
2. Que se passe-t-il si on retire l'hypothèse … ?
3. Construire un exemple de … .

## Sources
- Document du corpus, page.
```
