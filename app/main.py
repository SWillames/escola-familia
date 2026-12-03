from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.session import SessionDep
from app.routers import escola

PASTA_STATIC = Path(__file__).parent / "static"

app = FastAPI(title="Sistema Escola-Família", version="0.1.0")

app.include_router(escola.router)
app.mount("/static", StaticFiles(directory=PASTA_STATIC), name="static")


@app.get("/", include_in_schema=False)
def raiz() -> FileResponse:
    return FileResponse(PASTA_STATIC / "index.html")


@app.get("/health", tags=["infra"])
def health(session: SessionDep) -> JSONResponse:
    try:
        session.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return JSONResponse(
            status_code=503,
            content={"status": "erro", "banco": "indisponível"},
        )
    return JSONResponse(content={"status": "ok", "banco": "ok"})
