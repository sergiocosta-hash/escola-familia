from collections.abc import Awaitable, Callable
from pathlib import Path

from fastapi import FastAPI, Request, Response
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db.session import SessionDep
from app.routers import auth, escola

PASTA_STATIC = Path(__file__).parent / "static"

app = FastAPI(title="Sistema Escola-Família", version="0.1.0")


@app.middleware("http")
async def revalidar_arquivos_do_front(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    resposta = await call_next(request)
    if request.url.path == "/" or request.url.path.startswith("/static/"):
        resposta.headers["Cache-Control"] = "no-cache"
    return resposta


app.include_router(auth.router, prefix="/api")
app.include_router(escola.router, prefix="/api")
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
