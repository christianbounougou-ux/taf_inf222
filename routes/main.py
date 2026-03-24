from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import article_routes
from database import engine, Base

# --- 1. CRÉATION AUTOMATIQUE DES TABLES ---
# Cette commande lit vos modèles et crée le fichier 'blog.db' avec la table 'articles'
# si elle n'existe pas encore.
Base.metadata.create_all(bind=engine)

# --- 2. INITIALISATION DE L'API ---
app = FastAPI(
    title="Blog API - INF222",
    description="Backend développé pour le TAF 1 : Utilisation de CleeRoute",
    version="1.0.0"
)

# --- 3. CONFIGURATION DES CORS (OBLIGATOIRE) ---
# Indispensable pour que votre interface HTML (le Front) puisse 
# communiquer avec cette API sans blocage de sécurité.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Autorise toutes les sources pour le TP
    allow_credentials=True,
    allow_methods=["*"],  # Autorise GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],
)

# --- 4. INCLUSION DES ROUTES ---
# On branche les routes définies dans le dossier 'routes' avec le préfixe /api/articles
app.include_router(
    article_routes.router, 
    prefix="/api/articles", 
    tags=["Articles"]
)

# --- 5. ROUTE DE TEST / ACCUEIL ---
@app.get("/", tags=["Root"])
def read_root():
    """
    Route d'accueil pour vérifier que le serveur fonctionne.
    """
    return {
        "message": "Bienvenue sur l'API Blog INF222",
        "documentation": "/docs",
        "statut": "Opérationnel"
    }

# --- INSTRUCTIONS DE LANCEMENT ---
# Tapez la commande suivante dans votre terminal :
# uvicorn main:app --reload
