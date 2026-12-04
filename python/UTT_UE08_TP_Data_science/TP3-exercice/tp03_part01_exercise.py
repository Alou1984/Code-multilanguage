
import torch                    # Bibliothèque principale pour le calcul tensoriel et le deep learning
import torch.nn as nn           # Contient les couches et les fonctions pour construire les réseaux neuronaux
from torch.optim import Adam    # Optimiseur Adam pour mettre à jour les poids des réseaux
import sklearn.datasets         # Permet de générer des jeux de données artificiels
from torch.utils.data import Dataset, DataLoader  # Outils pour organiser et charger les données par lots
import matplotlib.pyplot as plt                   # Bibliothèque pour afficher les graphiques

# Affiche la version de PyTorch installée
print(torch.__version__)


# Utilisation du GPU si disponible, sinon utilisation du CPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# Classe permettant de créer notre jeu de données Swiss Roll
class SR_Dataset(Dataset):

    # Constructeur : prépare les données lors de la création du dataset
    def __init__(self):

        # Génère 10 000 points répartis sur une forme en spirale (Swiss Roll)
        # noise=0.3 ajoute du bruit aux données
        # random_state=None permet de générer des données différentes à chaque exécution
        srx, sry = sklearn.datasets.make_swiss_roll(
            n_samples=10000, noise=0.3, random_state=None
        )

        # Convertit les données NumPy en tenseur PyTorch de type float
        # La division par 10 réduit l'échelle des coordonnées
        srx = torch.tensor(srx, dtype=torch.float) / 10

        # Sélectionne les coordonnées X et Z pour obtenir des points en 2 dimensions
        # reshape(-1, 1) transforme chaque coordonnée en colonne
        # torch.cat(..., 1) assemble les deux colonnes
        self.x_train = torch.cat(
            (srx[:, 0].reshape(-1, 1), srx[:, 2].reshape(-1, 1)), 1
        )

    # Retourne le nombre total d'échantillons du dataset
    def __len__(self):
        return len(self.x_train)

    # Retourne un échantillon à partir de son indice
    def __getitem__(self, idx):
        return self.x_train[idx]

    # Retourne l'ensemble des données d'entraînement
    def get_data(self):
        return self.x_train


# Generator : réseau neuronal qui apprend à générer de faux points ressemblant aux données réelles

class Generator(nn.Module):

    # Constructeur du générateur
    def __init__(self):
        super().__init__()

        # Définition des couches du réseau neuronal
        self.network = nn.Sequential(

            # Couche d'entrée : reçoit un bruit aléatoire de 2 dimensions
            # et produit 128 valeurs
            nn.Linear(2, 128),
     
            # Fonction d'activation nonlineaire
            nn.ReLU(),

            # Deuxième couche : transforme 128 valeurs en 128 valeurs
            nn.Linear(128, 128),

            # Nouvelle fonction d'activation
            nn.ReLU(),

            # Couche de sortie : produit 2 coordonnées (x, y)
            nn.Linear(128, 2)
        )

    # Méthode qui réalise le passage des données dans le réseau
    def forward(self, noise):

        # Transmet le bruit dans les différentes couches
        return self.network(noise)


# Discriminator : réseau neuronal qui apprend à distinguer les vrais points des faux points
class Discriminator(nn.Module):

    # Constructeur du discriminateur : définit son architecture
    def __init__(self):

        # Initialise la classe parente nn.Module de PyTorch
        super().__init__()

        # Définit les différentes couches du réseau dans l'ordre
        self.network = nn.Sequential(

            # Reçoit un point composé de 2 coordonnées et produit 128 valeurs
            nn.Linear(2, 128),

            # Fonction d'activation qui conserve une petite pente pour les valeurs négatives
            nn.LeakyReLU(0.2),

            # Transforme les 128 valeurs précédentes en 64 valeurs
            nn.Linear(128, 64),

            # Applique une nouvelle fonction d'activation
            nn.LeakyReLU(0.2),

            # Produit une seule valeur représentant la probabilité que le point soit réel
            nn.Linear(64, 1),

            # Transforme la sortie en une valeur comprise entre 0 et 1
            nn.Sigmoid(),
        )

    # Méthode appelée automatiquement lorsqu'on utilise discriminator(samples)
    def forward(self, samples):

        # Transmet les échantillons dans toutes les couches du réseau
        return self.network(samples)


# Initialisation des modèles et des optimiseurs
generator = Generator().to(device)          # créer le générateur et l'envoyer sur le device choisi
discriminator = Discriminator().to (device) # créer le discriminateur et l'envoyer sur le device choisi

optim_g =  Adam(generator.parameters(), lr=0.0002, betas=(0.5, 0.999))                 # créer l'optimiseur Adam pour le générateur  avec lr=0.0002 est le taux d’apprentissage 
                                                                                       # et Lisse les variations de leur amplitude(beta2)
#optim_d =  Adam(discriminator.parameters(), lr=0.0002, betas=(0.5, 0.999))             # créer l'optimiseur Adam pour le discriminateur
optim_d = Adam(discriminator.parameters(), lr=0.0001, betas=(0.5, 0.999))


# Création de l'objet contenant les données Swiss Roll
dataset = SR_Dataset()

'''
#   Afficher les vraies données Swiss Roll
# Récupérer les vraies données
real_data = dataset.get_data().numpy()

# Afficher les vraies données
plt.scatter(real_data[:, 0], real_data[:, 1], color='blue')
plt.title("Real Samples - Swiss Roll")
plt.show()
'''

#dataloader = DataLoader(dataset, batch_size=128, shuffle=True)   #créer le DataLoader pour fournir les données par lots (batches de 128 exemples)
dataloader = DataLoader(dataset, batch_size=64, shuffle=True)

# Entraînement du GAN
#num_epochs = 500                # Nombre de passages complets sur le jeu de données
num_epochs = 1000  

criterion = nn.BCELoss()       # créer une fonction qui mesure l'erreur 
                               # entre la prédiction du réseau et la réponse 
                               # attendue ScriptModule.


# Répète l'entraînement pendant 5 époques
for epoch in range(num_epochs):

    # Parcourt le dataset par lots de données
    for real_samples in dataloader:

        # Envoie les vrais échantillons sur le CPU ou le GPU
        real_samples = real_samples.to(device)

        # Génération des échantillons  
        #  créer du bruit aléatoire et le transmettre au générateur
        batch_size = real_samples.size(0)               #récupère le nombre d'exemples dans le lot actuel
        noise = torch.randn(batch_size, 2).to(device)   #crée des valeurs aléatoires suivant une distribution normale en en 2D et place le bruit sur le CPU
        fake_samples = generator(noise)                 #transmet ce bruit au générateur

        real_labels = torch.ones(batch_size, 1).to(device)   #crée 128 étiquettes remplies de 1
        fake_labels = torch.zeros(batch_size, 1).to(device)  #crée 128 étiquettes remplies de 0

        # Entraînement du discriminateur
        # apprendre au discriminateur à reconnaître les vrais et les faux échantillons

        # 1. Remettre les gradients à zéro
        optim_d.zero_grad()   

        # 2. Faire passer les vrais échantillons dans le discriminateur
        output_real = discriminator(real_samples)

        # 3. Calculer l'erreur sur les vrais échantillons
        loss_real = criterion(output_real, real_labels)

        # 4. Faire passer les faux échantillons dans le discriminateur
        output_fake = discriminator(fake_samples.detach())

        # 5. Calculer l'erreur sur les faux échantillons
        loss_fake = criterion(output_fake, fake_labels)

        # 6. Calculer la perte totale
        loss_d = loss_real + loss_fake

        # 7. Calculer les gradients
        loss_d.backward()

        # 8. Mettre à jour les poids du discriminateur
        optim_d.step()


        # Entraînement du générateur
        # apprendre au générateur à tromper le discriminateur
        # Entraînement du générateur

        # 1. Remettre les gradients du générateur à zéro
        optim_g.zero_grad()

        # 2. Générer un nouveau bruit aléatoire
        noise = torch.randn(batch_size, 2).to(device)

        # 3. Générer de nouveaux faux échantillons
        fake_samples = generator(noise)

        # 4. Faire passer les faux échantillons dans le discriminateur
        output = discriminator(fake_samples)

        # 5. Calculer la perte du générateur
        loss_g = criterion(output, real_labels)

        # 6. Calculer les gradients
        loss_g.backward()

        # 7. Mettre à jour les poids du générateur
        optim_g.step()

    # Affiche la perte du discriminateur après chaque époque
    print(f"Epoch: {epoch} Loss D.: {loss_d}")

    # Affiche la perte du générateur après chaque époque
    print(f"Epoch: {epoch} Loss G.: {loss_g}")


# Validation : met le générateur en mode évaluation
generator.eval()

# créer un nouveau bruit aléatoire pour générer des points de test
# Créer 10 000 vecteurs de bruit aléatoire en 2 dimensions
noise_samples = torch.randn(10000, 2).to(device)

# Désactiver le calcul des gradients pendant la validation
with torch.no_grad():
    # Génère de nouveaux points à partir du bruit aléatoire
    generated_samples = generator(noise_samples)


# Visualisation des résultats

# Déplace les résultats sur le CPU, détache les calculs de gradients,
# puis convertit le tenseur PyTorch en tableau NumPy
generated_samples = generated_samples.cpu().detach().numpy()
'''
# Affiche les points générés sous forme de nuage de points rouges
plt.scatter(generated_samples[:, 0], generated_samples[:, 1], color='r')

# Ajoute un titre au graphique
plt.title('Generated Samples for Validation')
'''
# Afficher les vrais points en bleu

real_samples = dataset.get_data().numpy()

plt.scatter(
    real_samples[:, 0],
    real_samples[:, 1],
    color='blue',
    label='Real Samples'
)

# Afficher les points générés en rouge
plt.scatter(
    generated_samples[:, 0],
    generated_samples[:, 1],
    color='red',
    label='Generated Samples'
)

# Ajouter le titre et les noms des axes
plt.title('Real Samples vs Generated Samples')
plt.xlabel('X')
plt.ylabel('Y')

# Afficher la légende
plt.legend()

# Affiche le graphique
plt.show()




# Crée un histogramme 2D représentant la densité des points générés
plt.hist2d(generated_samples[:, 0], generated_samples[:, 1], bins=100)

# Ajoute un titre à l'histogramme
plt.title('Histogram of Generated Samples')

# Affiche l'histogramme
plt.show()
