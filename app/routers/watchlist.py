from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_db,get_current_user
from app.models import WatchList,User,Movie
from app.schemas.watchlist import WatchlistResponse



router = APIRouter(prefix="/watchlist",tags=["Watchlist"])


@router.post("/{movie_id}")
def add_to_watchlist(movie_id:int,db:Session = Depends(get_db),current_user:User = Depends(get_current_user)):
     movie = db.query(Movie).filter(Movie.id == movie_id).first()

     if not movie:
          raise HTTPException(status_code=404,detail="Movie is not found")

     existing = db.query(WatchList).filter(WatchList.user_id == current_user.id,WatchList.movie_id == movie_id).first()


     if existing:
          raise HTTPException(status_code=400,detail="Movie already in the watchlist.")

     item = WatchList(
           user_id = current_user.id,
           movie_id = movie_id
    )

     db.add(item)
     db.commit()
     db.refresh(item)

     return {"message":"Movie added successfully!"}



@router.get("/",response_model=list[WatchlistResponse])
def get_watchlist(current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):
    items = db.query(WatchList).filter(WatchList.user_id == current_user.id).all()

    result = []
    for item in items:
        result.append({
             "id":item.id,
             "movie":item.movie
        }) 


    return result


@router.delete("/{movie_id}")
def remove_from_watchlist(
    movie_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    item = db.query(WatchList).filter(
        WatchList.user_id == current_user.id,
        WatchList.movie_id == movie_id
    ).first()

    if not item:
        raise HTTPException(
            status_code=404,
            detail="Movie not found in watchlist"
        )

    db.delete(item)
    db.commit()

    return {"message": "Movie removed from watchlist"}