from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
import schemas
from controllers import article_ctrl

router = APIRouter()

# Dépendance pour obtenir la session de base de données
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ENDPOINT: Créer un article (POST)
@router.post("/", response_model=schemas.ArticleResponse, status_code=status.HTTP_201_CREATED)
def create(article: schemas.ArticleCreate, db: Session = Depends(get_db)):
    # Validation : titre non vide et auteur obligatoire (géré par Pydantic via schemas)
    return article_ctrl.create_article(db=db, article=article)

# ENDPOINT: Lire tous les articles (GET)
@router.get("/", response_model=list[schemas.ArticleResponse])
def read_all(db: Session = Depends(get_db)):
    return article_ctrl.get_articles(db)

# ENDPOINT: Rechercher des articles (GET /search)
@router.get("/search", response_model=list[schemas.ArticleResponse])
def search(query: str, db: Session = Depends(get_db)):
    return article_ctrl.search_articles(db, query)

# ENDPOINT: Récupérer un article spécifique (GET /id)
@router.get("/{id}", response_model=schemas.ArticleResponse)
def read_one(id: int, db: Session = Depends(get_db)):
    db_article = article_ctrl.get_article_by_id(db, id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return db_article

# ENDPOINT: Modifier un article (PUT)
@router.put("/{id}", response_model=schemas.ArticleResponse)
def update(id: int, article: schemas.ArticleCreate, db: Session = Depends(get_db)):
    db_article = article_ctrl.update_article(db, id, article)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Impossible de modifier : article inexistant")
    return db_article
