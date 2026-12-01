#TP2 - Ticket de caisse
NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5
client = input(" Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix = int(input("prix unitaire (FCFA): "))
quantite = int(input("Quantite : "))
# Calculs
montant_brut = prix * quantite
# On utilise // (division entiere) pour que la remise soit un entier de francs.
remise = montant_brut * TAUX_REMISE // 100
net_a_payer = montant_brut - remise

print(montant_brut, remise, net_a_payer)