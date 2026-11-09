''' 
 1- Développez un script python pour transformer les fichiers .csv en un seul fichier au format 
JSON ou chaque ligne correspond à un ticket au format définit plus haut. 
2- Créer autant de fichier JSON qu’il y’a de magasin et regrouper les tickets par magasin. - 
Le nom du fichier doit respecter ce format : ID_MAGASIN_YYYYMMDDHHMMSS.JSON - 
Chaque ligne du fichier doit correspondre à un ticket du même magasin 

'''
import os
#import json

class Article:

    def __init__(self, produit, categorie, prix_u, qte):
        self.produit = produit
        self.categorie = categorie
        self.prix_u = float(prix_u.replace(",", "."))
        self.qte = int(qte)

    def article_to_dict(self):   # Transforme l'article en dictionnaire
        return {
            "produit": self.produit,
            "categorie": self.categorie,
            "prix_u": self.prix_u,
            "qte": self.qte
        }


class Ticket:

    def __init__(self, magasin, date, heure, client, id_ticket):

        self.magasin = magasin
        self.date = date
        self.heure = heure
        self.client = client
        self.id_ticket = id_ticket

        # Liste des articles
        self.articles = []

        # Nombre d'articles
        self.nb_articles = 0

    def ajouter_article(self, article):

        self.articles.append(article)

        # On augmente le nombre d'articles
        self.nb_articles += 1

    def ticket_to_dict(self):

        #print("TEST ticket_to_dict")

        dico = {
            "magasin": self.magasin,
            "timestamp": f"{self.date} {self.heure}",
            "client": self.client,
            "id_ticket": self.id_ticket,
            "nb_articles": self.nb_articles,
            "articles": [
                article.article_to_dict()
                for article in self.articles
            ]
        }

        #print("DICO =", dico)

        return dico

class ConvertisseurCSVJSON:

    # Constructeur : on donne le nom du fichier CSV
    # et le dossier où seront enregistrés les fichiers
    def __init__(self, dossier_sortie):
        self.dossier_sortie = dossier_sortie

    # Transforme un prix comme "12,50" en nombre 12.50
    def prix(self, valeur):
        return float(valeur.replace(",", "."))

    # Transforme une valeur en nombre entier
    def entier(self, valeur):
        return int(valeur)

    # Lit le fichier CSV
    def lire_csv(self, fichiers):

        tickets = []

        for nom_fichier in fichiers:

            with open(nom_fichier, "r", encoding="utf-8") as fichier:

                for ligne in fichier:

                    ligne = ligne.strip()

                    if ligne == "":   # s'il a ligne est vide 
                        continue      # prochaine iteration

                    #transforme la ligne en  liste 
                    ligne = ligne.split(";")

                    # Récupère le client
                    client = ligne[4]

                    if client == "":
                        client = None
                    else:
                        client = self.entier(client)

                    # Récupère l'id du ticket
                    id_ticket = ligne[2]

                    if id_ticket == "":
                        id_ticket = None
                    else:
                        id_ticket = self.entier(id_ticket)

                    # Crée le ticket
                    ticket = Ticket(
                        magasin=ligne[1],
                        date=ligne[0],
                        heure=ligne[3],
                        client=client,
                        id_ticket=id_ticket
                    )

                    # Les articles commencent à la colonne 5
                    i = 5

                    while i + 3 < len(ligne):

                        produit = ligne[i]
                        categorie = ligne[i + 1]
                        prix = ligne[i + 2]
                        quantite = ligne[i + 3]

                        if ( produit != "" and categorie != "" and prix != "" and quantite != ""):

                            article = Article( produit,categorie, prix,quantite)
                            ticket.ajouter_article(article)
                        i += 4

                    tickets.append(ticket)

        return tickets

    def regrouper_par_magasin(self, tickets):  # Regroupe les tickets par magasin

        magasins = {}  # dico vide 

        for ticket in tickets:   # Parcourt tous les tickets
            if ticket.magasin == "":   #ignore les tickets dont le magasin est vide
                continue

            if ticket.magasin in magasins:    # Si la clef ticket de magasin existe deja dans la dico de magasin
                magasins[ticket.magasin].append(ticket)  # ajouter le ticket

            # Sinon
            else:    
                magasins[ticket.magasin] = [ticket] # crée une nouvelle liste
        return magasins

    # Crée un fichier JSON pour chaque magasin
    def ecrire_json(self, magasins):

        for magasin in magasins:

            
            ticket = magasins[magasin][0]    # Premier ticket du magasin

            # Date : JJ/MM/AAAA -> AAAAMMJJ
            date = (
                ticket.date[6:]
                + ticket.date[3:5]
                + ticket.date[0:2]
            )

            # Heure : HH:MM:SS -> HHMMSS
            heure = ticket.heure.replace(":", "")

            # Nom du fichier
            nom_fichier = (
                self.dossier_sortie
                + "/"
                + str(magasin)
                + "_"
                + date
                + heure
                + ".JSON"
            )

            # Ouverture du fichier
            with open(nom_fichier, "w", encoding="utf-8") as fichier:

                # Tous les tickets de ce magasin
                for ticket in magasins[magasin]:

                    # Ticket -> dictionnaire
                    dico = ticket.ticket_to_dict()

                    # Dictionnaire -> JSON
                    fichier.write("{")
                    fichier.write(f'"magasin": "{dico["magasin"]}",')
                    fichier.write(f'"timestamp": "{dico["timestamp"]}",')
                    fichier.write(f'"client": {dico["client"]},')
                    fichier.write(f'"id_ticket": {dico["id_ticket"]},')
                    fichier.write(f'"nb_articles": {dico["nb_articles"]},')
                    fichier.write('"articles": [')

                    for i, article in enumerate(dico["articles"]):

                        fichier.write("{")
                        fichier.write(f'"produit": "{article["produit"]}",')
                        fichier.write(f'"categorie": "{article["categorie"]}",')
                        fichier.write(f'"prix_u": {article["prix_u"]},')
                        fichier.write(f'"qte": {article["qte"]}')
                        fichier.write("}")

                        if i < len(dico["articles"]) - 1:
                            fichier.write(",")

                    fichier.write("]")
                    fichier.write("}")
                    fichier.write("\n")

                    # Un ticket par ligne
                    fichier.write("\n")


fichiers = [
    "input/data2.csv",
    "input/data3.csv",
    "input/data4.csv",
    "input/data5.csv",
    "input/data6.csv",
    "input/data7.csv",
    "input/data8.csv",
    "input/data9.csv",
]

# Créer le convertisseur
convertisseur = ConvertisseurCSVJSON("output")

# Lire les 8 fichiers
tickets = convertisseur.lire_csv(fichiers)

# Regrouper les tickets par magasin
magasins = convertisseur.regrouper_par_magasin(tickets)

print(f'nbre de magesin:{ len(magasins)}')  # Nombre de magasin

'''
print(f'liste des magasin :')  # lste de magasin
for magasin, tickets in magasins.items():
    print(magasin)
'''
# Créer les fichiers JSON
convertisseur.ecrire_json(magasins)

print("Nombre de tickets :", len(tickets))

#print("Premier ticket :")
#print(tickets[0].ticket_to_dict())