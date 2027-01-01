from fastapi import APIRouter, HTTPException, status
from services import movie_services
from data.models import MovieCreate, MovieResponse, MovieUpdate
from typing import Literal


movie_router = APIRouter(prefix='/movies', tags=['Movies'])



#get movie by id
@movie_router.get('/{movie_id}', response_model= MovieResponse)
def get_movie_by_id(movie_id: int):
    movie = movie_services.get_movie_by_id(movie_id)

    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Movie with ID {movie_id} was not found!')

    return movie


#add a movie
@movie_router.post('', response_model=MovieResponse, status_code=status.HTTP_201_CREATED)
def add_movie(movie: MovieCreate):
    new_movie = movie_services.add_movie(movie)

    return new_movie


#get all movies
@movie_router.get('', response_model=list[MovieResponse])
def get_all_movies(
        search: str | None = None,
        sort: Literal["asc", "desc"]="desc"
):
    all_movies = movie_services.get_all_movies(search, sort)

    return all_movies


@movie_router.patch('/{movie_id}', response_model=MovieResponse)
def update_movie(movie_id: int, movie_update: MovieUpdate):
    movie = movie_services.update_movie(movie_id, movie_update)

    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Movie with ID {movie_id} was not found!')

    return movie


@movie_router.delete('/{movie_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: int):
    movie = movie_services.delete_movie(movie_id)

    if movie is False:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Movie with ID {movie_id} was not found!')
