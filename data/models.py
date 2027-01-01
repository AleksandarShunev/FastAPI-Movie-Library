from pydantic import BaseModel, Field, AfterValidator
from typing import Annotated
from decimal import Decimal
from datetime import date

#Checks and validations
def _not_blank_str(value: str) -> str:
    if not value.strip():
        raise ValueError('This field can not be blank or whitespace only')
    return value.strip()

def _live_current_year(value: int) -> int:
    max_year = date.today().year + 1
    if value > max_year:
        raise ValueError(f"The year can be maximum {max_year}!")
    return value


NonBlankStr = Annotated[str, Field(min_length=1, max_length=216), AfterValidator(_not_blank_str)]
Rating = Annotated[Decimal, Field(ge=Decimal("1.00"), le=Decimal("10.0"))]
ReleaseYear = Annotated[int, Field(ge=1888), AfterValidator(_live_current_year)]
Director = Annotated[str, Field(min_length=1, max_length=64), AfterValidator(_not_blank_str)]

#Models:
class MovieCreate(BaseModel):
    title: NonBlankStr
    director: Director | None = None
    release_year: ReleaseYear


class MovieResponse(MovieCreate):
    id: int
    rating: Rating | None = None

    @classmethod
    def from_query_result(cls, id, title, director, release_year, rating):
        return cls(
            id=id,
            title=title,
            director=director,
            release_year=release_year,
            rating=rating
        )


class MovieUpdate(BaseModel):
    title: NonBlankStr = None #this is intentional as this field can't be set to None
    director: Director | None = None
    release_year: ReleaseYear = None #this is intentional as this field can't be set to None


    