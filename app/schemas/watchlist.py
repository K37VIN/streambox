from pydantic import BaseModel
from app.schemas.movie import MovieResponse



class WatchlistResponse(BaseModel):
    id: int
    movie: MovieResponse
