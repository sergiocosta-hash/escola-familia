import pytest
from sqlalchemy import select

from app.core.autenticacao import NOME_COOKIE
from app.models import Perfil, SessaoUsuario
from app.services.usuarios import criar_usuario

EMAIL = "maria@escola.exemplo"
SENHA = "senha-forte-123"


def criar_maria(sessao):
    return criar_usuario(sessao, "Maria Souza", EMAIL, SENHA, Perfil.GESTAO)


def fazer_login(client, email=EMAIL, senha=SENHA):
    return client.post("/api/auth/login", json={"email": email, "senha": senha})


def test_login_devolve_usuario_e_grava_cookie_protegido(client, sessao):
    criar_maria(sessao)

    resposta = fazer_login(client)

    assert resposta.status_code == 200
    dados = resposta.json()
    assert dados["email"] == EMAIL
    assert dados["perfil"] == "GESTAO"
    assert "senha_hash" not in dados
    cookie = resposta.headers["set-cookie"]
    assert cookie.startswith(f"{NOME_COOKIE}=")
    assert "HttpOnly" in cookie
    assert "samesite=lax" in cookie.lower()


@pytest.mark.parametrize(
    ("email", "senha"),
    [
        (EMAIL, "senha-errada"),
        ("ninguem@escola.exemplo", SENHA),
    ],
)
def test_login_recusa_com_a_mesma_mensagem(client, sessao, email, senha):
    criar_maria(sessao)

    resposta = fazer_login(client, email, senha)

    assert resposta.status_code == 401
    assert resposta.json() == {"detail": "E-mail ou senha inválidos."}
    assert "set-cookie" not in resposta.headers


def test_eu_sem_login_responde_401(client):
    assert client.get("/api/auth/eu").status_code == 401


def test_eu_depois_do_login_devolve_o_usuario(client, sessao):
    criar_maria(sessao)
    fazer_login(client)

    resposta = client.get("/api/auth/eu")

    assert resposta.status_code == 200
    assert resposta.json()["email"] == EMAIL


def test_logout_encerra_a_sessao(client, sessao):
    criar_maria(sessao)
    fazer_login(client)

    resposta = client.post("/api/auth/logout")

    assert resposta.status_code == 204
    assert client.get("/api/auth/eu").status_code == 401
    assert sessao.scalar(select(SessaoUsuario)) is None


def test_logout_sem_login_tambem_funciona(client):
    assert client.post("/api/auth/logout").status_code == 204
