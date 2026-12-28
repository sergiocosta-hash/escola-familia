import pytest

from app.models import Perfil
from app.services.usuarios import ErroCadastroUsuario, autenticar, criar_usuario, normalizar_email


def test_normaliza_email():
    assert normalizar_email("  Maria@Escola.Exemplo ") == "maria@escola.exemplo"


def test_cria_usuario_com_dados_limpos(sessao):
    usuario = criar_usuario(
        sessao, "  Maria Souza ", " Maria@Escola.Exemplo", "senha-forte-123", Perfil.GESTAO
    )

    assert usuario.id is not None
    assert usuario.nome == "Maria Souza"
    assert usuario.email == "maria@escola.exemplo"
    assert usuario.senha_hash != "senha-forte-123"


@pytest.mark.parametrize(
    ("nome", "email", "senha", "mensagem"),
    [
        ("Ma", "maria@escola.exemplo", "senha-forte-123", "nome"),
        ("Maria", "maria.escola.exemplo", "senha-forte-123", "e-mail"),
        ("Maria", "maria@escola.exemplo", "curta", "senha"),
    ],
)
def test_recusa_dados_invalidos(sessao, nome, email, senha, mensagem):
    with pytest.raises(ErroCadastroUsuario, match=mensagem):
        criar_usuario(sessao, nome, email, senha, Perfil.GESTAO)


def test_recusa_email_ja_cadastrado_mesmo_com_maiusculas(sessao):
    criar_usuario(sessao, "Maria", "maria@escola.exemplo", "senha-forte-123", Perfil.GESTAO)

    with pytest.raises(ErroCadastroUsuario, match="Já existe"):
        criar_usuario(
            sessao, "Outra Maria", "MARIA@escola.exemplo", "outra-senha-456", Perfil.PROFESSOR
        )


def test_autentica_com_email_em_maiusculas(sessao):
    usuario = criar_usuario(
        sessao, "Maria", "maria@escola.exemplo", "senha-forte-123", Perfil.GESTAO
    )

    assert autenticar(sessao, " MARIA@escola.exemplo", "senha-forte-123") is usuario


@pytest.mark.parametrize(
    ("email", "senha"),
    [
        ("maria@escola.exemplo", "senha-errada"),
        ("ninguem@escola.exemplo", "senha-forte-123"),
    ],
)
def test_recusa_credenciais_invalidas(sessao, email, senha):
    criar_usuario(sessao, "Maria", "maria@escola.exemplo", "senha-forte-123", Perfil.GESTAO)

    assert autenticar(sessao, email, senha) is None


def test_recusa_usuario_desativado_mesmo_com_senha_certa(sessao):
    usuario = criar_usuario(
        sessao, "Maria", "maria@escola.exemplo", "senha-forte-123", Perfil.GESTAO
    )
    usuario.ativo = False
    sessao.flush()

    assert autenticar(sessao, "maria@escola.exemplo", "senha-forte-123") is None
