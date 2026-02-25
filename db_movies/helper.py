from sqlalchemy.orm import Session
from Movies.db_movies.Models.movies import MoviesDbModels


class DBHelper:
    def __init__(self,db_session: Session):
        self.db_session = db_session


    def db_helper_movies_get(self, movies_id):
        return self.db_session.query(MoviesDbModels).filter(MoviesDbModels.id == movies_id).first()

    def delete_movies(self, movies_id):
        movie = self.db_session.query(MoviesDbModels).filter(MoviesDbModels.id == movies_id).first()
        if movie:
            self.db_session.delete(movie)
            self.db_session.commit()


