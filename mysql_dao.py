# mysql_dao.py

import mysql.connector
from models import Produit, Client

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "boutique"
}


def get_connection():
    return mysql.connector.connect(**CONFIG)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produit (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nom VARCHAR(100),
        prix FLOAT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS client (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nom VARCHAR(100),
        email VARCHAR(100) UNIQUE
    )
    """)

    conn.commit()
    conn.close()


# ---------- PRODUITS ----------

def ajouter_produit(nom, prix):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO produit (nom, prix) VALUES (%s, %s)", (nom, prix))
    conn.commit()
    conn.close()


def lister_produits():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produit")
    produits = [Produit(*row) for row in cursor.fetchall()]
    conn.close()
    return produits


def modifier_prix_produit(id_produit, nouveau_prix):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE produit SET prix = %s WHERE id = %s",
        (nouveau_prix, id_produit)
    )
    conn.commit()
    conn.close()


# ---------- CLIENTS ----------

def ajouter_client(nom, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO client (nom, email) VALUES (%s, %s)", (nom, email))
    conn.commit()
    conn.close()


def lister_clients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM client")
    clients = [Client(*row) for row in cursor.fetchall()]
    conn.close()
    return clients


def rechercher_client_par_email(email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM client WHERE email = %s", (email,))
    row = cursor.fetchone()
    conn.close()
    return Client(*row) if row else None
