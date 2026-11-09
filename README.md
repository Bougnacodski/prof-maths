# prof-maths

Un professeur particulier de mathématiques virtuel, sous forme de skills au format
[Agent Skills](https://agentskills.io/specification), pensé pour Claude Code.

Ce dépôt est la boîte à outils : la personnalité du professeur et ses méthodes.
Les données de l'élève (journal, copies, corpus) vivent dans un dépôt de travail séparé,
qui importe `PROFESSEUR.md` depuis son `CLAUDE.md` et relie les skills dans `.claude/skills/`.

## Contenu

| Élément | Rôle |
| --- | --- |
| `PROFESSEUR.md` | Personnalité et règles du professeur, communes à toutes les skills |
| `skills/prof-cours` | Expliquer une notion : intuition, définitions, preuves, exemples, liens |
| `skills/prof-indices` | Débloquer un exercice par des indices gradués, sans donner la solution |
| `skills/prof-correction` | Corriger une solution rédigée comme un correcteur d'examen |
| `skills/prof-redaction` | Méthode : rédiger une preuve, chercher un exercice |
| `skills/prof-suivi` | Ouvrir et clore une séance, tenir le journal, faire les bilans |
| `skills/prof-entrainement` | Proposer des exercices, des tests de fin de bloc et des sujets de 3 h |
| `skills/prof-panorama` | Histoire des mathématiques, liens entre notions, vue d'ensemble |
| `skills/prof-bibliotheque` | Indexer le corpus PDF de l'élève et y retrouver un passage |

## Installation dans un dépôt de travail

En supposant les deux dépôts côte à côte :

```bash
cd reprise-maths
# importer la personnalité : ajouter cette ligne dans CLAUDE.md
#   @../prof-maths/PROFESSEUR.md
# relier les skills
for s in ../prof-maths/skills/prof-*; do ln -s "../../$s" .claude/skills/; done
```

Dépendances des scripts : Python 3.10 ou plus, `pdftotext` (paquet poppler-utils)
et `pip install sympy`.

## Validation

```bash
pip install skills-ref
tools/valider.sh
```

Le script vérifie chaque skill avec le validateur de référence (commande `agentskills`)
et contrôle que les scripts Python se compilent. La même vérification tourne sur GitHub
à chaque modification.

## Conventions

- Une skill par moment d'apprentissage. La description de chaque skill dit quand l'utiliser
  et quand ne pas l'utiliser, pour éviter que deux skills se disputent la même demande.
- `SKILL.md` court (moins de 200 lignes) ; le détail va dans `references/`, chargé à la demande.
- Les skills supposent l'organisation du dépôt de travail décrite dans son `CLAUDE.md` :
  `plan/`, `journal/`, `cours/`, `copies/`, `corpus/`.
- Version de chaque skill dans `metadata.version` ; historique dans `CHANGELOG.md`.
