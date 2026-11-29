from fastapi import FastAPI
from database import engine,Base
from app.routers.auth import router as auth_router
from app.routers.movie import router as movie_router
from app.routers.watchlist import router as watchlist_router


app=FastAPI(description="StreamBox API")

Base.metadata.create_all(bind=engine)

# @app.post("/")
# def home():
#     return {"message":"StreamBox API is running"}


app.include_router(auth_router)
app.include_router(movie_router)
app.include_router(watchlist_router)




# @app.get("/movies")
# def get_movies():
#     return {
#         "id": 1,
#         "name": "Interstellar",
#         "genre": "Science Fiction",
#         "rating": 9.0
#     }