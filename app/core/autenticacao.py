from typing import Annotated

from fastapi import Cookie, Depends, HTTPException, status

from app.db.session import SessionDep
from app.models import Usuario
from app.services.sessoes import buscar_usuario_da_sessao

NOME_COOKIE = "sessao_escola"

TokenSessao = Annotated[str | None, Cookie(alias=NOME_COOKIE)]


def usuario_atual(sessao: SessionDep, token: TokenSessao = None) -> Usuario:
    usuario = buscar_usuario_da_sessao(sessao, token) if token else None
    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Faça login para continuar."
        )
    return usuario


UsuarioAtual = Annotated[Usuario, Depends(usuario_atual)]
