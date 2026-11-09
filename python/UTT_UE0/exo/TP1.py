####################################################################################
# Gestion des chaines de caractères
# Réaliser la fonction « remplacer_mot( mot1 , mot2 , ch ) » qui remplace le mot 
# mot1 dans la chaine ch par le mot mot2. 
# mot1, mot2 et ch étant des chaines de caractères passés en paramètres.
# Proposer une solution sans utiliser la fonction « replacer » de Python.
# Proposer une solution sans utiliser la fonction « replace »
# Exemple d’exécution:
# >>>remplacer_mot(‘com’,’cam’,’coméra’)
# >>> ‘caméra’
#####################################################################################



def remplacer_mot(mot1, mot2, ch):
    ch = ch.split(mot1)
    return mot2.join(ch)

resultat = remplacer_mot('com', 'cam', 'coméra')
print(resultat)  # Affiche 'caméra'