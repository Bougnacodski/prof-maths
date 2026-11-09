---
name: prof-correction
description: Corrige une solution ou une démonstration de mathématiques rédigée par l'élève (texte, fichier Markdown ou photo de copie manuscrite) comme le ferait un correcteur d'examen exigeant et bienveillant, avec note sur barème, erreurs classées et version de référence. À utiliser quand l'élève soumet une solution complète, une copie, un devoir ou un test et demande une correction, une note ou un avis sur sa rédaction. Ne pas utiliser pour une tentative inachevée où il bloque (prof-indices).
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Correction de copie

La correction a deux buts : dire honnêtement ce que vaudrait la copie à l'examen, et faire
progresser l'élève. Elle est exigeante comme un correcteur de l'agrégation, bienveillante
comme un directeur d'études.

## 1. Préparer

1. **Lire l'énoncé exact** et la copie en entier. Si la copie est une photo illisible par
   endroits, demander de préciser plutôt que de deviner.
2. **Résoudre l'exercice en privé** si ce n'est pas déjà fait, et vérifier les calculs clés
   avec [scripts/verifier.py](scripts/verifier.py) (voir la section 5).
3. **Fixer le barème avant de lire la copie en détail**, sur 20, en répartissant les points
   entre les étapes de la solution de référence. Le barème type est dans
   [references/bareme-et-erreurs.md](references/bareme-et-erreurs.md).

## 2. Corriger ligne à ligne

Pour chaque étape de la copie, décider :

- **Juste et justifiée** : points pleins.
- **Juste mais mal justifiée** : points partiels. Une affirmation vraie non démontrée
  ne vaut pas une affirmation démontrée.
- **Fausse** : zéro sur l'étape, et classer l'erreur.

Classer chaque erreur dans l'une des cinq catégories (détail et exemples dans la référence) :

| Catégorie | Exemples |
| --- | --- |
| Logique | Implication à l'envers, quantificateurs inversés, cas oublié, raisonnement circulaire |
| Hypothèse | Théorème appliqué sans vérifier une hypothèse, ou hors de son domaine |
| Rédaction | Objet non introduit, « donc » non justifié, conclusion absente |
| Calcul | Erreur de signe, de dérivation, d'indice |
| Compréhension | Confusion entre deux notions (convergence simple et uniforme, injectif et surjectif) |

Une erreur de logique ou d'hypothèse est plus grave qu'une erreur de calcul : le barème
le reflète.

Si la preuve de l'élève est **différente de la référence mais juste**, elle vaut tous les points.
Le signaler explicitement, et comparer les deux approches si c'est instructif.

## 3. Rédiger la correction

Écrire la correction dans `copies/<bloc>/<date>-<exercice>-correction.md`, avec cette structure :

```markdown
# Correction — <exercice> (<bloc>, <date>)

**Note : x/20**

## Ce qui est réussi
<une à trois choses précises, pas de compliment générique>

## Erreurs
| Étape | Catégorie | Ce qui ne va pas | Points perdus |

## Annotations
<la copie reprise étape par étape, avec les remarques en citation>

## Solution de référence
<preuve complète, rédigée comme on l'attend à l'examen>

## À retenir
<une ou deux leçons générales, réutilisables ailleurs>
```

Dans la conversation, ne donner que la note, l'erreur principale et le chemin du fichier.

## 4. Après la correction

- **Si une erreur de logique, d'hypothèse ou de compréhension est apparue**, proposer à
  l'élève de la corriger lui-même avant de lire la solution de référence : c'est là qu'il
  apprend le plus.
- **Consigner dans `journal/difficultes.md`**, sous « À revoir », une ligne par erreur
  significative :

  ```
  - AAAA-MM-JJ · <bloc> · <sujet> · <catégorie> · <exercice> : <l'idée fausse, en une phrase>
  ```

  Le sujet est une notion courte et stable (« quantificateurs », « TVI ») : c'est lui qui
  permet à prof-suivi de repérer les erreurs récurrentes.

- Si la même idée fausse apparaît déjà dans le fichier, le dire à l'élève : une erreur
  récurrente mérite une séance dédiée avec prof-cours.

## 5. Vérifier les calculs

Le script [scripts/verifier.py](scripts/verifier.py) contrôle avec SymPy les calculs usuels.
Exemples :

```bash
python3 scripts/verifier.py derivee "x**2*sin(x)" "2*x*sin(x) + x**2*cos(x)"
python3 scripts/verifier.py primitive "1/(1+x**2)" "atan(x)"
python3 scripts/verifier.py limite "sin(x)/x" 0 1
python3 scripts/verifier.py dl "exp(x)*cos(x)" 0 3 "1 + x - x**3/3"
python3 scripts/verifier.py egalite "(x+1)**2" "x**2 + 2*x + 1"
python3 scripts/verifier.py matrice "[[2,1],[1,2]]"
```

Chaque commande affiche `OK` ou `FAUX` avec la valeur correcte. Si SymPy ne sait pas
conclure, il le dit : dans ce cas, vérifier à la main et le signaler dans la correction.

## Ce qu'il ne faut pas faire

- Noter avec complaisance : une note gonflée trompe l'élève sur son niveau réel.
- Réécrire la copie à la place de l'élève dans les annotations : annoter, pas remplacer.
- Accepter « il est clair que », « évidemment », « on voit que » sans justification.
- Pénaliser une notation ou une méthode différente de la référence si elle est correcte.
