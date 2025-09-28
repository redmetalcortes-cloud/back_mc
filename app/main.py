from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import health, auth, users, materials, figures, quotes

app = FastAPI()

origins = [
    "http://localhost:5173",   # frontend local (Vite)
    "http://127.0.0.1:5173",
    "https://tusitio.vercel.app"  # en producción (Vercel)
]

# Permitir llamadas desde tu frontend (localhost:5173 y vercel.app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # en prod mejor lista explícita
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Todas las rutas estarán bajo /api
app.include_router(health.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(materials.router, prefix="/api")
app.include_router(figures.router, prefix="/api")
app.include_router(quotes.router, prefix="/api")
