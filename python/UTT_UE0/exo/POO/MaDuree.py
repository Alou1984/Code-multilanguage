

'''

Modélisation des durées:
Modéliser une classe pour gérer des durées. Ces durées seront contenues sous la 
forme d'un nombre d’heures, de minutes et un nombre de secondes.
1. Proposer un modèle de classe « Duree »
2. Proposer une présentation cohérente d’un objet de type « Duree »
3. Définir et implémenter la somme et la soustraction de deux durées
4. Définir et implémenter la somme et la soustraction d’un objet de type « Duree » avec 
un objet de type « int »
5. Définir et implémenter la somme et la soustraction d’un objet de type « int » avec un 
objet de type « Duree »
6. Définir et implémenter la comparaison de deux durées

'''



class Duree:
    def __init__(self, heure=0, min=0, sec=0):
        self.heure = heure
        self.min = min
        self.sec = sec

    def __str__(self):
        return "{}:{}:{}".format(self.heure, self.min, self.sec)

    def __add__(self, nbSecondes):
        duree = Duree(self.heure, self.min, self.sec)
        duree.sec += nbSecondes
        print(duree)

        if duree.sec >= 60:
            duree.min += duree.sec // 60
            duree.sec = duree.sec % 60

        if duree.min >= 60:
            duree.heure += duree.min // 60
            duree.min = duree.min % 60

        return duree

    def __add__(self, duree):
        return Duree(
            self.heure + duree.heure,
            self.min + duree.min,
            self.sec + duree.sec
        )

    def __radd__(self, nbSecondes):
        return self + nbSecondes

    def __eq__(self, autre_duree):
        return (
            self.heure == autre_duree.heure
            and self.sec == autre_duree.sec
            and self.min == autre_duree.min
        )

    def __gt__(self, duree):
        nb_sec1 = self.sec + self.min * 60 + self.heure * 3600
        nb_sec2 = duree.sec + duree.min * 60 + duree.heure * 3600
        return nb_sec1 > nb_sec2


d1 = Duree(15, 1, 65)
d2 = Duree(1, 55, 15)

print("somme : {}+{}={}".format(d1, d2, d1 + d2))
print(d1 > d2)
print("soustraction : {}-{}={}".format(d1, d2, d1 + d2))
print(d1 > d2)
print("egalite : {}=={}={}".format(d1, d2, d1 + d2))
print(d1 > d2)