from fastapi import FastAPI
from database import engine,Base
from app.models import User, Movie, Watchlist, Plan, Subscription, Payment
from app.routers.auth import router as auth_router
from app.routers.movie import router as movie_router
from app.routers.watchlist import router as watchlist_router
from app.routers.payment import router as payment_router


app=FastAPI(description="StreamBox API")

Base.metadata.create_all(bind=engine)

# @app.post("/")
# def home():
#     return {"message":"StreamBox API is running"}


app.include_router(auth_router)
app.include_router(movie_router)
app.include_router(watchlist_router)
app.include_router(payment_router)






# @app.get("/movies")
# def get_movies():
#     return {
#         "id": 1,
#         "name": "Interstellar",
#         "genre": "Science Fiction",
#         "rating": 9.0
#     }