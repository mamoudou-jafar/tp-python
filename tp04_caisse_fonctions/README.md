# Question 11

J'ai testé la fonction calculer_remise() dans le mode interactif avec trois montants différents :

1.Pour 10 000 FCFA : le résultat est 0 FCFA, car le montant est inférieur au seuil de 20 000 FCFA.

2.Pour 30 000 FCFA : le résultat est 1 500 FCFA, car le taux de remise est de 5 %.

3.Pour 60 000 FCFA : le résultat est 6 000 FCFA, car le taux de remise est de 10 %.

Les résultats obtenus sont corrects et correspondent aux seuils de remise définis dans mon programme.

Cet essai aurait été impossible avec la version du TP précédent, car le programme n'était pas encore organisé en fonctions indépendantes. Dans cette nouvelle version, je peux importer directement calculer_remise() et la tester sans exécuter tout le programme.