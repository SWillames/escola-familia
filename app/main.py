from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI(title="Sistema Escola-Família", version="0.1.0")


@app.get("/", include_in_schema=False)
def raiz() -> RedirectResponse:
    return RedirectResponse(url="/docs")


@app.get("/health", tags=["infra"])
def health() -> dict[str, str]:
    return {"status": "ok"}
