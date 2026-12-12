import pytest
from sqlalchemy.exc import IntegrityError

from app.core.seguranca import gerar_hash_senha
from app.models import Perfil, Usuario


def novo_usuario(email: str = "coordenacao@escola.exemplo") -> Usuario:
    return Usuario(
        nome="Coordenação",
        email=email,
        senha_hash=gerar_hash_senha("senha-forte-123"),
        perfil=Perfil.GESTAO,
    )


def test_salva_usuario_com_perfil(sessao):
    usuario = novo_usuario()
    sessao.add(usuario)
    sessao.flush()
    sessao.expire_all()

    salvo = sessao.get(Usuario, usuario.id)

    assert salvo.perfil is Perfil.GESTAO
    assert salvo.ativo is True
    assert salvo.criado_em is not None


def test_recusa_email_repetido(sessao):
    sessao.add(novo_usuario())
    sessao.add(novo_usuario())

    with pytest.raises(IntegrityError):
        sessao.flush()


def test_recusa_email_com_maiusculas(sessao):
    sessao.add(novo_usuario("Coordenacao@Escola.exemplo"))

    with pytest.raises(IntegrityError):
        sessao.flush()
