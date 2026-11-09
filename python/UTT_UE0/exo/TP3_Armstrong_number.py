# Nombres d’Armstrong :
# Un nombre de Armstrong est un entier positif égale à la somme des cubes de ses 
# chiffres.
# Exemple :153 = 13 + 53 + 33 = 1 + 125 + 27 = 153 est un nombre de Armstrong
# 1. Ecrivez une fonction Armstrong(n) qui retourne « True » si n est un nombre 
#    de Armstrong ou « False » sinon, avec n un entier positif passé en paramètre.
# 2. Ecrivez la fonction Nombres_Armstrong(n) qui affiche tous les nombres de 
#    Armstrong inférieur ou égale à n, n est un entier positif passé en param


def Armstrong(n):  
    if n > 0:
        str_n = str (n)
        l_str_n = len(str_n)
        n_Armstrong = 0 
        for i in range (l_str_n) :
            n_Armstrong += int (str_n[i])**(l_str_n) 
        if n_Armstrong == n:
            print ('Le nombre est un nombre de Armstrong')
        else :
            print (' Le nombre n est pas  un nombre de Armstrong')
    else :
        print ('Le nombre n est pas  un nombre de Armstrong')

nombre = int(input("Entrez un nombre : "))
Armstrong(nombre)


    