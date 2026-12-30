# Sistema Escola-Família

Sistema de acompanhamento escola-família: a escola registra ocorrências dos alunos
(comportamento, incidentes, elogios) e os responsáveis acompanham e respondem.

Projeto desenvolvido com alunos para a feira de ciências.

> **Status:** em desenvolvimento (MVP para a feira de ciências).

## Tecnologias

- Python 3.14
- FastAPI
- React + Vite (novo front, em construção)
- SQLAlchemy 2 + Alembic
- PostgreSQL 18
- uv (gerenciador de dependências e ambiente)
- Docker e Docker Compose
- GitHub Actions (CI)
- Render (deploy)

## Como rodar localmente

Pré-requisitos: [uv](https://docs.astral.sh/uv/) e Docker (para o banco).

```bash
uv sync
cp .env.example .env
docker compose up -d --wait db
uv run alembic upgrade head
uv run fastapi dev app/main.py
```

A documentação interativa da API fica em http://127.0.0.1:8000/docs.

Sem Docker? Veja a seção "Sem Docker" no [guia de contribuição](CONTRIBUTING.md).

## Novo front em React (em construção)

Pré-requisito: Node 24. Com a API rodando em outro terminal:

```bash
cd frontend
npm install
npm run dev
```

O front fica em http://localhost:5173/novo/, e as chamadas de `/api` são
repassadas para a API. Antes de enviar um PR, rode `npm run lint` e
`npm run build`.

Em produção, ele é publicado em `/novo`. A página principal ainda usa o front
antigo, em `app/static/`.

## Como rodar com Docker

Para rodar a API e o banco, os dois em containers:

```bash
cp .env.example .env
docker compose up --build
```

A API fica em http://127.0.0.1:8000/docs e o PostgreSQL em `localhost:5432`.
Para parar: `docker compose down`.

As migrações do banco são aplicadas automaticamente quando a API inicia.

Use `--build` sempre que o `Dockerfile`, as dependências ou o código em
`frontend/` mudarem. Sem ele, o Compose reaproveita a imagem antiga.

## Testes e qualidade de código

Os testes precisam do PostgreSQL rodando:

```bash
docker compose up -d --wait db
```

Depois:

```bash
uv run pytest              # testes
uv run ruff check .        # lint
uv run ruff format .       # formatação
```

Os testes usam um banco separado (o nome do banco da `DATABASE_URL` com
`_test` no final), criado e migrado automaticamente. Cada teste roda numa
transação desfeita no final, então o banco de desenvolvimento nunca é alterado.

## Dados de demonstração

Para carregar turmas, alunos e ocorrências **fictícios** (usados na feira):

```bash
uv run python -m scripts.dados_demo
```

O script não faz nada se os dados já existirem. Ele não é uma migração de
propósito: dados fictícios não devem ir para o banco de uso real da escola.

## Criar usuários

```bash
uv run python -m scripts.criar_usuario
```

O script pergunta nome, e-mail, perfil e senha. A senha não aparece na tela e
precisa ser digitada duas vezes. O e-mail é guardado em minúsculas, e a senha
só como hash (Argon2).

Para criar no banco de produção, use a **External Database URL** do Render,
sem deixar a senha do banco na tela nem no histórico do terminal:

```bash
read -rs "URL_RENDER?Cole a URL e aperte Enter: "
DATABASE_URL="$URL_RENDER" uv run python -m scripts.criar_usuario
unset URL_RENDER
```

## Deploy

O deploy é automático: cada merge na `main` com o CI verde é publicado no
[Render](https://render.com), conforme o arquivo `render.yaml`.

- API: https://escola-familia-api-k04e.onrender.com/docs

O plano gratuito desliga a API depois de 15 minutos sem acesso. A primeira
requisição depois disso demora cerca de um minuto.

Sempre que a API inicia (a cada deploy e quando acorda depois de ficar
parada), ela aplica as migrações pendentes (`alembic upgrade head`). Se uma
migração falhar, a API não sobe, o Render recusa o deploy e a versão anterior
continua no ar.

## Documentação

- [Como contribuir](CONTRIBUTING.md)
- [Requisitos](docs/requisitos.md)
- [Diagrama de classes](docs/diagramas/classes.md)
- [Casos de uso](docs/diagramas/casos-de-uso.png)
- [Decisões técnicas](docs/decisoes/)