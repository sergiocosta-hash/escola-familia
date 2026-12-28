from fastapi import APIRouter, HTTPException, Response, status

from app.core.autenticacao import NOME_COOKIE, TokenSessao, UsuarioAtual
from app.core.config import get_settings
from app.db.session import SessionDep
from app.models import Usuario
from app.schemas import LoginEntrada, UsuarioLeitura
from app.services.sessoes import DURACAO_SESSAO, criar_sessao, encerrar_sessao
from app.services.usuarios import autenticar

router = APIRouter(prefix="/auth", tags=["autenticação"])


@router.post("/login", response_model=UsuarioLeitura)
def login(dados: LoginEntrada, sessao: SessionDep, response: Response) -> Usuario:
    usuario = autenticar(sessao, dados.email, dados.senha)
    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="E-mail ou senha inválidos."
        )
    token = criar_sessao(sessao, usuario)
    sessao.commit()
    response.set_cookie(
        NOME_COOKIE,
        token,
        max_age=int(DURACAO_SESSAO.total_seconds()),
        httponly=True,
        secure=get_settings().cookie_seguro,
        samesite="lax",
    )
    return usuario


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(sessao: SessionDep, response: Response, token: TokenSessao = None) -> None:
    if token:
        encerrar_sessao(sessao, token)
        sessao.commit()
    response.delete_cookie(
        NOME_COOKIE, httponly=True, secure=get_settings().cookie_seguro, samesite="lax"
    )


@router.get("/eu", response_model=UsuarioLeitura)
def eu(usuario: UsuarioAtual) -> Usuario:
    return usuario
