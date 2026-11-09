from pathlib import Path
import sqlite3

class MyDB:

    def __init__(self):
        self.db = Path(__file__).resolve().parent / "chinook.db"
        print("Base utilisée :", self.db)
        print("Existe :", self.db.exists())


        #self.db = 'chinook.db'
        self.connexion = None
        self.query = None
        self.cursor = None
        self.connect()

    def connect(self):
        self.connexion = sqlite3.connect(self.db)
        self.cursor = self.connexion.cursor()
        return

    def disconnect(self):
        self.connexion.close()

    def select(self, table):
        self.query = f'SELECT * FROM {table}'
        self.cursor.execute(self.query)
        rows = self.cursor.fetchall()
        return rows

    def insert(self, table, donnees):
        colonnes = ", ".join(donnees.keys())
        placeholders = ", ".join(["?"] * len(donnees))

        query = f"""
            INSERT INTO {table} ({colonnes})
            VALUES ({placeholders})
        """

        self.cursor.execute(query, list(donnees.values()))
        self.connexion.commit()

    def count(self, table, conditions):
        where = " AND ".join([f"{col} = ?" for col in conditions])

        query = f"SELECT COUNT(*) FROM {table} WHERE {where}"

        self.cursor.execute(query, list(conditions.values()))

        return self.cursor.fetchone()[0]


    def update(self, table, values, conditions):
        set_clause = ", ".join([f"{col} = ?" for col in values])
        where_clause = " AND ".join([f"{col} = ?" for col in conditions])

        query = f"""
            UPDATE {table}
            SET {set_clause}
            WHERE {where_clause}
        """

        params = list(values.values()) + list(conditions.values())

        self.cursor.execute(query, params)
        self.connexion.commit()


    def delete(self, table, conditions):
        where_clause = " AND ".join([f"{col} = ?" for col in conditions])

        query = f"DELETE FROM {table} WHERE {where_clause}"

        self.cursor.execute(query, list(conditions.values()))
        self.connexion.commit()
# =====================================
# CONNEXION À CHINOOK
# =====================================

db = MyDB()


# =====================================
# AFFICHER QUELQUES ARTISTES
# =====================================

db.cursor.execute("""
    SELECT ArtistId, Name
    FROM artists
    LIMIT 5
""")

print("Artistes :")

for artist in db.cursor.fetchall():
    print(artist)


# =====================================
# TEST COUNT()
# =====================================

nombre = db.count(
    "artists",
    {"Name": "AC/DC"}
)

print("\nNombre de AC/DC :", nombre)


# =====================================
# TEST UPDATE()
# =====================================

# On récupère le nom actuel
db.cursor.execute("""
    SELECT Name
    FROM artists
    WHERE ArtistId = 1
""")

ancien_nom = db.cursor.fetchone()[0]

print("\nAncien nom :", ancien_nom)


# Modification
db.update(
    "artists",
    {"Name": "AC/DC TEST"},
    {"ArtistId": 1}
)


# Vérification
db.cursor.execute("""
    SELECT ArtistId, Name
    FROM artists
    WHERE ArtistId = 1
""")

print("Après UPDATE :", db.cursor.fetchone())


# =====================================
# RESTAURER LA VALEUR ORIGINALE
# =====================================

db.update(
    "artists",
    {"Name": ancien_nom},
    {"ArtistId": 1}
)

print("Après restauration :")

db.cursor.execute("""
    SELECT ArtistId, Name
    FROM artists
    WHERE ArtistId = 1
""")

print(db.cursor.fetchone())


# =====================================
# TEST DELETE()
# =====================================

# On crée un artiste temporaire
db.cursor.execute("""
    INSERT INTO artists (Name)
    VALUES (?)
""", ("ARTISTE TEST",))

db.connexion.commit()

# Récupérer son ID
artist_id = db.cursor.lastrowid

print("\nArtiste temporaire créé :", artist_id)


# Vérifier qu'il existe
print(
    "Avant DELETE :",
    db.count(
        "artists",
        {"ArtistId": artist_id}
    )
)


# Supprimer l'artiste temporaire
db.delete(
    "artists",
    {"ArtistId": artist_id}
)


# Vérifier qu'il a été supprimé
print(
    "Après DELETE :",
    db.count(
        "artists",
        {"ArtistId": artist_id}
    )
)


# =====================================
# FERMETURE
# =====================================

db.disconnect()