from fastapi import FastAPI 
from routers.auth import router
from routers.periode import router as router_periode

from database.connect import buat_tabel

app = FastAPI()

buat_tabel()

app.include_router(router)
app.include_router(router_periode)