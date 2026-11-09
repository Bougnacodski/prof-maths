# Échelle des indices : catalogue et exemples

## Questions par type de blocage

Ces questions sont dans l'esprit de *How to Solve It* de George Pólya (1945), adaptées
au niveau licence. En choisir une seule à la fois.

### Compréhension de l'énoncé

- Quelles sont les hypothèses ? Quelle est la conclusion ?
- Peux-tu réécrire la conclusion avec des quantificateurs ?
- Que signifie concrètement cette définition sur un exemple ?
- Que donne l'énoncé dans le cas le plus simple (n = 1, dimension 1, fonction constante) ?
- Peux-tu faire un dessin ?

### Choix de la stratégie

- As-tu déjà vu un énoncé qui a la même conclusion ?
- Quelle hypothèse n'as-tu pas encore utilisée ?
- La conclusion est-elle une existence, une unicité, une inégalité, une égalité d'ensembles ?
  Chacune appelle ses outils.
- Le raisonnement direct bloque-t-il ? Essaie la contraposée, l'absurde ou la récurrence.
- Peux-tu deviner la réponse sur des cas particuliers, puis la démontrer (analyse-synthèse) ?
- Peux-tu introduire une fonction ou une suite auxiliaire ?

### Étape technique

- Quelle est exactement l'étape qui bloque ? Écris-la comme une sous-question.
- Peux-tu majorer ou minorer chaque morceau séparément ?
- Un changement de variable ou d'indice simplifierait-il l'expression ?
- Les hypothèses du théorème que tu veux appliquer sont-elles toutes vérifiées ?

### Rédaction

- Quelle est la structure de ta preuve : « soit…, montrons que… », récurrence, absurde ?
- Où introduis-tu chaque objet ? Est-il bien défini à ce moment-là ?
- Chaque « donc » est-il justifié par un résultat que tu peux nommer ?

## Exemple 1 : fonction paire plus fonction impaire (bloc B0)

**Énoncé.** Montrer que toute fonction f : ℝ → ℝ s'écrit de manière unique comme la somme
d'une fonction paire et d'une fonction impaire.

**Idée clé.** Analyse-synthèse : si f = g + h, alors f(−x) = g(x) − h(x), d'où g et h.

| Niveau | Indice |
| --- | --- |
| 1 | « Suppose qu'une telle écriture f = g + h existe. Que vaut f(−x) en fonction de g et h ? » |
| 2 | « Tu as deux équations reliant g(x) et h(x). Que peux-tu en faire ? » |
| 3 | « C'est un raisonnement par analyse-synthèse : l'analyse te donne les seuls candidats possibles. » |
| 4 | « L'analyse donne g(x) = (f(x) + f(−x))/2. Trouve h, puis vérifie que ce couple convient. » |
| 5 | Solution complète : analyse (unicité), synthèse (existence), vérification de la parité. |

## Exemple 2 : une suite de Cauchy est bornée (bloc B1)

**Énoncé.** Montrer que toute suite réelle de Cauchy est bornée.

**Idée clé.** Appliquer la définition avec ε = 1 : au-delà d'un rang N, tous les termes
sont proches de u_N ; avant, il n'y en a qu'un nombre fini.

| Niveau | Indice |
| --- | --- |
| 1 | « Écris la définition d'une suite de Cauchy avec ses quantificateurs. » |
| 2 | « Tu as le droit de choisir ε. Quel choix te donnerait une information concrète ? » |
| 3 | « Prends ε = 1, puis fixe q = N dans la définition. » |
| 4 | « Pour n ≥ N, |u_n| ≤ |u_N| + 1. Que reste-t-il à contrôler, et pourquoi est-ce facile ? » |
| 5 | Solution complète, avec le maximum explicite de |u_0|, …, |u_{N−1}| et |u_N| + 1. |
