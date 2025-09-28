# Metalcortes Backend (FastAPI)

## Run local
1) Create .env from .env.example
2) Install deps: `pip install -r requirements.txt`
3) Start: `uvicorn app.main:app --reload`

## Endpoints
- POST /auth/login
- POST /auth/google
- POST /auth/register
- GET  /users/me
- GET  /users (admin)
- GET  /materials
- POST /materials (admin)
- POST /materials/{material_id}/thickness (admin)
- POST /figures/upload (DXF)
- GET  /figures/my
- POST /figures/quote
