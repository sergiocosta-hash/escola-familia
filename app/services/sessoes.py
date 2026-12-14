import hashlib
import secrets
from datetime import UTC, datetime, timedelta

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models import SessaoUsuario, Usuario

DURACAO_SESSAO = timedelta(days=7)


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def criar_sessao(sessao: Session, usuario: Usuario) -> str:
    token = secrets.token_urlsafe(32)
    sessao.add(
        SessaoUsuario(
            token_hash=_hash_token(token),
            usuario_id=usuario.id,
            expira_em=datetime.now(UTC) + DURACAO_SESSAO,
        )
    )
    sessao.flush()
    return token


def buscar_usuario_da_sessao(sessao: Session, token: str) -> Usuario | None:
    registro = sessao.scalar(
        select(SessaoUsuario).where(
            SessaoUsuario.token_hash == _hash_token(token),
            SessaoUsuario.expira_em > datetime.now(UTC),
        )
    )
    if registro is None or not registro.usuario.ativo:
        return None
    return registro.usuario


def encerrar_sessao(sessao: Session, token: str) -> None:
    sessao.execute(delete(SessaoUsuario).where(SessaoUsuario.token_hash == _hash_token(token)))
