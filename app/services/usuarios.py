from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.seguranca import gerar_hash_senha, verificar_senha
from app.models import Perfil, Usuario

TAMANHO_MINIMO_SENHA = 8
_HASH_FALSO = gerar_hash_senha("senha-que-ninguem-usa")


class ErroCadastroUsuario(ValueError):
    pass


def normalizar_email(email: str) -> str:
    return email.strip().lower()


def criar_usuario(sessao: Session, nome: str, email: str, senha: str, perfil: Perfil) -> Usuario:
    nome = nome.strip()
    email = normalizar_email(email)

    if len(nome) < 3:
        raise ErroCadastroUsuario("O nome precisa ter pelo menos 3 caracteres.")
    if "@" not in email:
        raise ErroCadastroUsuario("Informe um e-mail válido.")
    if len(senha) < TAMANHO_MINIMO_SENHA:
        raise ErroCadastroUsuario(
            f"A senha precisa ter pelo menos {TAMANHO_MINIMO_SENHA} caracteres."
        )
    if sessao.scalar(select(Usuario).where(Usuario.email == email)) is not None:
        raise ErroCadastroUsuario("Já existe um usuário com esse e-mail.")

    usuario = Usuario(nome=nome, email=email, senha_hash=gerar_hash_senha(senha), perfil=perfil)
    sessao.add(usuario)
    sessao.flush()
    return usuario


def autenticar(sessao: Session, email: str, senha: str) -> Usuario | None:
    usuario = sessao.scalar(select(Usuario).where(Usuario.email == normalizar_email(email)))
    if usuario is None:
        verificar_senha(senha, _HASH_FALSO)
        return None
    if not verificar_senha(senha, usuario.senha_hash) or not usuario.ativo:
        return None
    return usuario
