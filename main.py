# main.py

import sqlite_dao as dao
# Pour MySQL → remplacer par :
# import mysql_dao as dao


def menu():
    print("""
1. Ajouter produit
2. Lister produits
3. Modifier prix produit
4. Ajouter client
5. Lister clients
6. Rechercher client par email
0. Quitter
""")


def main():
    dao.init_db()

    while True:
        menu()
        choix = input("Choix : ")

        if choix == "1":
            nom = input("Nom produit : ")
            prix = float(input("Prix : "))
            dao.ajouter_produit(nom, prix)

        elif choix == "2":
            for p in dao.lister_produits():
                print(p)

        elif choix == "3":
            idp = int(input("ID produit : "))
            prix = float(input("Nouveau prix : "))
            dao.modifier_prix_produit(idp, prix)

        elif choix == "4":
            nom = input("Nom client : ")
            email = input("Email : ")
            dao.ajouter_client(nom, email)

        elif choix == "5":
            for c in dao.lister_clients():
                print(c)

        elif choix == "6":
            email = input("Email : ")
            client = dao.rechercher_client_par_email(email)
            print(client if client else "Client non trouvé")

        elif choix == "0":
            break

        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()
