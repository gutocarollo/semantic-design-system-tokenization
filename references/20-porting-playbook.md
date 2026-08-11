# Playbook para outro projeto

## Semana/onda 0 — descoberta

- fixe SHA e dirty state;
- identifique stack, build e mecanismo de tema;
- execute o scanner;
- crie catálogo de rotas/estados;
- escolha baseline;
- produza ledger inicial.

Não edite consumers nesta onda.

## Onda 1 — fundação

- defina camadas;
- escolha formato humano;
- crie owners e registry;
- implemente gerador/check;
- gere manifesto estável;
- valide dois temas antes de escalar.

## Onda 2 — componentes críticos

- escolha PageHeader, Button e Toggle somente se o inventário provar impacto;
- defina eixos e recipes;
- implemente opt-in explícito;
- migre uma rota piloto;
- renderize todos os estados.

## Onda 3 — expansão controlada

- migre owner por owner;
- reduza compatibility e utilities;
- mantenha baseline decrescente;
- corrija tokens quando a renderização revelar decisões acopladas.

## Onda 4 — fechamento

- rode loop completo;
- compare métricas com baseline;
- execute browser matrix;
- audite registry estrito;
- publique limitações e plano residual.

## Adaptações obrigatórias

Antes de copiar qualquer número ou enum do Tengwar, responda:

- Quantos temas existem?
- Há dark/light ou marcas independentes?
- Quais componentes são mais repetidos?
- A UI é densa, touch-first ou marketing?
- Quais estados são realmente suportados?
- O runtime aceita CSS variables?
- Que ferramenta gera tokens hoje?
- Quais superfícies não carregam o CSS principal?

## Critério de sucesso

O objetivo não é produzir mais tokens. É reduzir a probabilidade de uma decisão
local errada, deixando a escolha correta óbvia e verificável.
