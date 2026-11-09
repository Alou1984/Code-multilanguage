# Parcours IA — notebooks Jupyter

## Contenu
- `00_canevas_directeur.ipynb` : progression sur 24 semaines, protocole expérimental et fiche Markdown à réutiliser.
- `01_supervise.ipynb` : régression, classification, régularisation, SVM, KNN, arbres, forêts, boosting et validation.
- `02_non_supervise.ipynb` : clustering, PCA/SVD/ICA, visualisation, autoencodeurs et anomalies.
- `03_semi_supervise_et_RL.ipynb` : pseudo-étiquetage, propagation, Q-learning, SARSA, DQN, PPO, SAC, etc.
- `04_deep_learning.ipynb` : MLP, CNN, RNN/LSTM/GRU, attention, Transformers, autoencodeurs, GAN, diffusion et GNN.
- `05_techniques_transversales.ipynb` : prétraitement, évaluation, optimisation, régularisation, explicabilité, transfert et MLOps.

## Démarrage
1. Décompresser l'archive.
2. Ouvrir le dossier dans JupyterLab, VS Code ou Google Colab.
3. Commencer par `00_canevas_directeur.ipynb`.
4. Exécuter ensuite les laboratoires dans l'ordre.

## Environnement
Python 3.10+ recommandé. Les cellules utilisent principalement NumPy, pandas, Matplotlib et scikit-learn. PyTorch, UMAP, XGBoost, LightGBM, CatBoost, SHAP, LIME, Gymnasium et Stable-Baselines3 sont optionnels et signalés dans les notebooks.

## Important
Les exemples sont pédagogiques et reproductibles, mais tous les algorithmes listés dans le panorama ne sont pas implémentés intégralement de zéro. Pour certaines méthodes avancées (FixMatch, ReMixMatch, TRPO, diffusion, fédéré, etc.), les notebooks donnent les principes, les équations ou un squelette et indiquent les bibliothèques ou éléments à compléter. Toujours comparer à une baseline et réserver le jeu de test à l'évaluation finale.
