'''
 Le constructeur pour initier l’objet Point  getAbscisse() qui retourne l’abscisse du point en cours
 getOrdonne() qui retourne l’ordonné du point en cours
 setAbscisse( x) qui modifie l’abscisse du point en cours par x
 setOrdonne( y) qui modifie l’ordonné du point en cours par y
 Distance(P) qui retourne la distance entre le point en cours et le point P
 is_identique(P) qui retourne True si le point P et le point en cours sont superposés et False sinon
 affiche() qui affiche les coordonnées du point en cours'''




from MaVoiture import Voiture


class Point:
    def __init__(self, abscisse=0, ordonne=0): # Constructeur pour initier l’objet Point
        self.x = abscisse
        self.y = ordonne

    def getAbscisse(self): # Retourne l’abscisse du point en cours
        return self.x

    def getOrdonne(self): # Retourne l’ordonné du point en cours
        return self.y

    def setAbscisse(self, x): # Modifie l’abscisse du point en cours par x
        self.x = x

    def setOrdonne(self, y): # Modifie l’ordonné du point en cours par y
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def deplacer (self, dx, dy):    
        self.x += dx
        self.y += dy

    def distance(self, Position ): # retourne la distance entre le point en cours et le point P
        return (print(f'la distance entre les 2 points est: {((self.x - Position.x) ** 2 + (self.y - Position.y) ** 2) ** 0.5}'))

    def is_identique(self, Point): # retourne True si le point P et le point en cours sont superposés et False sinon
        if (self.x == Point.x) and (self.x == Point.y):
            return True
        else:
            return False

    def afficher(self) :                   # qui affiche les coordonnées du point en cours
        print (f'Point en cours sont X:{self.x} et y:{self.y}')





P1 = Point(0 ,0)
P2 = Point (10, 20)
P1.afficher()
P2.afficher()
P2.setOrdonne(40)
P2.getOrdonne()
P2.afficher()
P1.distance(P2)
P1.is_identique(P2)

v1 = Voiture('VW', 'Noir', 2013, 5)
print(v1)

