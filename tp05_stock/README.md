# PARTIE E
## Question 1

J'ai utilisé la fonction sorted() parce qu'elle permet de créer une nouvelle liste triée sans modifier la liste originale.
Si j'avais utilisé sort(), le tri aurait directement modifié la liste originale.

## Question 2

Oui, la fonction vendre() modifie la liste reçue en diminuant la quantité de l'article vendu.

Comme un tuple ne peut pas être modifié directement, j'ai créé un nouveau tuple avec la nouvelle quantité, puis j'ai remplacé l'ancien tuple dans la liste.

La docstring indique que la fonction diminue la quantité d'un article si le stock est suffisant.