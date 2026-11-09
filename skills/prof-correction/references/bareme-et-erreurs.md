# Barème et catalogue d'erreurs

## Barème type sur 20

À adapter à chaque exercice, mais en gardant ces proportions :

| Élément | Part des points | Commentaire |
| --- | --- | --- |
| Idée directrice correcte | 25 % | Le bon outil, la bonne stratégie |
| Étapes mathématiques justifiées | 50 % | Réparties entre les étapes de la solution de référence |
| Vérification des hypothèses | 10 % | Chaque théorème appliqué à bon droit |
| Rédaction et conclusion | 15 % | Objets introduits, enchaînement clair, conclusion explicite |

Règles :

- Une étape juste mais non justifiée vaut au plus la moitié de ses points.
- Une erreur de calcul isolée qui ne change pas la nature du raisonnement coûte les points
  de l'étape, pas plus. Les étapes suivantes, justes à partir du résultat faux, gardent leurs points.
- Une erreur de logique qui rend la suite sans objet coûte les points de toute la suite.
- Un résultat final juste obtenu par un raisonnement faux ne vaut rien.

## Catalogue d'erreurs fréquentes

### Logique

- **Implication à l'envers** : montrer Q ⇒ P au lieu de P ⇒ Q.
- **Quantificateurs inversés** : « ∃N, ∀ε » au lieu de « ∀ε, ∃N » ; le rang dépend de ε.
- **Cas oublié** : n = 0, x = 0, ensemble vide, valeur propre nulle.
- **Raisonnement circulaire** : utiliser ce qu'on veut démontrer.
- **Récurrence mal fondée** : hérédité démontrée sans initialisation, ou hypothèse de
  récurrence utilisée au rang n + 1.
- **Exemple pris pour preuve** : vérifier sur des cas particuliers une propriété universelle.

### Hypothèses

- Théorème des valeurs intermédiaires appliqué sans continuité, ou hors d'un intervalle.
- Accroissements finis sans dérivabilité sur l'intervalle ouvert.
- Interversion limite et intégrale sans convergence uniforme (ou domination, en L3).
- Théorème du rang en dimension infinie.
- Division par une quantité qui peut s'annuler.

### Rédaction

- Variable utilisée avant d'être introduite (« soit ε > 0 » manquant).
- « Donc » sans justification nommée.
- Conclusion absente : le lecteur doit savoir ce qui a été démontré.
- Mélange de l'analyse et de la synthèse dans un raisonnement par analyse-synthèse.

### Calcul

- Signe, dérivée de composée, changement de variable sans changer les bornes,
  décalage d'indice dans une somme.

### Compréhension

- Convergence simple et convergence uniforme.
- Injectivité et surjectivité ; image et image réciproque.
- Suite bornée et suite convergente ; borne supérieure et maximum.
- Famille libre et famille génératrice ; dimension et cardinal.
- Fonction continue et fonction dérivable ; dérivable et de classe C¹.

## Exemple d'annotation

> **Copie :** « Comme f est continue sur [0, 1], f(0) < 0 et f(1) > 0, f s'annule. »
>
> **Annotation :** juste, mais nomme le théorème (TVI, théorème des valeurs intermédiaires)
> et précise qu'il donne un c dans ]0, 1[. Étape : 1,5/2.
