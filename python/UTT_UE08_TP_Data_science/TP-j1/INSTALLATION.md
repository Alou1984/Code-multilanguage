# Préparer son ordinateur pour le TP

Le TP se fait **sur votre ordinateur, en salle, l'après-midi**, sous Windows, macOS ou Linux. Ce guide vous est envoyé le matin du cours :
- **si vous le pouvez, à la pause déjeuner**, faites les étapes 1 à 3 (l'installation tourne seule quelques minutes) : ce sera du temps gagné sur le TP ;
- sinon, **en début d'après-midi**, en salle, après la présentation du TP.

Ce dont vous avez besoin : Python **3.11, 3.12 ou 3.13**, les bibliothèques de `requirements.txt` et JupyterLab.

---

## Étape 1 — Avoir Python 3.11 ou plus

Ouvrez un terminal (Windows : « Invite de commandes » ou « Anaconda Prompt » ; Mac : « Terminal ») et tapez :

```
python --version
```
(Mac et Linux : `python3 --version`.)

- **3.11, 3.12 ou 3.13** : passez à l'étape 2.
- **Autre version** (plus ancienne, **ou plus récente : 3.14, 3.15**), ou « commande introuvable » : installez **Miniforge** (gratuit, sans compte, sans droits administrateur), https://conda-forge.org/download/. Puis ouvrez un terminal où `conda` fonctionne :
  - **Windows** : « Miniforge Prompt », dans le menu Démarrer ;
  - **Mac et Linux** : le Terminal habituel, **fermé puis rouvert** après l'installation. Le début de la ligne doit afficher `(base)`. Sinon, l'installateur n'a pas activé conda : lancez `~/miniforge3/bin/conda init`, puis fermez et rouvrez le Terminal.

  Ensuite :
  ```
  conda create -n tp-ds python=3.12 -y
  conda activate tp-ds
  ```
  (À refaire l'après-midi : `conda activate tp-ds` avant de lancer JupyterLab.)

## Étape 2 — Créer un environnement et installer les bibliothèques

Placez-vous dans le dossier qui contient `requirements.txt`, puis :

**Si vous utilisez conda / Miniforge** (environnement `tp-ds` activé) :
```
pip install -r requirements.txt
```

**Sinon, avec Python installé depuis python.org** :

*Mac / Linux*
```
python3 -m venv .venv-tp
source .venv-tp/bin/activate
pip install -r requirements.txt
```
*Windows*
```
python -m venv .venv-tp
.venv-tp\Scripts\activate
pip install -r requirements.txt
```
Si PowerShell répond « l'exécution de scripts est désactivée sur ce système » au moment d'activer l'environnement, tapez une fois :
```
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
(répondez « O » si une confirmation est demandée ; pas besoin de droits administrateur), puis relancez `.venv-tp\Scripts\activate`. Autre solution : utilisez l'« Invite de commandes » (`cmd`) au lieu de PowerShell.

## Étape 3 — Vérifier

Toujours dans le même terminal (environnement activé) :
```
python verifier_installation.py
```
Le message final doit être **« TOUT EST PRÊT »**. Sinon, le script indique quoi corriger.

## Étape 4 — Tester JupyterLab

```
jupyter lab
```
Une page s'ouvre dans le navigateur. Créez un notebook avec le noyau **« Python 3 (ipykernel) »**. Si d'autres noyaux apparaissent (Anaconda, autres projets), ignorez-les : lancé depuis le terminal où l'environnement est activé, « Python 3 (ipykernel) » est celui de l'environnement du TP. Vérifiez-le dans une cellule (Maj + Entrée pour exécuter) :
```
import sys, pandas
print(sys.executable, pandas.__version__)
```
Le chemin affiché doit contenir `tp-ds` ou `.venv-tp`, et pandas doit être en version 2.3.3. Sinon : **Kernel → Change Kernel…**, ou fermez JupyterLab et relancez-le depuis le terminal où l'environnement est activé.

Enfin, exportez le notebook en HTML : **File → Save and Export Notebook As → HTML**. C'est le format de rendu du TP.

---

### L'après-midi, pour le TP
- Votre ordinateur **chargé**, et son chargeur.
- Activez l'environnement (`conda activate tp-ds`, ou `source .venv-tp/bin/activate` sur Mac et Linux, ou `.venv-tp\Scripts\activate` sous Windows), puis `jupyter lab`.
- L'énoncé et vos données vous seront envoyés **par mail** en début d'après-midi : enregistrez les 3 fichiers **dans le même dossier**, puis lancez `jupyter lab` depuis ce dossier.
- Les règles du TP (LLM compris) seront présentées en début d'après-midi.

En cas de blocage, signalez-le tout de suite : l'heure limite de rendu ne bouge pas.

Le script peut afficher « À SAVOIR (non bloquant) » pour `lightgbm` ou `xgboost` : ces deux bibliothèques sont facultatives (scikit-learn suffit pour le TP), l'indication affichée permet de les réparer si vous y tenez.
