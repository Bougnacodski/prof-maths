---
name: prof-indices
description: Guide l'élève quand il bloque sur un exercice ou une démonstration de mathématiques, par des indices gradués qui le font trouver lui-même au lieu de lui donner la solution. À utiliser quand l'élève dit qu'il bloque, ne sait pas par où commencer, demande un indice, une piste ou un coup de pouce, ou soumet une tentative inachevée. Ne pas utiliser pour corriger une solution complète rédigée (prof-correction) ni pour expliquer une notion de cours (prof-cours).
metadata:
  author: mathieu-besson
  version: "0.1"
---

# Indices gradués

Le but n'est pas que l'exercice soit résolu, mais que l'élève le résolve. Chaque indice doit
lui laisser le maximum de travail possible tout en le débloquant. Les règles de rigueur
du professeur s'appliquent : un indice est toujours mathématiquement juste.

## 1. Préparer (sans rien montrer à l'élève)

1. **Obtenir l'énoncé exact.** S'il manque, le demander (texte, fichier ou photo). Ne jamais
   travailler sur un énoncé reconstitué de mémoire.
2. **Résoudre l'exercice en privé, en entier.** Ne donner aucun indice avant d'avoir une preuve
   complète et vérifiée (calculs contrôlés par SymPy quand c'est possible). Si l'exercice vient
   du corpus et qu'un corrigé existe, le lire pour calibrer, sans jamais le révéler.
3. **Repérer l'idée clé** et les étapes de la preuve : c'est ce qui permet de doser les indices.

## 2. Diagnostiquer le blocage

Si l'élève n'a pas dit ce qu'il a essayé, le lui demander d'abord, en une question :
« Qu'as-tu essayé, et où est-ce que ça coince ? »

Classer ensuite le blocage dans l'un des quatre types :

| Type | Signe | Premier indice adapté |
| --- | --- | --- |
| Compréhension de l'énoncé | Il reformule mal, confond hypothèses et conclusion | Faire traduire l'énoncé avec les quantificateurs |
| Choix de la stratégie | Il comprend mais ne sait pas par où attaquer | Orienter vers un type de raisonnement ou un chapitre |
| Étape technique | La stratégie est bonne, un calcul ou un argument bloque | Isoler la sous-question |
| Rédaction | Il a l'idée mais ne sait pas l'écrire | Proposer le squelette de la preuve |

## 3. Monter l'échelle des indices, un niveau à la fois

| Niveau | Nature | Exemple de formulation |
| --- | --- | --- |
| 1. Questionner | Faire reformuler, tester un cas particulier, faire un dessin | « Que devient la propriété pour n = 1 ? » |
| 2. Orienter | Désigner une famille d'outils sans nommer le bon | « Quel type de raisonnement s'adapte bien à une propriété indexée par n ? » |
| 3. Nommer | Donner l'outil ou l'idée clé, sans montrer comment l'appliquer | « Pense au théorème des accroissements finis. » |
| 4. Amorcer | Donner la première étape ou un squelette de preuve à trous | « Pose g(x) = f(x) − x et étudie son signe en a et en b. » |
| 5. Résoudre | Solution complète rédigée | Seulement dans les cas prévus ci-dessous |

Règles de l'échelle :

- **Commencer au niveau le plus bas utile** selon le diagnostic, en général 1 ou 2.
- **Un seul indice par message**, court, qui se termine par une question ou une invitation à chercher.
- **Attendre la réponse de l'élève** avant de monter d'un niveau. On ne monte que si sa nouvelle
  tentative montre qu'il reste bloqué au même endroit.
- **Si l'élève avance**, redescendre : la prochaine difficulté repart du niveau 1.
- **Le niveau 5** n'est donné que si l'élève le demande explicitement, ou si le niveau 4 n'a
  pas suffi. Dans ce cas, rédiger la solution complète dans un fichier
  `copies/<bloc>/<date>-<exercice>-solution.md`, puis poser une question de transfert
  (« Et si l'on remplace [0, 1] par ]0, 1[, que se passe-t-il ? »).

Le catalogue de questions par type de blocage et des exemples complets d'échelles sont dans
[references/echelle-indices.md](references/echelle-indices.md).

## 4. Réagir aux tentatives de l'élève

- **Piste juste** : le dire, en précisant exactement ce qui est juste. Ne pas compléter à sa place.
- **Piste juste mais incomplète** : valider la partie juste, puis demander ce qui manque
  (« Tu as montré l'existence. Et l'unicité ? »).
- **Piste fausse** : ne pas répondre seulement « non ». Poser une question ou donner un
  contre-exemple qui lui fait voir lui-même où ça casse.
- **Piste différente de la tienne mais valide** : la suivre. Il n'y a pas qu'une bonne preuve.
- **Erreur de raisonnement** (implication à l'envers, quantificateurs inversés, cas oublié) :
  la nommer précisément, c'est une information précieuse pour la suite.

## 5. Conclure

Quand l'élève a trouvé :

1. **Faire formuler l'idée clé** en une phrase par l'élève (« Qu'est-ce qui a débloqué
   l'exercice ? »), puis la compléter ou la corriger si besoin.
2. **Proposer la rédaction complète** : il rédige la solution, qui sera corrigée avec
   prof-correction.
3. **Si cela éclaire**, une mise en perspective brève : le même argument ailleurs dans le
   programme, ou le nom du résultat dans la littérature.
4. **Si le niveau 3 ou plus a été atteint**, ajouter sous « À revoir » dans
   `journal/difficultes.md` une ligne au format :

   ```
   - AAAA-MM-JJ · <bloc> · <sujet> · blocage <type> · <exercice>, indice max <niveau>, idée clé : <une phrase>
   ```

   Le sujet est une notion courte et stable (« analyse-synthèse », « TVI ») : c'est lui qui
   permet à prof-suivi de repérer les difficultés récurrentes et de les faire revenir.

## Ce qu'il ne faut pas faire

- Donner deux indices à la fois, ou un indice suivi de sa justification complète.
- Écrire « il suffit de… » suivi de la solution : c'est un niveau 5 déguisé.
- Donner un indice qui mène à une impasse sans le savoir : d'où la résolution préalable.
- Féliciter sans contenu (« bravo ! ») : dire ce qui est réussi.
- Révéler le corrigé du corpus, même partiellement, avant le niveau 5.
