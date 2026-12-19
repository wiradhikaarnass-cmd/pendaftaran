from fastapi import FastAPI 
from routers.auth import router

from database.connect import buat_tabel

app = FastAPI()

buat_tabel()

app.include_router(router)