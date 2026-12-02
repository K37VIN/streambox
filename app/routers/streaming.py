from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_db, get_current_user
from app.models import Movie, User

from datetime import datetime, timezone
from app.models import Subscription


router = APIRouter(prefix="/streaming",tags=["Streaming"])

@router.post("/{movie_id}")
def stream_movie(movie_id:int,db:Session=Depends(get_db),current_user:User = Depends(get_current_user)):
    subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status == "active",
        Subscription.end_date > datetime.now(timezone.utc)
        ).order_by(Subscription.end_date.desc()).first()

    if not subscription:
        raise HTTPException(status_code=403,detail="An active subscription is required")

    movie = db.query(Movie).filter(Movie.id == movie_id,Movie.is_active == True).first()

    if not movie:
        raise HTTPException(status_code=404,detail = "Movie not found")

    return {
        "movie_id": movie.id,
        "title": movie.title,
        "video_url": movie.video_url,
        "message": "Streaming access granted"
    }

    