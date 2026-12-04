"""
TP04 : Gestion d'une caisse avec les fonctions.
Université Islamique du Niger.
"""

# ==================================================
# CONSTANTES
# ==================================================

SEUIL_REMISE_1 = 50000
SEUIL_REMISE_2 = 20000

TAUX_REMISE_1 = 0.10
TAUX_REMISE_2 = 0.05

TAUX_FRAIS_MOBILE = 0.01


# ==================================================
# PARTIE A : FONCTIONS DE CALCUL
# ==================================================


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise selon le montant."""

    if montant >= SEUIL_REMISE_1:
        return TAUX_REMISE_1

    if montant >= SEUIL_REMISE_2:
        return TAUX_REMISE_2

    return 0.0


def calculer_remise(montant: int) -> int:
    """Calcule et renvoie le montant de la remise."""

    taux = calculer_taux_remise(montant)

    return int(montant * taux)


def calculer_frais(net: int, mode: str) -> int:
    """Calcule les frais supplémentaires selon le mode de paiement."""

    if mode == "M":
        return int(net * TAUX_FRAIS_MOBILE)

    return 0


def formater_montant(montant: int) -> str:
    """Formate un montant avec des espaces et FCFA."""

    montant_formate = f"{montant:,}".replace(",", " ")

    return montant_formate + " FCFA"


# ==================================================
# PARTIE B : FONCTIONS DE SAISIE ET D'AFFICHAGE
# ==================================================


def saisir_entier_positif(message: str) -> int:
    """Demande un entier strictement positif."""

    while True:

        try:
            nombre = int(input(message))

            if nombre > 0:
                return nombre

            print("Erreur : le nombre doit être strictement positif.")

        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")


def saisir_mode_paiement() -> str:
    """Demande un mode de paiement valide : E, M ou C."""

    while True:
        mode = input("Paiement (E=especes, M=mobile, C=credit) : ").strip().upper()
        if mode in ("E", "M", "C"):
            return mode
        print("Reponse invalide, recommencez.")


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne d'article alignée sur le ticket."""

    montant = quantite * prix_unitaire
    print(f"{article:<15}{quantite:>5}{prix_unitaire:>10}{montant:>12}")


def afficher_recapitulatif(
    nombre_articles: int,
    montant_brut: int,
    remise: int,
    frais: int,
    net_a_payer: int,
    mode: str
) -> None:
    """Affiche le récapitulatif final du ticket."""

    if mode == "C":
        print("Montant inscrit au cahier du client.")
    print("-" * 36)
    print(f"{'Nombre d articles':<20}:{nombre_articles:>10}")
    print(f"{'Montant brut':<20}:{formater_montant(montant_brut):>15}")
    print(f"{'Remise':<20}:{formater_montant(remise):>15}")
    print(f"{'Frais':<20}:{formater_montant(frais):>15}")
    print(f"{'NET A PAYER':<20}:{formater_montant(net_a_payer):>15}")


# ==================================================
# PARTIE C : PROGRAMME PRINCIPAL
# ==================================================


def main() -> None:
    """Saisit les articles et affiche le ticket de caisse."""

    montant_total = 0
    nombre_articles = 0

    while True:
        article = input("Article (vide pour terminer) : ").strip()
        if article == "":
            break
        prix_unitaire = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantite : ")
        afficher_ligne(article, quantite, prix_unitaire)
        montant_total += quantite * prix_unitaire
        nombre_articles += 1

    if nombre_articles == 0:
        print("Aucun article saisi.")
        return

    remise = calculer_remise(montant_total)
    montant_net = montant_total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(montant_net, mode)
    net_a_payer = montant_net + frais

    afficher_recapitulatif(
        nombre_articles, montant_total, remise, frais, net_a_payer, mode
    )


# ==================================================
# LANCEMENT DU PROGRAMME
# ==================================================

if __name__ == "__main__":
    main()