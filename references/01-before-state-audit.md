# Auditoria do estado anterior

## Por que o baseline é uma decisão, não uma data

Em um brownfield, a tokenização costuma surgir em ondas. O primeiro commit que
contém a palavra token pode ser experimental, pode estar fora da linhagem
entregue ou pode já incluir parte da correção. Portanto:

1. fixe o SHA atual;
2. percorra a ancestralidade;
3. encontre o pai imediatamente anterior à primeira infraestrutura efetivamente
   ancestral do estado atual;
4. marque side branches como experimentos, não como etapas entregues;
5. extraia snapshots imutáveis dos dois SHAs.

## Evidências mínimas

- git rev-parse HEAD
- git status --short
- git log --graph --all --decorate
- git merge-base --is-ancestor para cada marco suspeito
- git show do pai e do commit introdutor
- arquivo de métricas produzido pelo mesmo scanner nos dois snapshots

## Categorias a medir

- literals cromáticos e arquivos afetados;
- referências CSS var;
- utilities de paleta;
- declarações de custom properties;
- elementos Button, PageHeader, Toggle e famílias vizinhas;
- temas e mecanismo de seleção;
- geradores, manifests e fontes;
- exceções e compatibilidade;
- rotas e estados renderizáveis.

## Armadilhas

- Comparar o estado atual com um commit já parcialmente tokenizado.
- Somar commits de branches que nunca chegaram ao HEAD.
- Usar relatórios antigos como se descrevessem o checkout atual.
- Tratar contagem de strings como contagem de componentes.
- Ignorar arquivos gerados ou, no extremo oposto, contar generated e source
  como dois problemas diferentes.

## Saída

Produza uma linha do tempo com três campos por marco:

| Campo | Significado |
|---|---|
| SHA e relação | ancestral, side branch ou working tree |
| mudança observável | artefato e métrica que mudou |
| decisão inferida | somente se sustentada por código, relatório ou teste |

Uma inferência deve estar rotulada. O commit mostra o que mudou; raramente
prova sozinho por que a decisão foi tomada.

Veja examples/tengwar-lineage.json para um exemplo em que duas branches
experimentais precisaram ser excluídas da cronologia entregue.
