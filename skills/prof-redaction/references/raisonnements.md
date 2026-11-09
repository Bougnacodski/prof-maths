# Types de raisonnement

## Aide au choix, selon la forme de la conclusion

| La conclusion est… | Raisonnements à essayer |
| --- | --- |
| Une propriété indexée par n ∈ ℕ | Récurrence (simple, double, forte) |
| Une existence | Construction explicite ; analyse-synthèse ; théorème d'existence (TVI, point fixe, Bolzano-Weierstrass) |
| Une unicité | Supposer deux objets et montrer qu'ils sont égaux ; absurde |
| Existence et unicité | Analyse-synthèse (l'analyse donne l'unicité, la synthèse l'existence) |
| Une implication P ⇒ Q difficile en direct | Contraposée : non Q ⇒ non P |
| Une négation (« il n'existe pas », « n'est pas ») | Absurde |
| Une propriété universelle fausse | Contre-exemple |
| Une égalité d'ensembles | Double inclusion |
| Une inégalité | Étude de fonction, majorations successives, convexité, inégalités classiques |

## Fiches

### Récurrence

- **Quand** : propriété P(n) pour tout n ≥ n₀.
- **Rédaction** : définir P(n) explicitement ; initialisation ; hérédité (« Soit n ≥ n₀ tel que
  P(n). Montrons P(n + 1). ») ; conclusion.
- **Pièges** : oublier l'initialisation ; utiliser P(n + 1) dans l'hérédité ; récurrence forte
  nécessaire mais simple utilisée.

### Contraposée

- **Quand** : la négation de la conclusion donne plus de prise que l'hypothèse.
- **Rédaction** : « Raisonnons par contraposée : supposons non Q et montrons non P. »
- **Piège** : confondre contraposée (non Q ⇒ non P, équivalente) et réciproque
  (Q ⇒ P, différente).

### Absurde

- **Quand** : la conclusion est une négation, ou supposer son contraire donne un objet
  concret à manipuler.
- **Rédaction** : « Supposons par l'absurde que… » ; arriver à une contradiction explicite ;
  « C'est absurde, donc… ».
- **Piège** : une contradiction qui ne vient pas de l'hypothèse ajoutée signale une erreur
  ailleurs, pas une preuve.

### Analyse-synthèse

- **Quand** : trouver et caractériser tous les objets vérifiant une propriété.
- **Rédaction** : « Analyse : supposons que x convienne… alors nécessairement x = … » ;
  « Synthèse : vérifions que ce x convient. » ; conclure sur l'existence et l'unicité.
- **Piège** : oublier la synthèse ; l'analyse ne montre que l'unicité (au plus un candidat).

### Contre-exemple

- **Quand** : une affirmation universelle est fausse.
- **Rédaction** : exhiber l'objet, vérifier qu'il satisfait les hypothèses, vérifier qu'il
  ne satisfait pas la conclusion.
- **Piège** : un contre-exemple qui ne vérifie pas toutes les hypothèses ne prouve rien.

### Disjonction de cas

- **Quand** : le raisonnement diffère selon un paramètre (signe, parité, valeur nulle).
- **Rédaction** : annoncer les cas, vérifier qu'ils couvrent toutes les situations,
  traiter chacun.
- **Piège** : un cas oublié, souvent un cas limite (0, ensemble vide, égalité).
