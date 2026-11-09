# -*- coding: iso-8859-1 -*-

# Importe psycopg2 pour communiquer avec PostgreSQL
import psycopg2


# Classe permettant de gérer la connexion à la base PostgreSQL
class myDB:

    # Constructeur de la classe
    def __init__(self):

        # Nom de la base de données
        self.db = 'mydb'

        # Utilisateur PostgreSQL
        self.user = 'postgres'

        # Mot de passe PostgreSQL
        self.password = 'postgres'

        # La connexion sera créée plus tard
        self.connexion = None

        # Contiendra les requêtes SQL
        self.query = None

        # Contiendra le curseur PostgreSQL
        self.cursor = None

        # Appelle automatiquement la méthode connect()
        self.connect()


    # Méthode permettant de se connecter à PostgreSQL
    def connect(self):

        # Création de la connexion à la base de données
        self.connexion = psycopg2.connect(
        database=self.db,
        user=self.user,
        password=self.password,
        host='127.0.0.1',
        port=5432
        )

        # Création du curseur
        # Le curseur permet d'exécuter les requêtes SQL
        self.cursor = self.connexion.cursor()

        return


    # Méthode permettant de fermer la connexion
    def disconnect(self):

        # Ferme la connexion PostgreSQL
        self.connexion.close()


    # Méthode permettant de récupérer les données
    def select(self):

        # Requête SQL
        self.query = 'SELECT * from personne'

        # Exécute la requête
        self.cursor.execute(self.query)

        # Récupère toutes les lignes retournées
        rows = self.cursor.fetchall()

        # Retourne les résultats
        return rows
    
    # INSERT : ajouter une personne
    def insert(self, ligne):
        query = "INSERT INTO personne(id, nom1, nom2, prenom1, prenom2) VALUES (default, '%s','%s','%s','%s')" % (ligne[0], ligne[1], ligne[2], ligne[3])
        self.cursor.execute(query)
        self.connexion.commit()

    # COUNT : compter les personnes
    def count(self, patient):
        query = "SELECT COUNT(*) FROM personne WHERE nom1='%s' and prenom1='%s'" % (patient[0], patient[1])
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        return rows[0][0]

    # UPDATE : modifier une personne
    def update(self, id, nom, prenom):
        query = "UPDATE personne SET (nom, prenom)=('%s','%s') WHERE id='%d'" % (nom, prenom, id)
        self.cursor.execute(query)
        self.connexion.commit()


    def delete(self, id):
        query = "DELETE FROM personne WHERE id='%s'" % id
        self.cursor.execute(query)
        self.connexion.commit()

# Création de l'objet
db = myDB()


# SELECT
print("=== SELECT ===")

rows = db.select()

for row in rows:
    print(row)


# INSERT
print("\n=== INSERT ===")

db.insert("Martin", "Paul")

print("Personne ajoutée")


# COUNT
print("\n=== COUNT ===")

nombre = db.count("Martin", "Paul")

print("Nombre de personnes :", nombre)


# UPDATE
print("\n=== UPDATE ===")

# Exemple : modifier la personne ayant l'id 2
db.update(2, "Martin", "Pierre")

print("Personne modifiée")


# DELETE
print("\n=== DELETE ===")

# Exemple : supprimer la personne ayant l'id 2
db.delete(2)

print("Personne supprimée")  

# Fermeture de la connexion
db.disconnect()