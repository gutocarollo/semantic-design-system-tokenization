# Migração de consumers

## Unidade de migração

Migre por owner + superfície + estados. Não por HEX global.

Sequência:

1. catalogue consumers;
2. defina contrato;
3. gere todos os temas;
4. migre uma superfície;
5. remova conflitos locais;
6. rode gates;
7. renderize estados;
8. só então amplie o lote.

## Por que replace por pigmento falha

O mesmo HEX pode representar button, banner, field e status. Substituir todos
por um único alias cria acoplamento semântico e pode quebrar dark themes.

## Metadata-first

Classificação automática pode adicionar:

    data-ds-control="button"

Isso melhora inventário. Não deve adicionar a classe que muda pixels sem uma
decisão de receita.

## Consumers JavaScript

Strings de classes geradas em JavaScript também são consumers. Audite templates,
JS, componentes, macros e renderização server-side. Um gate apenas em HTML não
é repo-wide.

## Generated

Nunca edite CSS gerado para corrigir uma página. Corrija fonte, registry,
gerador ou consumer e regenere.

## Estratégia de rollback

Cada onda deve ser reversível por commit e possuir evidência anterior/posterior
do mesmo conjunto de rotas. Uma migração gigante dificulta atribuir regressão a
uma decisão.
