from sqlalchemy import Column, String, Boolean, Integer,Float
from sqlalchemy.orm import declarative_base
from sqlalchemy.dialects.postgresql import TIMESTAMP
from typing import Dict, Any
from Movies.db_movies.db_movies import get_db_session


Base = declarative_base()

class MoviesDbModels(Base):
    __tablename__ = 'movies'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Integer)
    description = Column(String)
    image_url = Column(String)
    location = Column(String)
    published = Column(Boolean)
    rating = Column(Float)
    genre_id = Column(Integer)
    created_at = Column(TIMESTAMP(precision=3))

    def to_dict(self) -> Dict[str,Any]:
        return {
        'id': self.id,
        'name' : self.name,
        "price": self.price,
        "description" : self.description,
        "image_url" : self.image_url,
        "location" : self.location,
        "published" : self.published,
        "rating" : self.rating,
        "genre_id" : self.genre_id,
        "created_at" : self.created_at  }

session = get_db_session()
