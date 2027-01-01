from data.models import MovieCreate, MovieResponse
from data.database import read_query, insert_query, update_query
from typing import Literal




def get_movie_by_id(movie_id: int):
    movie = read_query('''
    SELECT movie_id, title, director, release_year, rating 
    FROM `movies`
    WHERE movie_id = ?
    ''', (movie_id,))

    return next((MovieResponse.from_query_result(*row) for row in movie), None)



def add_movie(movie: MovieCreate):
    new_movie_id = insert_query('''
    INSERT INTO `movies` (title, release_year, director)
    VALUES (?, ?, ?)
    ''', (movie.title, movie.release_year, movie.director))

    return get_movie_by_id(new_movie_id)



def get_all_movies(
        search: str | None = None,
        sort: Literal["asc", "desc"]="desc"
):

    where = []
    parameters = []

    if search.strip():
        where.append('title LIKE ?')
        parameters.append(f'%{search.strip()}%')

    where_sql = ('WHERE ' + ' AND '.join(where)) if where else ''


    all_movies = read_query(f'''
    SELECT 
        movie_id, 
        title, 
        director, 
        release_year, 
        rating
    FROM movies
    {where_sql}
    ORDER BY 
        CASE WHEN rating IS NULL THEN 1 ELSE 0 END ASC,
        rating {sort},
        movie_id asc
    ''', tuple(parameters))

    return [MovieResponse.from_query_result(*row) for row in all_movies]