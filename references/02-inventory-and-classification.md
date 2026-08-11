# Inventário e classificação

## Unidade correta

Um scanner de strings encontra sinais, não semântica. Separe:

- ocorrência: uma aparição textual;
- declaração: definição de um valor;
- contrato: decisão pública reutilizável;
- consumer: ponto de uso;
- componente: família comportamental;
- estado: condição interativa ou de negócio;
- owner: entidade responsável pela decisão.

## Inventário em duas passagens

### Passagem mecânica

Conte literals, var(), classes de paleta, estilos inline, elementos HTML,
atributos de classificação, arquivos e seletores. Preserve arquivos e linhas
para auditoria.

### Passagem semântica

Para cada cluster, responda:

1. O valor é pigmento, intenção funcional, decisão de componente ou arte?
2. Quem é o owner?
3. O valor muda por tema?
4. O mesmo valor representa uma decisão ou apenas uma coincidência?
5. O consumer está no runtime público, email, mídia de usuário, vendor ou
   compatibility?
6. Que estados precisam ser distintos?

## Taxonomia de owners

Owners úteis são substantivos do produto ou do componente: button, sidebar,
field, banner, dialog, calendar, logo, notification. Termos como generic,
misc, semantic, foreground e surface escondem responsabilidade quando usados
como owner final.

## Critério para criar token

Crie um token quando a decisão:

- é reutilizada ou precisa permanecer consistente;
- varia por tema/estado;
- possui intenção estável;
- precisa de um gate;
- deve ser alterável sem localizar consumers manualmente.

Não crie apenas porque um número ou HEX aparece uma vez. Um token único sem
intenção só desloca o hardcode.

## Saída recomendada

Uma tabela:

| consumer | owner | propriedade | estado | valor atual | candidato | confiança |
|---|---|---|---|---|---|---|

Confiança baixa bloqueia codemod automático; exige renderização ou decisão do
produto.
