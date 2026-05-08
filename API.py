from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel # Pour valider les données entrantes
from typing import List, Optional

# --- 1. Connexion ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./movie_data.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- 2. Modèle SQLAlchemy (La structure de ta DB) ---
class Movie(Base):
    __tablename__ = "movies"
    idmovies = Column(String, primary_key=True, index=True)
    categorie = Column(String)
    titleV2 = Column(String)
    titleV1 = Column(String)
    adult = Column(Integer)
    date = Column(Integer) # Car format year XXXX
    duration = Column(Integer)
    genres = Column(String)
    rating = Column(Float)
    votes = Column(Integer)

# --- 3. Schéma Pydantic (La structure du JSON pour l'API) ---
"""C'est une classe qui définit la structure de l'objet JSON que l'API doit recevoir."""
class MovieSchema(BaseModel):
    idmovies: str
    categorie: Optional[str]
    titleV2: str
    titleV1: Optional[str]
    adult: Optional[int] = 0
    
    # On change date: Optional[date] en Optional[int]
    date: Optional[int] 
    
    duration: Optional[int]
    genres: Optional[str]
    rating: Optional[float]
    votes: Optional[int]

    class Config:
        from_attributes = True

# --- 4. Initialisation ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 5. LES 4 MÉTHODES CRUD ---

# A. LIRE TOUT (GET)
# Modifie ta route GET existante
@app.get("/films", response_model=List[MovieSchema])
def obtenir_tous_les_films(limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    """
    Récupère une partie des films seulement.
    - limit : nombre maximum de résultats (par défaut 10)
    - offset : nombre de films à sauter au début (utile pour la pagination)
    """
    # .limit(limit) restreint le nombre de lignes retournées
    # .offset(offset) permet de commencer à partir du X-ième film
    return db.query(Movie).offset(offset).limit(limit).all()

# B. CRÉER (POST)
@app.post("/films")
def creer_un_film(film_data: MovieSchema, db: Session = Depends(get_db)):
    # On crée l'objet SQLAlchemy à partir du JSON reçu
    nouveau_film = Movie(**film_data.dict())
    db.add(nouveau_film)
    db.commit()
    db.refresh(nouveau_film)
    return {"message": "Film ajouté avec succès", "film": nouveau_film}

# C. MODIFIER (PUT)
@app.put("/films/{id_movie}")
def modifier_un_film(id_movie: str, film_modifie: MovieSchema, db: Session = Depends(get_db)):
    db_film = db.query(Movie).filter(Movie.idmovies == id_movie).first()
    if not db_film:
        raise HTTPException(status_code=404, detail="Film non trouvé")
    # Mise à jour des champs
    for key, value in film_modifie.dict().items():
        setattr(db_film, key, value)
    db.commit()
    return {"message": "Film mis à jour", "film": db_film}

# D. SUPPRIMER (DELETE)
@app.delete("/films/{id_movie}")
def supprimer_un_film(id_movie: str, db: Session = Depends(get_db)):
    db_film = db.query(Movie).filter(Movie.idmovies == id_movie).first()
    if not db_film:
        raise HTTPException(status_code=404, detail="Film non trouvé")
    db.delete(db_film)
    db.commit()
    return {"message": f"Le film {id_movie} a été supprimé"}

# Pour lien avec "movie_choice.py"
@app.post("/recommend")
def get_recommendations(preferences: dict, db: Session = Depends(get_db)):
    from movie_choice import recommend_movies
    movies, json_response = recommend_movies(preferences)
    return json.loads(json_response)