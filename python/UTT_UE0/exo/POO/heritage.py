class Vehicule:
    unAttributDeClasseMere = 0

    def __init__(self, moteur, nbPortes):
        self.moteur = moteur
        self.nbPortes = nbPortes
        self.nbRouses = 4
        Vehicule.unAttributDeClasseMere += 1

    def rouler(self):
        print("un véhicule qui roule...")


class Voiture(Vehicule):
    unAttributDeClasseFille = 0

    def __init__(self, marque, moteur, nbPortes):
        self.marque = marque
        Vehicule.__init__(self, moteur, nbPortes)
        Voiture.unAttributDeClasseFille += 1

    def klaxonner(self):
        print("une voiture klaxonne!!!")


v = Voiture('BMW', 'Electrique', 5)
print(v.marque)
print(v.nbRouses)
print(dir(v))