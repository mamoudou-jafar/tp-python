# Ticket de caisse

## Question 5
ValueError: invalid literal for int() with base 10: '850,5'
Explication :input() rend toujours un text,ici '850,5'.int essaie de le transformer en nombre entier, mais elle ne comprend que des chiffres,sans virgule.python ne peut pas convertir ce texte.

## Question 6
Le programme s'arrete a la ligne 11 (remise = montant_brut * TAUX_REMISE // 100)
avec : TypeError: unsupported operand type(s) for //: 'str' and 'int'
Explication : sans int(), quantite est du texte. La multiplication d'un entier par du texte est permise (elle repete le texte), donc les lignes precedentes passent.
Mais l'operateur // n'existe pas pour du texte : l'erreur n'apparait qu'a cette ligne.