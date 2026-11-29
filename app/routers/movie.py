from fastapi import APIRouter,Depends,HTTPException
from app.schemas.movie import MovieCreate,MovieResponse
from app.models.movie import Movie
from app.core.dependencies import get_db
from sqlalchemy.orm import Session



router = APIRouter(prefix="/movie",tags=["Movies"])


@router.post("/",response_model=MovieResponse,status_code=201)
def add_movie(movie:MovieCreate,db:Session = Depends(get_db)):
    new_movie=Movie(**movie.model_dump)

    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)

    return new_movie


@router.get("/",response_model=list[MovieResponse])
def all_movies(db: Session = Depends(get_db)):
    movies = db.query(Movie).filter(Movie.is_available  == True).all()

    return movies


@router.get("/{movie_id}",response_model=MovieResponse)
def get_movie_by_id(movie_id:int,db:Session = Depends(get_db)):

    movie=db.query(Movie).filter(Movie.id == movie_id,Movie.is_available).filter()

    if not movie:
        raise HTTPException(status_code=401,details="Movie not found")

    return movie 

@router.get("/search/{keyword}", response_model=list[MovieResponse])
def search_movies(keyword: str, db: Session = Depends(get_db)):

    movies = db.query(Movie).filter(
        Movie.title.ilike(f"%{keyword}%"),
        Movie.is_available == True
    ).all()

    return movies


