import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.front import definir_cache_do_front, montar_react


@pytest.fixture
def client_react(tmp_path):
    (tmp_path / "assets").mkdir()
    (tmp_path / "index.html").write_text("<h1>React</h1>")
    (tmp_path / "assets" / "index-abc123.js").write_text("console.log('oi')")
    app = FastAPI()
    app.middleware("http")(definir_cache_do_front)
    montar_react(app, tmp_path)
    return TestClient(app)


def test_pagina_do_react_e_revalidada(client_react):
    resposta = client_react.get("/novo/")

    assert resposta.status_code == 200
    assert "React" in resposta.text
    assert resposta.headers["cache-control"] == "no-cache"


def test_arquivo_com_hash_fica_guardado_por_um_ano(client_react):
    resposta = client_react.get("/novo/assets/index-abc123.js")

    assert resposta.status_code == 200
    assert resposta.headers["cache-control"] == "public, max-age=31536000, immutable"


def test_arquivo_inexistente_nao_fica_guardado(client_react):
    resposta = client_react.get("/novo/assets/nao-existe.js")

    assert resposta.status_code == 404
    assert resposta.headers["cache-control"] == "no-cache"


def test_sem_build_a_api_continua_funcionando(tmp_path):
    app = FastAPI()
    montar_react(app, tmp_path / "nao-existe")

    assert TestClient(app).get("/novo/").status_code == 404
