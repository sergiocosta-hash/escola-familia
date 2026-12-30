from collections.abc import Awaitable, Callable
from pathlib import Path

from fastapi import FastAPI, Request, Response
from fastapi.staticfiles import StaticFiles

UM_ANO_EM_SEGUNDOS = 31536000


def montar_react(app: FastAPI, pasta: Path) -> None:
    if pasta.is_dir():
        app.mount("/novo", StaticFiles(directory=pasta, html=True), name="react")


async def definir_cache_do_front(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    resposta = await call_next(request)
    caminho = request.url.path
    if caminho.startswith("/novo/assets/") and resposta.status_code < 400:
        resposta.headers["Cache-Control"] = f"public, max-age={UM_ANO_EM_SEGUNDOS}, immutable"
    elif caminho == "/" or caminho.startswith(("/static/", "/novo")):
        resposta.headers["Cache-Control"] = "no-cache"
    return resposta
