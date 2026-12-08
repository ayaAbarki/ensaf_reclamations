# ENSA Réclamations — projet DevSecOps

Application de dépôt et de suivi des réclamations (étudiant, agent, administrateur).

- `backend/` : API Flask + MySQL (authentification par session, rôles, CSRF, journal d'audit)
- `frontend/` : interface React (Vite)

## Lancer en local (Windows / PowerShell)

Backend :
```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
$env:MYSQL_PASSWORD = "..."        # mot de passe de reclamations_app
$env:MYSQL_TEST_PASSWORD = "..."   # mot de passe de reclamations_test
python -m pytest -v
flask --app run create-admin       # une seule fois
python run.py
```

Frontend (second terminal) :
```powershell
cd frontend
npm install
npm run dev
```

Ouvrir http://localhost:5173
