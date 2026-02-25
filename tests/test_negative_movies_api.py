import pytest

from Movies.fixture import json_create_movie
import requests
from Movies.api.moviesApi import MoviesApi
from Movies.constants import BASE_URL

class TestNegativeMovie:

    @pytest.mark.smoke
    def test_negative_created_movies(self,json_create_movie):
        """Отсутствие Авторизации"""
        session = requests.Session()
        api = MoviesApi(session,BASE_URL)
        responce = api.created_movies (json_create_movie, expected_status= (401,))


    @pytest.mark.smoke
    @pytest.mark.parametrize("name,price", [("movies1",250), ("movies2", 400), ("movies3", 600)])
    def test_negative_created_data(self,api_manager, name, price):
        responce = api_manager.movies_api.created_movies(data = {"name" : name, "price" : price}, expected_status=(400,))
        responce_json = responce.json()
        print(responce_json)


    @pytest.mark.smoke
    def test_negative_get_non_existent_movie(self,getting_remote_id,api_manager):
        responce = api_manager.movies_api.get_movie(getting_remote_id, expected_status=(404,))


    @pytest.mark.smoke
    def test_negative_delete_non_existent_movie(self,getting_remote_id,api_manager):
        responce = api_manager.movies_api.delete_movies(getting_remote_id, expected_status=(404,))


    @pytest.mark.regression
    def test_negative_created_an_existing_movie(self,movie_id_without_delete,json_create_movie,api_manager):
        get_movie = api_manager.movies_api.get_movie(movie_id_without_delete)
        json_movie = get_movie.json()
        responce = api_manager.movies_api.negative_created_movies(json_movie, expected_status= (409,))

