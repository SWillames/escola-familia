from fastapi import FastAPI

app = FastAPI(title="Sistema Escola-Família", version="0.1.0")


@app.get("/health", tags=["infra"])
def health() -> dict[str, str]:
    return {"status": "ok"}
