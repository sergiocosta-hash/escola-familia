# 0003 — Front-end em React, servido pelo FastAPI e instalável como PWA

**Data:** 2026-12-30
**Status:** aceita

## Contexto

O front atual é HTML, CSS e JavaScript puros. O sistema vai ter telas
diferentes para quatro perfis (gestão, professor, secretaria e responsável), e
montar e atualizar essas telas à mão fica difícil de manter. A maioria dos
responsáveis deve acessar pelo celular.

## Decisão

- Front em React com Vite, na pasta `frontend/`, em JavaScript.
- O build é servido pelo FastAPI, no mesmo endereço da API.
- As rotas da API passam a ficar sob `/api`.
- Telas pensadas primeiro para o celular, instaláveis como PWA.

## Motivos

- **Em vez de continuar em JavaScript puro:** seria mais rápido agora, mas as
  telas teriam que ser refeitas depois.
- **Em vez de um front em serviço separado:** isso exigiria CORS e cookie entre
  sites diferentes, com mais risco de segurança.
- **Em vez de um aplicativo em Flutter:** seria um segundo front para manter,
  com publicação nas lojas. Pode ser feito no futuro, usando a mesma API.

## Consequências

- O cookie de sessão continua funcionando sem CORS.
- O projeto passa a precisar de Node no desenvolvimento, no CI e no build da
  imagem Docker.
- As telas atuais precisam ser refeitas em React.
- No iPhone, notificações só funcionam se a pessoa adicionar o sistema à tela
  inicial.