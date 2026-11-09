####################################################################################
# Formatage des nombres flottants:
# Réaliser un programme qui affiche la partie entière et les 4 premières décimales 
# uniquement de la partie flottante d’un nombre réel. 
# On souhaite également que l’affichage des flottants se fait avec une virgule et non un 
# point. 
# Exemple : 
# Pour « 15.99999999999999 », afficher « 15,9999 »
# Pour « 5.123456789 », afficher « 5,1234 »
#####################################################################################

def format_float(number):
    # Convertir le nombre en chaîne de caractères
    number_str = str(number)
    
    # Séparer la partie entière et la partie décimale
    if '.' in number_str:
        integer_part, decimal_part = number_str.split('.')
    else:
        integer_part, decimal_part = number_str, '0'
    
    # Prendre les 4 premières décimales
    decimal_part = decimal_part[:4]
    
    # Remplacer le point par une virgule
    formatted_number = f"{integer_part},{decimal_part}"
    
    return formatted_number

formatted_result = format_float(15.99999999999999)
print(f'le nombre reel est : 15.99999999999999\n Le nombre formaté est : {formatted_result}')  # Affiche '15,9999'