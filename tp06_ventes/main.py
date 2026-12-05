"""Travail pratique noté TP06 : analyse des ventes de la boutique."""

VENTES: list[tuple[str, str, str, int, int]] = [
    ("lundi", "Oumarou", "riz", 5, 600),
    ("lundi", "Mariama", "sucre", 2, 850),
    ("mardi", "Oumarou", "huile", 1, 1500),
    ("mardi", "Farida", "riz", 10, 600),
    ("mercredi", "Mariama", "riz", 3, 600),
    ("mercredi", "Oumarou", "sucre", 4, 850),
    ("jeudi", "Hamza", "lait", 6, 500),
    ("jeudi", "Farida", "huile", 2, 1500),
    ("vendredi", "Oumarou", "lait", 2, 500),
    ("vendredi", "Mariama", "huile", 1, 1500),
]

type Vente = tuple[str, str, str, int, int]


def creer_ventes() -> list[Vente]:
    """Renvoie la liste des ventes enregistrées de la semaine."""
    return list(VENTES)


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    totaux: dict[str, int] = {}
    for _, _, article, quantite, prix_unitaire in ventes:
        totaux[article] = totaux.get(article, 0) + quantite * prix_unitaire
    return totaux


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    depenses: dict[str, int] = {}
    for _, client, _, quantite, prix_unitaire in ventes:
        depenses[client] = depenses.get(client, 0) + quantite * prix_unitaire
    return depenses


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste sans doublon et triée des articles achetés."""
    par_client: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        if client not in par_client:
            par_client[client] = set()
        par_client[client].add(article)
    return {client: sorted(articles) for client, articles in par_client.items()}


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus un jour donné."""
    return {client for jour_vente, client, _, _, _ in ventes if jour_vente == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie l'ensemble des clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles = fideles & clients_du_jour(ventes, jour)
    return fideles


def ventes_superieures_3000(ventes: list[Vente]) -> list[Vente]:
    """Renvoie la liste des ventes dont le montant dépasse 3 000 FCFA."""
    return [
        vente
        for vente in ventes
        if vente[3] * vente[4] > 3000
    ]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {article for _, _, article, _, _ in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le dictionnaire associant à chaque article son prix unitaire."""
    return {article: prix_unitaire for _, _, article, _, prix_unitaire in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    depenses = chiffre_par_client(ventes)
    return max(depenses, key=lambda client: depenses[client])


def main() -> None:
    """Affiche les résultats d'analyse des ventes de la semaine."""
    ventes = creer_ventes()

    ca_articles = chiffre_par_article(ventes)
    classement_articles = sorted(
        ca_articles.items(), key=lambda couple: couple[1], reverse=True
    )
    print("Chiffre d'affaires par article (du plus élevé au plus faible) :")
    for article, montant in classement_articles:
        print(f"  {article:<10} : {montant} FCFA")

    meilleur = meilleur_client(ventes)
    montant_meilleur = chiffre_par_client(ventes)[meilleur]
    print()
    print(f"Meilleur client : {meilleur} ({montant_meilleur} FCFA)")

    print()
    print("Articles achetés par client :")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client:<10} : {', '.join(articles)}")

    fideles_lun_mar_mer = sorted(
        clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    )
    print()
    print("Clients venus lundi, mardi et mercredi :")
    print(f"  {', '.join(fideles_lun_mar_mer)}")


if __name__ == "__main__":
    main()