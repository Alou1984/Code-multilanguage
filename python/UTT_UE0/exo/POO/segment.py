'''

Définir une classe Segment caractérisée le point d’origine et le point d’extrémité, avec les méthodes :  Le constructeur pour initier l’objet Segment  getExtremite() qui retourne l’extrémité du segment en cours
 getOrigine() qui retourne l’origine du segment en cours
 setExtremite(P ) qui modifie l’extrémité du segment en cours par le point P
 setOrigine( P) qui modifie l’origine du segment en cours par le point P
 longueur() qui retourne la longueur du segment en cours
 getMilieu() qui retourne le point milieu du segment en cours
 affiche() qui affiche l’origine et l’extrémité du segment en cours

'''
from MonPoint import Point

class Segment:

    def __init__(self, ori, ext ):
        self.ori = ori
        self.ext = ext

    def getOrigine(self) :                      #qui retourne l’origine du segment en cours
        return self.ori
    
    
    def getExtremite(self) :                      #qui retourne l’origine du segment en cours
        return self.ext 


    def setExtremite(self, ext):                  #qui modifie l’extrémité du segment en cours par le point P
        self.ext = ext
     

    def setOrigine(self, ori):                     #qui modifie l’origine du segment en cours par le point P
        self.ori = ori
   

    def longueur(self ):                        #qui retourne la longueur du segment en cours##
        ori = self.getOrigine()
        ext = self.getExtremite()
        return(ori.distance(ext))

    def getMilieu(self):                       #qui retourne le point milieu du segment en cours
        ori = self.getOrigine()
        ext = self.getExtremite()
        Milieu_x = (ori.getAbscice() + ext.getAbscice())/2
        Milieu_y = (ori.getOrdonne() + ext.getOrdonne())/2
        Milieu = Point (Milieu_x, Milieu_y )
        return (Milieu)

        '''

    def affiche(self):                         #qui affiche l’origine et l’extrémité du segment en cours
        print (f'Origine : {self.getOrigine().afficher()}')
        print (f'Extremite : {self.getExtremite().afficher()}')
'''

    def affiche(self):
        print("Origine :", end=" ")
        self.getOrigine().afficher()

        print("Extremite :", end=" ")
        self.getExtremite().afficher()

P1 = Point (10,63)
P2 = Point (23, 56)
Seg = Segment (P1, P2)
Seg.affiche()
