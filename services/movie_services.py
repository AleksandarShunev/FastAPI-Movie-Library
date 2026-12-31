from data.models import MovieCreate, MovieResponse
from data.database import read_query, insert_query, update_query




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
