# TP3 - Caisse : plusieurs articles
SEUIL_1 = 50_000
TAUX_1 = 10
SEUIL_2 = 20_000
TAUX_2 = 5
TAUX_FRAIS = 1

total = 0
nb_articles = 0

# Saisie des articles
while True:
    nom = input("Article (vide pour terminer) : ").strip()
    if nom == "":
        break
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantite : "))
    if prix <= 0 or quantite <= 0:
        print("Prix ou quantite invalide, article ignore.")
        continue
    montant = prix * quantite
    total = total + montant
    nb_articles = nb_articles + 1
    print(f"{nom:<15}{quantite:>5}{prix:>10}{montant:>12}")
if nb_articles == 0:
    print("Aucun article saisie.")
    raise SystemExit
# Remise
if total >= SEUIL_1:
    remise = total * TAUX_1 // 100
elif total >= SEUIL_2:
    remise = total * TAUX_2 // 100
else:
    remise = 0
net = total - remise

# Mode de paiement
while True:
    mode = input("Paiement (E=especes, M=mobile, C=credit) : ").strip().upper()
    if mode in ("E", "M", "C"):
        break
    print("Reponse invalide, recommencez.")

frais = 0
match mode:
    case "E":
        pass
    case "M":
        frais = net * TAUX_FRAIS // 100
    case "C":
        print("Montant inscrit au cahier du client.")

net_a_payer = net + frais

# Recapitulatif
print("-" * 36)
print(f"{'Nombre d articles':<20}:{nb_articles:>10}")
print(f"{'Montant brut':<20}:{total:>10} FCFA")
print(f"{'Remise':<20}:{remise:>10} FCFA")
print(f"{'Frais':<20}:{frais:>10} FCFA")
print(f"{'NET A PAYER':<20}:{net_a_payer:>10} FCFA")