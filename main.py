from fastapi import FastAPI 
from routers.auth import router
from routers.periode import router as router_periode
from routers.jurusan import router as router_jurusan
from routers.pendaftaran import router as router_pendaftaran

from database.connect import buat_tabel

app = FastAPI()

buat_tabel()

app.include_router(router)
app.include_router(router_periode)
app.include_router(router_jurusan)
app.include_router(router_pendaftaran)