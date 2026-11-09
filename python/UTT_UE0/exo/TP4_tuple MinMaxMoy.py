'''
Fonction renvoyant plusieurs valeurs sous forme d'un tuple.
 Écrire une fonction minMaxMoy() qui reçoit une liste d'entiers et qui 
renvoie le minimum, le maximum et la moyenne de cette liste. Le 
programme principal appellera cette fonction avec la liste : 
[10, 18, 14, 20, 12, 16].

'''

def MinMaxMoyliste (liste):
    Min = min (liste) 
    Max = max(liste)
    Somme = sum (liste)
    Moy = Somme/len(liste)
    return (Min, Max, Somme)


liste=[10, 18, 14, 20, 12, 16]
tupl= MinMaxMoyliste (liste)
print (tupl)
print (type(tupl))
    