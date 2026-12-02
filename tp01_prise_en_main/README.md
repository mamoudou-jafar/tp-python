# TP1 - Prise en main
## Question 2
uv 0.13.9 (6b2d39dcc 2026-11-17 x86_64-pc-windows-msvc)
cpython-3.14.10-windows-x86_64-none    AppData\Roaming\uv\python\cpython-3.14-windows-x86_64-none\python.exe

## Question 4
Non. 2**64 ne tient pas dans un unsigned long de 64 bits.
La plus grande valeur d'une case de 64 bits est 2**64 - 1 (on commence à 0),
et 2**64 est plus grand d'une unite : il y aurait un debordement en C.
En Python, les entiers n'ont pas de taille maximale, donc 2**64 s'affiche
normalement : 18446744073709551616.

## Question 5
L'erreur est une SyntaxError (unterminated string literal) :
le texte commence par un guillemet mais Python ne trouve jamais le guillemet fermant.

## Question 10
SyntaxError : '(' was never closed - ligne 9
IndentationError : expected an indented block after 'if' statement on line 12 - ligne 13
NameError: name 'nom_modul' is not defined. Did you mean: 'nom_module'?