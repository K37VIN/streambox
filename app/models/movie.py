from sqlalchemy import Column,String,Integer,Boolean,Text,Float
from app.database import Base


class Movie(Base):
    __tablename__="movies"

    id=Column(Integer,primary_key=True,index=True)

    title=Column(String(150),nullable=False,index=True)

    description=Column(Text,nullable=False)

    genre=Column(String(50),nullable=False)

    release_year=Column(Integer,nullable=False)

    duration=Column(Integer,nullable=False)

    poster_url=Column(String(250),nullable=False)

    video_url=Column(String(250),nullable=False)

    rating=Column(Float,default=0.0)
    
    is_available=Column(Boolean,default=True)


