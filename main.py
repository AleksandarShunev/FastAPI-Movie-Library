from fastapi import FastAPI, APIRouter
from routers.movie_routers import movie_router

app = FastAPI()
app.include_router(movie_router)
