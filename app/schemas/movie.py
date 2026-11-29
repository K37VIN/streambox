from pydantic import BaseModel,Field


class MovieCreate(BaseModel):
    title: str = Field(min_length=1,max_length=150)
    description: str | None = None
    genre: str
    release_year: int | None = None
    duration: int | None = None
    poster_url: str | None = None
    video_url: str | None = None
    rating: float = 0.0


class MovieResponse(BaseModel):
    id: int
    title: str
    description: str | None
    genre: str
    release_year: int | None
    duration: int | None
    poster_url: str | None 
    video_url: str | None
    rating: float
    is_available: bool

    model_config = {"from_attributes":True}