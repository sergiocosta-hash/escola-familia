import pytest

from app.models import Perfil
from app.services.usuarios import ErroCadastroUsuario, criar_usuario, normalizar_email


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
