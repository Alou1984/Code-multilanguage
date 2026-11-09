class Voiture:
    """Classe modélisant une voiture"""

    #attribut de classe : nombre de voitures construites
    compteur = 0

    #constructeur
    def __init__(self, marque, couleur, annee, position):
        print("construction en cours...{}".format(self))
        self.marque = marque          #attribut : marque
        self.couleur = couleur
        self.annee = annee
        self.position = position
        Voiture.compteur += 1
        print("construction terminée")
    
    def __repr__(self):         # Méthode qui convertit une Voiture en chaine de caractère
        return "Voiture[{}] :\nmarque : {}\ncouleur : {}\nannée : {}\nderniere position : {}"\
        .format(Voiture.compteur, self.marque, self.couleur, self.annee, self.position)

    def avancer(self, distance):
        self.position += distance

    def toString(self):
        """Méthode qui convertit une voiture en chaîne"""
        return "Voiture[{}] :\nmarque : {}\ncouleur : {}\nannée : {}\ndernière position : {}".format(
            Voiture.compteur,
            self.marque,
            self.couleur,
            self.annee,
            self.position
        )

    def __getattr__(self, param):
        print("Tentative d'accès à un attribut absent : {}".format(param))

   # NbVV = classmethod(NbVoitureVendues)
    #info = staticmethod(Info)





v1 = Voiture('VW', 'Noir', 2013, 5)
print("type={}".format(type(v1)))
print(v1.toString())

v1.avancer(30)

v2 = Voiture('Renault', 'Bleu', 2018, 0)
print(v1.toString())
print(v2.toString())


# Créer une instance de la classe Voiture
v1 = Voiture('VW', 'Noir', 2013, 5)

# Afficher le compteur de la classe et celui de l'instance
print(
    "classe : {}\ninstance : {}".format(
        Voiture.compteur,
        v1.compteur
    )
)

# Essayer d'accéder à l'attribut 'marque'
# depuis la classe et depuis l'instance
try:
    print(
        "classe : {}\ninstance : {}".format(
            Voiture.marque,
            v1.marque
        )
    )

# Si 'marque' n'existe pas comme attribut de classe,
# une AttributeError est générée
except AttributeError:
    print("Attribut d'instance non disponible depuis la classe1")


# Créer une instance de la classe Voiture
v1 = Voiture('TESLA', 'Noir', 2013, 5)

# Afficher :
# - dir(v1) : tous les attributs et méthodes accessibles depuis l'objet v1
# - v1.__dict__ : les attributs propres à l'instance v1
print(
    "dir(v1) :\n{}\n__dict__ :\n{}".format(
        dir(v1),
        v1.__dict__
    )
)

# __class__           : indique la classe de l'objet.
# __delattr__         : permet de supprimer un attribut de l'objet.
# __dict__            : contient les attributs de l'objet sous forme de dictionnaire.
# __dir__             : retourne la liste des attributs et méthodes accessibles.
# __doc__             : contient la documentation (docstring) de la classe ou de la méthode.
# __eq__              : compare deux objets avec l'opérateur ==.
# __firstlineno__     : indique le numéro de la première ligne où la classe a été définie.
# __format__          : définit le formatage de l'objet avec format().
# __ge__              : compare avec >= (supérieur ou égal).
# __getattribute__    : permet d'accéder aux attributs de l'objet.
# __getstate__        : récupère l'état de l'objet, notamment pour la sérialisation.
# __gt__              : compare avec > (strictement supérieur).
# __hash__            : retourne une valeur de hachage de l'objet.
# __init__            : initialise un nouvel objet après sa création.
# __init_subclass__   : appelé lorsqu'une nouvelle classe hérite de cette classe.
# __le__              : compare avec <= (inférieur ou égal).
# __lt__              : compare avec < (strictement inférieur).
# __module__          : indique le module Python dans lequel la classe est définie.
# __ne__              : compare deux objets avec !=.
# __new__             : crée une nouvelle instance de la classe.
# __reduce__          : fournit les informations nécessaires pour sérialiser l'objet.
# __reduce_ex__       : version améliorée de __reduce__ pour la sérialisation.
# __repr__            : retourne une représentation textuelle de l'objet, destinée au développeur.
# __setattr__         : permet de modifier ou créer un attribut de l'objet.
# __sizeof__          : retourne la taille mémoire approximative de l'objet.
# __static_attributes__: indique certains attributs utilisés statiquement dans la classe.
# __str__              : retourne une représentation lisible de l'objet pour l'utilisateur.
# __subclasshook__     : permet de personnaliser la vérification des sous-classes.
# __weakref__          : permet de créer des références faibles vers l'objet.

# annee               : attribut contenant l'année de la voiture.
# avancer             : méthode permettant de faire avancer la voiture.
# compteur            : attribut indiquant le nombre d'objets/voitures selon la définition de la classe.
# couleur             : attribut contenant la couleur de la voiture.
# marque              : attribut contenant la marque de la voiture.
# position            : attribut indiquant la position actuelle de la voiture.
# toString             : méthode qui retourne les informations de la voiture sous forme de texte.




v = Voiture('Peugeot', 'Noir', 2013, 5)
print("coto = {}, couleur = {}".format(v.coto, v.couleur))