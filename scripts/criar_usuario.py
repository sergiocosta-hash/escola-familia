"""Cria um usuário pelo terminal.

Uso, a partir da raiz do projeto:
    uv run python -m scripts.criar_usuario
"""

from getpass import getpass

from app.db.session import SessionLocal
from app.models import Perfil
from app.services.usuarios import ErroCadastroUsuario, criar_usuario


def escolher_perfil() -> Perfil:
    perfis = list(Perfil)
    for numero, perfil in enumerate(perfis, start=1):
        print(f"  {numero}. {perfil.value}")
    while True:
        resposta = input("Perfil [1]: ").strip() or "1"
        if resposta.isdigit() and 1 <= int(resposta) <= len(perfis):
            return perfis[int(resposta) - 1]
        print("Opção inválida. Digite o número de um dos perfis.")


def pedir_senha() -> str:
    while True:
        senha = getpass("Senha: ")
        if senha == getpass("Repita a senha: "):
            return senha
        print("As senhas não conferem. Tente de novo.")


def main() -> None:
    print("Novo usuário do Sistema Escola-Família\n")
    nome = input("Nome: ")
    email = input("E-mail: ")
    perfil = escolher_perfil()
    senha = pedir_senha()

    with SessionLocal() as sessao:
        try:
            usuario = criar_usuario(sessao, nome, email, senha, perfil)
        except ErroCadastroUsuario as erro:
            raise SystemExit(f"Não foi possível criar o usuário: {erro}") from None
        sessao.commit()

    print(f"\nUsuário {usuario.email} ({usuario.perfil.value}) criado com id {usuario.id}.")


if __name__ == "__main__":
    main()
