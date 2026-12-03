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
prix_txt = f"{prix:,}".replace(",", " ")
brut_txt = f"{montant_brut:,}".replace(",", " ")
remise_txt = f"{remise:,}".replace(",", " ")
net_txt = f"{net_a_payer:,}".replace(",", " ")
print("=" * 36)
print(f"{NOM_BOUTIQUE:^36}")
print("=" * 36)
print(f"Client : {client}")
print("-" * 36)
print(f"{'Article':<20}: {article}")
print(f"{'Prix unitaire':<20}:{prix_txt:>10} FCFA")
print(f"{'Quantite':<20}:{quantite:>10}")
print(f"{'Montant brut':<20}:{brut_txt:>10} FCFA")
print(f"{'Remise (5 %)':<20}:{remise_txt:>10} FCFA")
print("-" * 36)
print(f"{'NET A PAYER':<20}:{net_txt:>10} FCFA")
print("=" * 36)
print("  Jazakoumoullahou Khayran !")