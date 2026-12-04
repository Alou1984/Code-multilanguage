
import torch
import torch.nn as nn
from torch.optim import Adam
import sklearn.datasets
from torch.utils.data import Dataset, DataLoader
import matplotlib.pyplot as plt

# Utilisation du GPU si disponible
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


class SR_Dataset(Dataset):
    def __init__(self):
        srx, sry = sklearn.datasets.make_swiss_roll(
            n_samples=10000, noise=0.3, random_state=None
        )
        srx = torch.tensor(srx, dtype=torch.float) / 10
        self.x_train = torch.cat(
            (srx[:, 0].reshape(-1, 1), srx[:, 2].reshape(-1, 1)), 1
        )

    def __len__(self):
        return len(self.x_train)

    def __getitem__(self, idx):
        return self.x_train[idx]

    def get_data(self):
        return self.x_train


# Generator
class Generator(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(2, 128),
            nn.ReLU(),

            nn.Linear(128, 128),
            nn.ReLU(),

            nn.Linear(128, 2)
        )

    def forward(self, noise):
        return self.network(noise)


# Discriminator (Critic pour WGAN)
class Discriminator(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(2, 128),
            nn.LeakyReLU(0.2),

            nn.Linear(128, 64),
            nn.LeakyReLU(0.2),

            nn.Linear(64, 1)
        )

    def forward(self, samples):
        return self.network(samples)


# Initialisation des modèles et optimiseurs
generator = Generator().to(device)
discriminator = Discriminator().to(device)

optim_g = Adam(
    generator.parameters(),
    lr=0.00005,
    betas=(0.5, 0.9)
)

optim_d = Adam(
    discriminator.parameters(),
    lr=0.00005,
    betas=(0.5, 0.9)
)


dataset = SR_Dataset()
dataloader = DataLoader(dataset, batch_size=128, shuffle=True)


# Entraînement
num_epochs = 205

for epoch in range(num_epochs):
    for real_samples in dataloader:
        real_samples = real_samples.to(device)

        # Génération des échantillons
        batch_size = real_samples.size(0)

        noise = torch.randn(batch_size, 2).to(device)
        fake_samples = generator(noise)

        # Entraînement du discriminateur (Critic)
        optim_d.zero_grad()

        output_real = discriminator(real_samples)
        output_fake = discriminator(fake_samples.detach())

        loss_d = output_fake.mean() - output_real.mean()

        loss_d.backward()
        optim_d.step()

        # Clipping des poids du Critic
        for parameter in discriminator.parameters():
            parameter.data.clamp_(-0.01, 0.01)

        # Entraînement du générateur
        optim_g.zero_grad()

        noise = torch.randn(batch_size, 2).to(device)
        fake_samples = generator(noise)

        output = discriminator(fake_samples)

        loss_g = -output.mean()

        loss_g.backward()
        optim_g.step()

    print(f"Epoch: {epoch} Loss D.: {loss_d.item():.4f}")
    print(f"Epoch: {epoch} Loss G.: {loss_g.item():.4f}")


# Validation
generator.eval()

noise_samples = torch.randn(10000, 2).to(device)

with torch.no_grad():
    generated_samples = generator(noise_samples)


# Visualisation
generated_samples = generated_samples.cpu().detach().numpy()

plt.scatter(
    generated_samples[:, 0],
    generated_samples[:, 1],
    color='r'
)
plt.title('Generated Samples for Validation')
plt.show()

plt.hist2d(
    generated_samples[:, 0],
    generated_samples[:, 1],
    bins=100
)
plt.title('Histogram of Generated Samples')
plt.show()
