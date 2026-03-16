from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
import models
import database
from routers import customers, complaints
from azure_blob_storage import upload_pdf
from azure_integration import startup_event
import uvicorn

# Veritabanındaki tüm tabloları oluştur
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# CORS ayarları (gerekirse)
origins = ["*"]  # Tüm kaynaklara izin vermek için '*' kullanın veya belirli URL'leri ekleyin

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(customers.router)
app.include_router(complaints.router)  # complaints router'ını buraya ekliyoruz

# Static dosyalar için yol ayarları
app.mount("/static", StaticFiles(directory="static"), name="static")

@asynccontextmanager
async def lifespan(app: FastAPI):
    await startup_event()
    yield

app.router.lifespan = lifespan

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/upload_pdf/")
async def upload_pdf_endpoint(file: UploadFile = File(...)):
    file_path = f"/path/to/save/{file.filename}"
    with open(file_path, "wb") as buffer:
        buffer.write(file.file.read())
    response = upload_pdf(file_path)
    return {"message": "PDF uploaded", "response": response}

# HTML dosyasını serve eden endpoint
@app.get("/index")
async def serve_index():
    return FileResponse("static/index.html")


@app.get("/admin")
async def serve_admin():
    return FileResponse("static/admin.html")



if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=1500, reload=True)
