from data.models import MovieCreate, MovieResponse, MovieUpdate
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

    if search:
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


def update_movie(movie_id: int, movie_update: MovieUpdate):
    movie = get_movie_by_id(movie_id)

    if not movie: #check for a 404
        return None

    updated_fileds = movie_update.model_dump(exclude_unset=True) #stores only the sent fields and excludes the untouched ones

    if updated_fileds == {}: #if there are no changes we return the original movie
        return movie

    set_pieces = []
    parameters = []

    for k, v in updated_fileds.items():
        set_pieces.append(f"{k} = ?")
        parameters.append(v)
    parameters.append(movie_id)

    set_sql = ", ".join(set_pieces)

    update_query(f'''
    UPDATE movies
    SET {set_sql}
    WHERE movie_id = ?
    ''', tuple(parameters))

    return get_movie_by_id(movie_id)


def delete_movie(movie_id: int):
    movie = get_movie_by_id(movie_id)
    
    if not movie: #check for a 404
        return False

    update_query('''
    DELETE FROM movies
    WHERE movie_id = ?
    ''', (movie_id,))

    return True