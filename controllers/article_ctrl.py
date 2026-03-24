from fastapi import HTTPException
from models.article_model import ArticleCreate, ArticleResponse
from datetime import date

# Base de données fictive en mémoire
fake_db = []
current_id = 1

def create_article(article_data: ArticleCreate):
    global current_id
    
    # Création du nouvel article
    new_article = ArticleResponse(
        id=current_id,
        titre=article_data.titre,
        contenu=article_data.contenu,
        auteur=article_data.auteur,
        categorie=article_data.categorie,
        tags=article_data.tags,
        date=date.today()
    )
    
    fake_db.append(new_article)
    current_id += 1
    
    return new_article

def get_all_articles():
    return fake_db
