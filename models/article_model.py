from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

# Schéma pour la création (titre non vide, auteur obligatoire )
class ArticleCreate(BaseModel):
    titre: str = Field(..., min_length=1, description="Le titre ne peut pas être vide")
    contenu: str
    auteur: str = Field(..., min_length=1)
    categorie: str
    tags: List[str]

# Schéma pour l'affichage (avec un ID et la date générée)
class ArticleResponse(ArticleCreate):
    id: int
    date: date
