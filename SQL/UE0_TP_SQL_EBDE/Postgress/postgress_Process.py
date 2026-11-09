# Importe la bibliothèque psycopg2 qui permet à Python
# de communiquer avec une base de données PostgreSQL
import psycopg2


# Établit une connexion avec la base de données PostgreSQL
connexion = psycopg2.connect(

    # Nom de la base de données à laquelle on veut se connecter
    database="mydb",

    # Nom de l'utilisateur PostgreSQL
    user="postgres",

    # Mot de passe de l'utilisateur PostgreSQL
    password="postgres",

    # Adresse du serveur PostgreSQL
    # 127.0.0.1 signifie que le serveur se trouve sur la machine locale
    host="127.0.0.1",

    # Port utilisé par PostgreSQL
    # 5432 est le port PostgreSQL par défaut
    port=5432
)


# Crée un curseur.
# Le curseur permet d'envoyer des requêtes SQL à PostgreSQL
cursor = connexion.cursor()


# Exécute une requête SQL.
# Ici, on récupère toutes les lignes de la table "personne"
cursor.execute("SELECT * FROM personne")


# Récupère toutes les lignes retournées par la requête
# et les parcourt une par une
for row in cursor.fetchall():

    # Affiche chaque ligne dans le terminal
    print(row)


# Ferme le curseur
cursor.close()


# Ferme la connexion avec PostgreSQL
connexion.close()