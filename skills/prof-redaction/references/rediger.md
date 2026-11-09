# Règles de rédaction

## Les six règles

1. **Annoncer.** Dire ce qu'on va démontrer et comment : « Montrons par récurrence que… »,
   « Raisonnons par l'absurde : supposons que… ».
2. **Introduire chaque objet.** Tout symbole est introduit avant d'être utilisé, avec son
   statut : « Soit ε > 0 » (quelconque), « Il existe N ∈ ℕ tel que… » (donné par une
   hypothèse), « Posons g = f − id » (défini par nous).
3. **Respecter l'ordre des quantificateurs.** Dans « ∀ε > 0, ∃N », N dépend de ε :
   l'écrire N_ε si cela aide. On ne choisit jamais N avant ε.
4. **Justifier chaque étape.** Chaque « donc » s'appuie sur une hypothèse, une étape
   précédente ou un résultat nommé. Les hypothèses du résultat sont vérifiées.
5. **Distinguer phrases et formules.** Les symboles ⇒, ∀, ∃ s'utilisent dans les formules,
   pas comme abréviations dans les phrases. On écrit « donc », pas « ⇒ ».
6. **Conclure.** La dernière phrase dit ce qui a été démontré, dans les termes de l'énoncé.

## Formulations utiles

| Pour | Écrire |
| --- | --- |
| Démontrer un « pour tout » | « Soit x ∈ E. Montrons que P(x). … Ainsi, pour tout x ∈ E, P(x). » |
| Démontrer un « il existe » | « Posons x = … . Alors … , donc x convient. » |
| Utiliser un « il existe » | « Par hypothèse, il existe x ∈ E tel que P(x). Fixons un tel x. » |
| Démontrer une équivalence | « Montrons les deux implications. (⇒) … (⇐) … » |
| Démontrer A = B (ensembles) | « Montrons A ⊂ B et B ⊂ A. » |
| Démontrer une unicité | « Soient x et y vérifiant P. Montrons que x = y. » |
| Appliquer un théorème | « La fonction f est continue sur le segment [a, b] et f(a)f(b) < 0, donc d'après le TVI (théorème des valeurs intermédiaires), il existe c ∈ ]a, b[ tel que f(c) = 0. » |

## Mots à surveiller

- « Il est clair que », « évidemment », « trivialement » : soit c'est vraiment immédiat et
  le mot est inutile, soit ça ne l'est pas et il cache un trou.
- « On a » en début de ligne sans dire pourquoi.
- « Car » suivi d'une formule sans verbe.
- « Pour n assez grand » sans dire à partir de quel rang, quand le rang compte dans la suite.

## Exemple commenté

**Rédaction fautive**

> u converge vers ℓ donc |u_n − ℓ| < ε donc u est bornée.

Problèmes : ε et n ne sont pas introduits, le rang N a disparu, les termes avant le rang
ne sont pas traités, aucune conclusion.

**Rédaction correcte**

> Supposons que (u_n) converge vers ℓ. En appliquant la définition avec ε = 1, il existe
> N ∈ ℕ tel que, pour tout n ≥ N, |u_n − ℓ| ≤ 1, donc |u_n| ≤ |ℓ| + 1.
> Posons M = max(|u_0|, …, |u_{N−1}|, |ℓ| + 1). Alors |u_n| ≤ M pour tout n ∈ ℕ :
> la suite (u_n) est bornée.
