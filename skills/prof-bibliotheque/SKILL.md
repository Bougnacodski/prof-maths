---
name: prof-bibliotheque
description: Gère le corpus de documents PDF de l'élève (cours, manuels, RMS, sujets, manuel de rédaction). Indexe les PDF page par page, renseigne leurs métadonnées (titre, type, blocs du programme, présence de corrigés) et retrouve un passage précis pour le citer avec le document et la page. À utiliser quand l'élève ajoute des documents au corpus, demande ce que dit un de ses documents, cherche où une notion est traitée, ou quand une autre skill a besoin d'une source tirée du corpus.
compatibility: Nécessite Python 3.10 ou plus et pdftotext (poppler-utils). Les PDF restent sur la machine de l'élève.
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Bibliothèque du corpus

Le corpus est la source la plus fiable du professeur : ce que disent les documents de
l'élève passe avant les souvenirs du modèle. Cette skill le rend consultable et citable.

Tout passe par le script [scripts/corpus.py](scripts/corpus.py), lancé depuis le dossier
du chantier :

| Commande | Rôle |
| --- | --- |
| `python3 <skill>/scripts/corpus.py indexer` | Extrait le texte de chaque PDF de `corpus/`, page par page, et met à jour `corpus/index.yaml` |
| `python3 <skill>/scripts/corpus.py liste` | Liste les documents et leurs métadonnées |
| `python3 <skill>/scripts/corpus.py chercher <mots>` | Cherche des pages ; `"expression exacte"` entre guillemets ; filtres `--doc`, `--bloc`, `-n` |
| `python3 <skill>/scripts/corpus.py page <fichier> <n>` | Affiche le texte complet d'une page, pour citer exactement |

La recherche ignore les accents et la casse. Elle exige tous les mots : si elle ne trouve
rien, retirer un mot ou passer au singulier.

## Ajouter des documents

1. L'élève dépose ses PDF dans `corpus/` (sous-dossiers libres). Ne jamais les déplacer,
   les renommer ni les modifier.
2. Lancer `corpus.py indexer`.
3. Pour chaque document signalé « à compléter » : lire les premières pages avec
   `corpus.py page`, puis proposer à l'élève ses métadonnées dans `corpus/index.yaml` :
   - `titre` : titre exact tel qu'il figure sur le document ;
   - `type` : cours, exercices, sujet, manuel ou revue ;
   - `blocs` : les blocs du programme concernés (B0 à B9), par exemple `["B1", "B3"]` ;
   - `corrige` : `true` si le document contient des solutions ;
   - `notes` : niveau, source, particularités.
   Les modifier après accord de l'élève. Ces champs sont conservés aux indexations suivantes.
4. Un document marqué « texte absent » est probablement un scan : le signaler et proposer
   un OCR (reconnaissance de caractères, par exemple avec `ocrmypdf`) avant de réindexer.

## Chercher et citer

1. Chercher avec des mots précis (« Bolzano », « "suite de Cauchy" »), éventuellement
   filtrés par bloc.
2. **Lire la page entière** avec `corpus.py page` avant de citer : un extrait de recherche
   ne suffit pas pour affirmer ce que dit un document.
3. Citer sous la forme : *Titre du document*, p. N (`chemin/du/fichier.pdf`).
   Le numéro est celui de la page du PDF, qui peut différer de la numérotation imprimée :
   le préciser si les deux diffèrent.
4. Ne jamais citer une page sans l'avoir lue, ni compléter une citation de mémoire.

## Corrigés

Quand une page appartient à un document marqué `corrige: true`, la recherche l'indique.
Pendant un exercice en cours (prof-indices), ne jamais montrer à l'élève une page de
corrigé de cet exercice : la lire seulement pour calibrer les indices.

## Droit d'auteur

Les documents du corpus sont protégés. Ils ne sont jamais ajoutés à git (le `.gitignore`
du chantier les exclut) et ne sont cités que par courts extraits, avec leur source.
