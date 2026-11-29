from sqlalchemy import Column,String,Integer,ForeignKey,UniqueConstraint

from app.database import Base

class WatchList(Base):
    __tablename__="watchlist"

    id = Column(Integer,primary_key=True,index=True)

    user_id = Column(Integer,ForeignKey("users.id"),nullable=False)
    movie_id = Column(Integer,ForeignKey("movies.id"),nullable=False)

    __table_args__ = (
        UniqueConstraint("user_id","movie_id"),
    ) 

