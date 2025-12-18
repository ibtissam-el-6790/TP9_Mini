# sqlite_dao.py

import sqlite3
from models import Produit, Client

DB_NAME = "boutique.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produit (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        prix REAL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS client (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT,
        email TEXT UNIQUE
    )
    """)

    conn.commit()
    conn.close()


# ---------- PRODUITS ----------

def ajouter_produit(nom, prix):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO produit (nom, prix) VALUES (?, ?)", (nom, prix))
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
        "UPDATE produit SET prix = ? WHERE id = ?",
        (nouveau_prix, id_produit)
    )
    conn.commit()
    conn.close()


# ---------- CLIENTS ----------

def ajouter_client(nom, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO client (nom, email) VALUES (?, ?)", (nom, email))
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
    cursor.execute("SELECT * FROM client WHERE email = ?", (email,))
    row = cursor.fetchone()
    conn.close()
    return Client(*row) if row else None
