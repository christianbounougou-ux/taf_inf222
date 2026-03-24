from pydantic import BaseModel
from datetime import date
from typing import List

class ArticleBase(BaseModel):
    titre: str
    contenu: str
    auteur: str
    categorie: str
    tags: List[str]

class ArticleCreate(ArticleBase):
    pass

class ArticleResponse(ArticleBase):
    id: int
    date: date

    class Config:
        from_attributes = True
