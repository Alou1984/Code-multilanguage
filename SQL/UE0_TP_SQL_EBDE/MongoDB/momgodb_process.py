from pymongo import MongoClient

# Connexion au serveur MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Sélection de la base
db = client["mydb"]

# Sélection de la collection
collection = db["personne"]

# Ajouter un document
personne = {
    "nom": "Dupont",
    "prenom": "Christophe",
    "age": 55
}

collection.insert_one(personne)

# Lire les documents
for personne in collection.find():
    print(personne)

# Sélection de la collection
employer = db["employer"]


# ==========================================================
# 1. INSÉRER un employé
# ==========================================================

employe = {
    "matricule": 1,
    "nom": "Francois",
    "prenom": "Jean",
    "age": 30,
    "email": "jean.dupont@gmail.com",
    "telephone": "0601020304",
    "poste": "Developpeur",
    "service": "Informatique",
    "salaire": 3500,
    "ville": "Paris"
}

resultat = employer.insert_one(employe)

print("Employé inséré :", resultat.inserted_id)


# ==========================================================
# 2. AFFICHER les employés
# ==========================================================

print("\nListe des employés :")

for emp in employer.find():
    print(emp)


# ==========================================================
# 3. MODIFIER un employé
# ==========================================================

employer.update_one(
    {"matricule": 1},
    {
        "$set": {
            "poste": "Chef de projet",
            "salaire": 4500
        }
    }
)

print("\nEmployé modifié.")


# ==========================================================
# 4. AFFICHER après modification
# ==========================================================

print("\nAprès modification :")

for emp in employer.find():
    print(emp)


# ==========================================================
# 5. SUPPRIMER un employé
# ==========================================================

resultat = employer.delete_one(
    {"matricule": 1}
)

print("\nNombre de lignes supprimées :", resultat.deleted_count)


# ==========================================================
# 6. AFFICHER après suppression
# ==========================================================

print("\nAprès suppression :")

for emp in employer.find():
    print(emp)

# Fermer la connexion
client.close()