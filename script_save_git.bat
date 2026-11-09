#!/usr/bin/env bash

set -e

# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_DIR="/c/Users/SECK TOURE/Documents/Code-multilanguage"
REMOTE="https://github.com/Alou1984/Code-multilanguage.git"
BRANCH="main"
COMMIT_MESSAGE="Mise à jour du projet Code-multilanguage"

# ============================================================
# 1. Aller dans le projet
# ============================================================

echo "=========================================="
echo "  Synchronisation avec GitHub"
echo "=========================================="

cd "$PROJECT_DIR"

echo ""
echo "Projet :"
pwd

# ============================================================
# 2. Vérifier Git
# ============================================================

if [ ! -d ".git" ]; then
    echo "ERREUR : ce dossier n'est pas un dépôt Git."
    exit 1
fi

echo ""
echo "OK : dépôt Git détecté."

# ============================================================
# 3. Vérifier le remote
# ============================================================

git remote set-url origin "$REMOTE"

echo ""
echo "Remote GitHub :"
git remote -v

# ============================================================
# 4. Vérifier la branche
# ============================================================

git checkout "$BRANCH"

echo ""
echo "Branche actuelle :"
git branch --show-current

# ============================================================
# 5. Vérifier les dossiers .github
# ============================================================

echo ""
echo "Recherche des dossiers .github..."

GITHUB_COUNT=$(find . -type d -name ".github" | wc -l)

if [ "$GITHUB_COUNT" -ne 1 ]; then
    echo ""
    echo "ATTENTION : $GITHUB_COUNT dossier(s) .github trouvé(s)."
    echo ""
    find . -type d -name ".github"
    echo ""
    echo "Le script s'arrête pour éviter une mauvaise organisation."
    exit 1
fi

echo "OK : un seul dossier .github trouvé :"
find . -type d -name ".github"

# ============================================================
# 6. Vérifier le workflow
# ============================================================

WORKFLOW=".github/workflows/agent_professionnalisation_IA_data.yml"

if [ -f "$WORKFLOW" ]; then
    echo ""
    echo "OK : workflow trouvé :"
    echo "$WORKFLOW"
else
    echo ""
    echo "ATTENTION : workflow non trouvé :"
    echo "$WORKFLOW"
fi

# ============================================================
# 7. Ajouter les environnements virtuels au .gitignore
# ============================================================

echo ""
echo "Vérification du .gitignore..."

touch .gitignore

for ITEM in ".venv/" ".venv-1/" ".venv-2/" "__pycache__/" "*.pyc" ".env"; do
    if ! grep -Fxq "$ITEM" .gitignore; then
        echo "$ITEM" >> .gitignore
        echo "Ajouté au .gitignore : $ITEM"
    fi
done

# ============================================================
# 8. Vérifier les fichiers sensibles
# ============================================================

echo ""
echo "Recherche de fichiers sensibles..."

SENSITIVE_FILES=$(find . \
    -type f \
    \( -name ".env" \
       -o -name "*.pem" \
       -o -name "*.key" \
       -o -name "*credentials*" \
       -o -name "*secret*" \
    \) \
    -not -path "./.git/*" \
    -not -path "./.venv/*" \
    -not -path "./.venv-1/*" \
    -not -path "./.venv-2/*" \
    2>/dev/null || true)

if [ -n "$SENSITIVE_FILES" ]; then
    echo ""
    echo "ATTENTION : fichiers potentiellement sensibles trouvés :"
    echo "$SENSITIVE_FILES"
    echo ""
    echo "Vérifiez-les avant de continuer."
    exit 1
fi

echo "OK : aucun fichier sensible détecté."

# ============================================================
# 9. Récupérer les changements GitHub
# ============================================================

echo ""
echo "Récupération des changements depuis GitHub..."

git fetch origin

# ============================================================
# 10. Ajouter tous les fichiers
# ============================================================

echo ""
echo "Ajout des fichiers..."

git add .

# ============================================================
# 11. Afficher ce qui sera envoyé
# ============================================================

echo ""
echo "=========================================="
echo "Fichiers préparés pour le commit"
echo "=========================================="

git status --short

# ============================================================
# 12. Vérifier s'il y a quelque chose à committer
# ============================================================

if git diff --cached --quiet; then
    echo ""
    echo "Aucune nouvelle modification à envoyer."
else

    echo ""
    echo "Création du commit..."

    git commit -m "$COMMIT_MESSAGE"
fi

# ============================================================
# 13. Synchroniser avec GitHub
# ============================================================

echo ""
echo "Synchronisation avec GitHub..."

if ! git merge-base --is-ancestor "origin/$BRANCH" "$BRANCH"; then

    echo ""
    echo "GitHub contient des changements absents du PC."
    echo "Fusion de ces changements..."

    git pull --rebase origin "$BRANCH"
fi

# ============================================================
# 14. Push
# ============================================================

echo ""
echo "Envoi vers GitHub..."

git push -u origin "$BRANCH"

# ============================================================
# 15. Vérification finale
# ============================================================

echo ""
echo "=========================================="
echo "  SYNCHRONISATION TERMINÉE"
echo "=========================================="

echo ""
echo "Dépôt : $REMOTE"
echo "Branche : $BRANCH"

echo ""
echo "État final :"

git status

echo ""
echo "Votre projet est maintenant synchronisé avec GitHub."