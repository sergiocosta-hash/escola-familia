from datetime import UTC, datetime, timedelta

from sqlalchemy import select

from app.models import Perfil, SessaoUsuario
from app.services.sessoes import buscar_usuario_da_sessao, criar_sessao, encerrar_sessao
from app.services.usuarios import criar_usuario


def novo_usuario(sessao):
    return criar_usuario(
        sessao, "Maria Souza", "maria@escola.exemplo", "senha-forte-123", Perfil.GESTAO
    )


def test_cria_sessao_e_encontra_o_usuario(sessao):
    usuario = novo_usuario(sessao)
    token = criar_sessao(sessao, usuario)

    assert buscar_usuario_da_sessao(sessao, token) is usuario


def test_banco_guarda_so_o_hash_do_token(sessao):
    token = criar_sessao(sessao, novo_usuario(sessao))
    registro = sessao.scalar(select(SessaoUsuario))

    assert registro.token_hash != token
    assert len(registro.token_hash) == 64


def test_recusa_token_desconhecido(sessao):
    criar_sessao(sessao, novo_usuario(sessao))

    assert buscar_usuario_da_sessao(sessao, "token-inventado") is None


def test_recusa_sessao_vencida(sessao):
    token = criar_sessao(sessao, novo_usuario(sessao))
    registro = sessao.scalar(select(SessaoUsuario))
    registro.expira_em = datetime.now(UTC) - timedelta(minutes=1)
    sessao.flush()

    assert buscar_usuario_da_sessao(sessao, token) is None


def test_recusa_sessao_de_usuario_desativado(sessao):
    usuario = novo_usuario(sessao)
    token = criar_sessao(sessao, usuario)
    usuario.ativo = False
    sessao.flush()

    assert buscar_usuario_da_sessao(sessao, token) is None


def test_encerrar_sessao_invalida_o_token(sessao):
    token = criar_sessao(sessao, novo_usuario(sessao))

    encerrar_sessao(sessao, token)
    encerrar_sessao(sessao, token)

    assert buscar_usuario_da_sessao(sessao, token) is None
