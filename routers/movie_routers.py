from fastapi import APIRouter, HTTPException, status
from services import movie_services
from data.models import MovieCreate, MovieResponse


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