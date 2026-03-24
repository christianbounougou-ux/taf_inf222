from sqlalchemy.orm import Session
from sqlalchemy import or_
from models.article_model import ArticleDB
import schemas

# 1. RÉCUPÉRER TOUS LES ARTICLES
def get_articles(db: Session):
    return db.query(ArticleDB).all()

# 2. RÉCUPÉRER UN ARTICLE PAR SON ID (pour GET /id et validation)
def get_article_by_id(db: Session, article_id: int):
    return db.query(ArticleDB).filter(ArticleDB.id == article_id).first()

# 3. CRÉER UN ARTICLE
def create_article(db: Session, article: schemas.ArticleCreate):
    db_article = ArticleDB(
        titre=article.titre,
        contenu=article.contenu,
        auteur=article.auteur,
        categorie=article.categorie,
        tags=",".join(article.tags) # Convertit la liste ['tag1', 'tag2'] en chaîne "tag1,tag2"
    )
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

# 4. MODIFIER UN ARTICLE (PUT)
def update_article(db: Session, article_id: int, updated_data: schemas.ArticleCreate):
    db_article = db.query(ArticleDB).filter(ArticleDB.id == article_id).first()
    if db_article:
        db_article.titre = updated_data.titre
        db_article.contenu = updated_data.contenu
        db_article.auteur = updated_data.auteur
        db_article.categorie = updated_data.categorie
        db_article.tags = ",".join(updated_data.tags)
        db.commit()
        db.refresh(db_article)
    return db_article

# 5. RECHERCHER DES ARTICLES (Search)
def search_articles(db: Session, query: str):
    # Recherche le texte dans le titre OU le contenu
    return db.query(ArticleDB).filter(
        or_(
            ArticleDB.titre.contains(query),
            ArticleDB.contenu.contains(query)
        )
    ).all()
