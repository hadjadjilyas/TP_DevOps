# TP_2 - Exemple MVC Python

Projet minimal montrant le pattern MVC en Python, avec tests `pytest` et CI GitHub Actions.

Instructions rapides:

- Créer et activer un environnement virtuel, installer les dépendances et lancer les tests:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1   # PowerShell
pip install -r requirements.txt
pytest -q
```

- Lancer l'application:

```powershell
python -m app.app
```

- CI: une workflow GitHub Actions est présente dans `.github/workflows/ci-python.yml` qui exécute `pytest`.

Pour mettre sur Git et activer la CI:

```powershell
git init
git add .
git commit -m "Initial project (Python)"
# Créez un repository GitHub puis:
git remote add origin <URL_DU_REMOTE>
git branch -M main
git push -u origin main
```
