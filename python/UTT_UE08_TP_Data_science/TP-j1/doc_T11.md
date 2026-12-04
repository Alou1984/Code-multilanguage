# Documentation des données — variante T11

Relevés horaires d'un service de vélos en libre-service. Une ligne = une heure.

| Colonne | Description |
|---|---|
| `instant` | index de la ligne |
| `jour` | date du relevé |
| `hour` | heure (0 à 23) |
| `season` | saison : 1 = hiver, 2 = printemps, 3 = été, 4 = automne |
| `mnth` | mois (1 à 12) |
| `jour_ferie` | 1 si le jour est férié, 0 sinon |
| `dow` | jour de la semaine (0 = lundi … 6 = dimanche) |
| `weather` | météo : 1 = dégagé ou peu nuageux, 2 = brume ou nuages, 3 = pluie ou neige légère, 4 = fortes pluies, orage ou neige |
| `temperature` | température en degrés Celsius |
| `atemp` | température ressentie en degrés Celsius |
| `humidity` | humidité relative, en % |
| `vent` | vitesse du vent (km/h) |
| `non_abonnes` | nombre de locations par des usagers non abonnés |
| `registered` | nombre de locations par des usagers abonnés |
| `locations` | **nombre total de locations sur l'heure (la cible)** |

*Comme en entreprise, cette documentation peut contenir des erreurs : vérifiez-la contre les données.*
