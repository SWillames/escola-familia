# 0002 — Migrações aplicadas na inicialização do container

**Data:** 2026-12-03
**Status:** aceita

## Contexto

As migrações do Alembic precisam rodar em produção a cada deploy. O Render
oferece o *pre-deploy command* para isso, mas ele só existe em planos pagos.
O plano gratuito também não oferece jobs avulsos nem acesso ao shell.

## Decisão

O comando de início do container executa `alembic upgrade head` antes de
iniciar o servidor, ligados por `&&`.

## Motivos

- Funciona no plano gratuito.
- O plano gratuito tem uma única instância, então não há risco de duas
  instâncias migrando o banco ao mesmo tempo.
- Se a migração falhar, o servidor não sobe, o health check falha e o Render
  mantém a versão anterior no ar.

## Consequências

- Cada inicialização do container verifica as migrações, o que acrescenta
  uma fração de segundo ao tempo de subida.
- Se o projeto passar para um plano pago, ou para mais de uma instância, a
  migração deve sair do comando de início e ir para o `preDeployCommand` do
  `render.yaml`.