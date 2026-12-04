"""Vérifie que votre environnement est prêt pour le TP.

Lancez :  python verifier_installation.py
Le message final doit être « TOUT EST PRÊT ». Sinon, suivez les indications affichées.
"""
import importlib
import subprocess
import sys
import tempfile
from pathlib import Path

try:   # Windows : une console ou un tube en cp1252 ne sait pas afficher ✔ et ⚠
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except AttributeError:
    pass

ATTENDU = {"pandas": "2.3", "numpy": "2.3", "sklearn": "1.7", "matplotlib": "3.10", "seaborn": "0.13",
           "jupyterlab": "4.4", "nbconvert": "7.16", "shap": "0.48"}
# Facultatifs : utiles pour aller plus loin, mais HistGradientBoosting de scikit-learn suffit pour le TP
FACULTATIF = {"lightgbm": "4.6", "xgboost": "3.2"}
problemes, avertissements = [], []

print(f"Python {sys.version.split()[0]} ({sys.executable})")
if not (3, 11) <= sys.version_info[:2] <= (3, 13):
    problemes.append("Python 3.11, 3.12 ou 3.13 est nécessaire (voir INSTALLATION.md, étape 1 : Miniforge).")

for mod, version in ATTENDU.items():
    try:
        m = importlib.import_module(mod)
        v = getattr(m, "__version__", "?")
        ok = v.startswith(version)
        print(f"  {'✔' if ok else '⚠'} {mod:<11} {v}" + ("" if ok else f"   (attendu {version}.x)"))
        if not ok:
            problemes.append(f"{mod} {v} au lieu de {version}.x : relancez l'installation des requirements.")
    except ImportError:
        print(f"  ✘ {mod:<11} absent")
        problemes.append(f"{mod} n'est pas installé : pip install -r requirements.txt")

for mod, version in FACULTATIF.items():
    try:
        m = importlib.import_module(mod)
        print(f"  ✔ {mod:<11} {m.__version__}   (facultatif)")
    except Exception as e:  # noqa: BLE001  (ImportError, ou OSError si OpenMP manque)
        print(f"  ⚠ {mod:<11} indisponible   (facultatif)")
        if sys.platform == "darwin":
            conseil = "sur Mac, il faut OpenMP : « brew install libomp » (si Homebrew est installé)"
        elif sys.platform == "win32":
            conseil = ("sur Windows, il faut le « Microsoft Visual C++ Redistributable » : "
                       "https://aka.ms/vs/17/release/vc_redist.x64.exe")
        else:
            conseil = "sous Linux, il faut la bibliothèque OpenMP (paquet libgomp1 ou équivalent)"
        avertissements.append(f"{mod} ne se charge pas ({type(e).__name__}) : {conseil}. "
                              "Ce n'est pas bloquant : HistGradientBoosting de scikit-learn suffit pour le TP.")

# petit entraînement de bout en bout
try:
    import numpy as np
    import pandas as pd
    from sklearn.ensemble import HistGradientBoostingRegressor
    rng = np.random.default_rng(0)
    X = pd.DataFrame({"x": rng.normal(size=500)})
    y = 3 * X.x + rng.normal(size=500)
    HistGradientBoostingRegressor(max_iter=20).fit(X, y)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.plot([0, 1], [0, 1])
    plt.savefig(Path(tempfile.gettempdir()) / "test_tp.png")
    print("  ✔ entraînement d'un modèle et graphique : OK")
except Exception as e:  # noqa: BLE001
    problemes.append(f"Échec du test de modélisation : {e}")

# export HTML d'un notebook (le format de rendu)
try:
    import nbformat
    nb = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell("print('bonjour')")])
    d = Path(tempfile.mkdtemp())
    nbformat.write(nb, d / "test.ipynb")
    r = subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "html", "--execute", str(d / "test.ipynb")],
                       capture_output=True, text=True, timeout=120)
    if (d / "test.html").exists():
        print("  ✔ exécution d'un notebook et export HTML : OK")
    else:
        problemes.append("L'export HTML a échoué : " + (r.stderr.strip().splitlines() or ["?"])[-1])
except Exception as e:  # noqa: BLE001
    problemes.append(f"Test d'export HTML impossible : {e}")

print()
if avertissements:
    print("À SAVOIR (non bloquant) :")
    for a in avertissements:
        print("  -", a)
    print()
if problemes:
    print("À CORRIGER :")
    for p in problemes:
        print("  -", p)
    sys.exit(1)
print("TOUT EST PRÊT. Gardez votre ordinateur chargé (et son chargeur) pour le TP de l'après-midi.")
