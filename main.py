from fastapi import FastAPI
from routes import article_routes
from database import engine, Base

# Création des tables dans la base de données blog.db [cite: 41, 48]
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mon Blog API")

# Inclusion des routes avec le préfixe demandé 
app.include_router(article_routes.router, prefix="/api/articles", tags=["Articles"])

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API de Blog INF222"}
