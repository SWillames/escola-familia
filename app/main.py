from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse, RedirectResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.session import get_session

app = FastAPI(title="Sistema Escola-Família", version="0.1.0")

SessionDep = Annotated[Session, Depends(get_session)]


@app.get("/", include_in_schema=False)
def raiz() -> RedirectResponse:
    return RedirectResponse(url="/docs")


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
