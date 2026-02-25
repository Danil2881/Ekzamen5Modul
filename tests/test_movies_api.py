import pytest
import allure
from Movies.Pydantick.model_pydantick import Movies
from Movies.tests.conftest import db_helper


class TestMovies:

    @pytest.mark.api
    def test_receiving_movies_filters(self,api_manager,):
            with allure.step("Получение фильмов с фильтрами"):
                responce = api_manager.movies_api.receiving_movies(params = {"minPrice" :300})
                responce_json = responce.json()
            with allure.step("Проверка полученных данных фильма"):
                assert "id" in responce_json["movies"][0], "ID отсутствует"
                assert "name" in responce_json["movies"][0], "Название фильма отсутствует"
            movies = responce_json["movies"]
            with allure.step("Сравнение ожидаемых результатов и полученных"):
                for id_movie in movies:
                    if id_movie["price"] < 300:
                        raise Exception ("Фильтр на минимальный прайс не работает")
                    else:
                        pass



    @pytest.mark.api
    def test_getting_movies(self,api_manager,):
        with allure.step("Получение фильмов"):
            responce = api_manager.movies_api.receiving_movies()
            responce_json = responce.json()
        with allure.step("Проверка полученных данных фильма"):
            assert "id" in responce_json["movies"][0], "ID отсутствует"
            assert "name" in responce_json["movies"][0], "Название фильма отсутствует"


    @pytest.mark.smoke
    def test_created_movies(self,api_manager, json_create_movie,get_movie_id, db_helper):
        with allure.step("Получение json созданного фильма в фикстуре"):
            responce = api_manager.movies_api.get_movie(get_movie_id)
            responce_json = responce.json()
        with allure.step("Проверка данных созданного фильма "):
            pydantic = Movies(**responce_json)
            assert db_helper.db_helper_movies_get(get_movie_id) is not None
            assert responce_json["name"] == json_create_movie["name"], "Имя не совпадает"
            assert responce_json["price"] == json_create_movie["price"], "price не совпадает"
            assert responce_json["description"] == json_create_movie["description"], "description не совпадает"
            assert responce_json["location"] == json_create_movie["location"], "location не свопадает"
            assert responce_json["published"] == json_create_movie["published"], "published не свопадает"
            assert responce_json["genreId"] == json_create_movie["genreId"], "genreId не совпадает"



    @pytest.mark.api
    def test_receiving_created_movies(self,api_manager,get_movie_id):
        with allure.step("Поучение созданного фильма"):
            responce = api_manager.movies_api.get_movie(get_movie_id)
            responce_json = responce.json()
        with allure.step("Валидация данных через Pydantic"):
            pydantic = Movies(**responce_json)



    @pytest.mark.smoke
    def test_delete_movies(self,api_manager,movie_id_without_delete,db_helper):
        with allure.step("Отправка запроса на удаление фильма"):
            responce = api_manager.movies_api.delete_movies(movie_id_without_delete)
            responce_json = responce.json()
        with allure.step("Проверка что удалённый фильм больше не существует"):
            assert db_helper.db_helper_movies_get(movie_id_without_delete) is None


    @pytest.mark.regression
    def test_update_movies(self,api_manager,json_create_movie,get_movie_id):
        with allure.step("Отправка запроса на обновление фильма"):
            responce = api_manager.movies_api.update_movies(get_movie_id, json_create_movie)
            responce_json = responce.json()
        with allure.step("Проверка что данные обновлены"):
            model_pydantic = Movies(**responce_json)
            assert responce_json["description"] == json_create_movie["description"], "description не совпадает"
            assert responce_json["location"] == json_create_movie["location"], "location не свопадает"
            assert responce_json["published"] == json_create_movie["published"], "published не свопадает"
            assert responce_json["genreId"] == json_create_movie["genreId"], "genreId не совпадает"

