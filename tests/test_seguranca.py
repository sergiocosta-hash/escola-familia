from app.core.seguranca import gerar_hash_senha, verificar_senha


def test_hash_nao_guarda_a_senha_em_texto():
    senha_hash = gerar_hash_senha("senha-forte-123")

    assert "senha-forte-123" not in senha_hash
    assert senha_hash.startswith("$argon2")


def test_verifica_senha_correta():
    senha_hash = gerar_hash_senha("senha-forte-123")

    assert verificar_senha("senha-forte-123", senha_hash)


def test_recusa_senha_errada():
    senha_hash = gerar_hash_senha("senha-forte-123")

    assert not verificar_senha("senha-errada", senha_hash)


def test_mesma_senha_gera_hashes_diferentes():
    assert gerar_hash_senha("senha-forte-123") != gerar_hash_senha("senha-forte-123")
