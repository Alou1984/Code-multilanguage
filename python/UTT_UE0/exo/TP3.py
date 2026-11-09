############################################################################################
#    Cryptologie :
# La légende raconte que Jules César transmettait ses messages en décalant chaque 
# lettre de 3 positions : A devient D, B devient E,… X devient A
# Les chiffres sont décalés de la même façon, les autres caractères (espaces, virgules, 
# points…) ne sont pas modifiés.
# Écrire une fonction cryptographie_JC(message) réalisant le cryptage d’un message 
# passé en paramètre sous forme d’une chaîne en utilisant la méthode de Jules César

# Element de solution:
# - La fonction ord(c) permet de récupérer le code ASCII du caractère c
# - La fonction chr(code) permet de récupérer le caractère correspondant au code ASCII donné
#############################################################################################

def cryptographie_JC(message):
    message_crypte = ""
    message_length = len(message)
    for i in range(message_length):
        char = message[i]
        if 'A' <= char <= 'Z':
            # Décalage de 3 positions pour les lettres majuscules
            char_crypte = chr((ord(char) - ord('A') + 3) % 26 + ord('A'))
        elif 'a' <= char <= 'z':
            # Décalage de 3 positions pour les lettres minuscules
            char_crypte = chr((ord(char) - ord('a') + 3) % 26 + ord('a'))
        else:
            # Les autres caractères ne sont pas modifiés
            char_crypte = char
        message_crypte += char_crypte
    return message_crypte

input_message = "Bonjour, comment ça va ? papa Alassane nouveau etudiant MS EBDE"
print(f"Message non crypté : {input_message}")
print(f"Message crypté : {cryptographie_JC(input_message)}")