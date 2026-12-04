# ==================================================
# TP05 : GESTION DE STOCK D'UNE BOUTIQUE
# ==================================================


# Définition du type Article
# Un article contient : nom, prix unitaire et quantité
Article = tuple[str, int, int]


# ==================================================
# PARTIE A : DONNEES ET AFFICHAGE
# ==================================================


def creer_stock_initial() -> list[Article]:
    """Crée et renvoie le stock initial de la boutique."""

    stock = [
        ("Ordinateur", 250000, 4),
        ("Clavier", 5000, 10),
        ("Souris", 3000, 3),
        ("Ecran", 85000, 8),
        ("Imprimante", 120000, 6),
        ("Disque dur", 25000, 12),
        ("Cle USB", 4000, 2)
    ]

    return stock


def afficher_stock(stock: list[Article]) -> None:
    """Affiche les articles du stock sous forme de tableau."""

    print()
    print("=" * 75)
    print("                    STOCK DE LA BOUTIQUE")
    print("=" * 75)

    print(
        f"{'N°':<5}"
        f"{'Article':<20}"
        f"{'Prix unitaire':>16}"
        f"{'Quantité':>12}"
        f"{'Valeur':>18}"
    )

    print("-" * 75)

    for numero, article in enumerate(stock, start=1):

        nom = article[0]
        prix = article[1]
        quantite = article[2]

        valeur = prix * quantite

        prix_formate = f"{prix:,}".replace(",", " ")
        valeur_formatee = f"{valeur:,}".replace(",", " ")

        print(
            f"{numero:<5}"
            f"{nom:<20}"
            f"{prix_formate:>16}"
            f"{quantite:>12}"
            f"{valeur_formatee:>18}"
        )

    print("-" * 75)


# ==================================================
# PARTIE B : CALCULS
# ==================================================


def valeur_totale(stock: list[Article]) -> int:
    """Calcule et renvoie la valeur totale du stock."""

    total = 0

    for article in stock:

        prix = article[1]
        quantite = article[2]

        total += prix * quantite

    return total


def articles_a_commander(
    stock: list[Article],
    seuil: int
) -> list[str]:
    """Renvoie les noms des articles dont la quantité est sous le seuil."""

    articles = []

    for article in stock:

        nom = article[0]
        quantite = article[2]

        if quantite < seuil:
            articles.append(nom)

    return articles


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite."""

    stock_trie = sorted(
        stock,
        key=lambda article: article[1] * article[2],
        reverse=True
    )

    return stock_trie


def chercher(stock: list[Article], nom: str) -> int | None:
    """Recherche un article par son nom et renvoie sa position ou None."""

    for indice, article in enumerate(stock):

        if article[0].lower() == nom.lower():
            return indice

    return None


# ==================================================
# PARTIE C : MODIFICATIONS
# ==================================================


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute un article au stock s'il n'existe pas déjà."""

    position = chercher(stock, article[0])

    if position is None:
        stock.append(article)
        print("Article ajouté avec succès.")

    else:
        print("Cet article existe déjà dans le stock.")


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité d'un article si le stock est suffisant."""

    position = chercher(stock, nom)

    if position is None:
        return False

    article = stock[position]

    nom_article = article[0]
    prix = article[1]
    quantite_actuelle = article[2]

    if quantite <= 0 or quantite > quantite_actuelle:
        return False

    nouvelle_quantite = quantite_actuelle - quantite

    # On remplace l'ancien tuple par un nouveau tuple
    stock[position] = (
        nom_article,
        prix,
        nouvelle_quantite
    )

    return True


# ==================================================
# PARTIE D : PROGRAMME PRINCIPAL
# ==================================================


def main() -> None:
    """Affiche le menu et permet de gérer le stock."""

    stock = creer_stock_initial()

    while True:

        print()
        print("=" * 45)
        print("          GESTION DE STOCK")
        print("=" * 45)

        print("1. Afficher le stock")
        print("2. Afficher le stock trié par valeur")
        print("3. Lister les articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")

        print("=" * 45)

        choix = input("Votre choix : ").strip()

        # CHOIX 1 : AFFICHER LE STOCK
        if choix == "1":

            afficher_stock(stock)

            total = valeur_totale(stock)

            print(
                f"Valeur totale du stock : "
                f"{total:,}".replace(",", " ") + " FCFA"
            )

        # CHOIX 2 : AFFICHER LE STOCK TRIE
        elif choix == "2":

            stock_trie = trier_par_valeur(stock)

            print("\nSTOCK CLASSE PAR VALEUR DECROISSANTE")

            afficher_stock(stock_trie)

        # CHOIX 3 : ARTICLES A COMMANDER
        elif choix == "3":

            articles = articles_a_commander(stock, 5)

            print("\nARTICLES A COMMANDER")

            if len(articles) == 0:
                print("Aucun article à commander.")

            else:
                for article in articles:
                    print("-", article)

        # CHOIX 4 : ENREGISTRER UNE VENTE
        elif choix == "4":

            nom = input("Nom de l'article à vendre : ")

            try:
                quantite = int(input("Quantité à vendre : "))

                resultat = vendre(stock, nom, quantite)

                if resultat:
                    print("Vente enregistrée avec succès.")

                else:
                    print("Vente impossible.")
                    print("Article inconnu ou quantité insuffisante.")

            except ValueError:
                print("Veuillez saisir une quantité entière.")

        # CHOIX 5 : AJOUTER UN ARTICLE
        elif choix == "5":

            nom = input("Nom du nouvel article : ")

            try:
                prix = int(input("Prix unitaire : "))
                quantite = int(input("Quantité initiale : "))

                if prix <= 0 or quantite <= 0:
                    print("Le prix et la quantité doivent être positifs.")

                else:
                    article = (nom, prix, quantite)

                    ajouter_article(stock, article)

            except ValueError:
                print("Veuillez saisir des nombres entiers.")

        # CHOIX 0 : QUITTER
        elif choix == "0":

            print("Merci d'avoir utilisé notre programme.")
            break

        else:
            print("Choix invalide. Veuillez réessayer.")


# ==================================================
# LANCEMENT DU PROGRAMME
# ==================================================

if __name__ == "__main__":
    main()