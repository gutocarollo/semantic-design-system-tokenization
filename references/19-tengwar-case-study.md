# Estudo de caso: Tengwar

## Escopo e âncora

Estado atual auditado:

- branch: agent/semantic-token-centralization-v1
- SHA: 22b3b64042c225322904486d96c280cb3ef36ec7
- baseline pré-infraestrutura: 2261cc9c08c66ac7853eef2e8281aaecb30ff26c

Os commits b778703 e fbbb299 continham lotes de tokens, mas não são ancestrais
do HEAD atual. Eles são experimentos históricos e não etapas da linha entregue.

## Linha do tempo verificável

| Marco | Papel |
|---|---|
| a54c2a0 | infraestrutura inicial de tokens |
| 51f4033 | snapshot de trabalho antes do lote |
| 2bf4112 | Style Dictionary |
| 48a215d | primeiro theme.css gerado |
| 900620b | seis temas FAZ |
| 1003b3e | checkpoint de migração de marca |
| 4e2bda9 | centralização de cores semânticas |
| 6f24ae9 | registry, não-cromáticos e componentes |
| e2662da até 22b3b64 | recuperação de eixos de Button, opt-in, temas, headers, canais e evidência |

## Antes e agora

Scanner desta própria skill, executado sobre templates, apps, src e
theme/static_src nos dois snapshots:

| métrica | baseline | atual | delta |
|---|---:|---:|---:|
| literals cromáticos | 1.022 | 179 | -843 (-82,5%) |
| arquivos com literals | 91 | 48 | -43 (-47,3%) |
| utilities de paleta | 2.680 | 2.252 | -428 (-16,0%) |
| referências var() | 1.864 | 2.740 | +876 (+47,0%) |
| data-ds-control | 0 | 428 | +428 |

As 179 ocorrências atuais não são todas dívida desconhecida: parte é logo,
arte, email ou outra exceção nominal. Porém zero unknown não significa zero
literal físico.

## Estado arquitetural atual

- theme-color.tokens.json: 166 tokens, 136 HEX literais e 30 aliases;
- 0 objetos sRGB na fonte humana;
- component.tokens.json: 110 tokens, 90 sob component;
- theme-registry.json: 223 contratos, 25 owners e receitas de PageHeader,
  Button e Toggle;
- themes.css é manifesto;
- sete modos renderizados: default e seis temas nomeados;
- public contracts, utilities e compatibility são separados;
- evidência atual registra 224 capturas de rota e 308 de interação, total 532,
  sem falha no manifesto corrente.

## Decisões que se sustentaram

1. Owner e contexto antes do pigmento.
2. Contratos diferentes podem apontar para a mesma cor.
3. Fonte de autoria compacta em HEX.
4. DTCG estrito como output opcional, não como arquitetura.
5. Registry como autoridade; gerador como executor.
6. Manifesto estável e temas modulares.
7. Public, utility e compatibility separados.
8. Button composto por eixos ortogonais.
9. Classificador não altera aparência.
10. Header variants derivadas dos callsites.
11. Ratchets com exceções nominais.
12. Evidência por matriz finita e mesmo SHA.

## Decisões rejeitadas

- converter mecanicamente a fonte para objetos sRGB;
- alias cromático genérico compartilhado por temas incompatíveis;
- usar token de banner em hover de Button por semelhança visual;
- exigir aparência Button de toda tag button;
- declarar validação oficial integral com validador parcial;
- anunciar centralização app-wide a partir de scan limitado;
- chamar screenshots de rota de prova de hover.

## Dívidas atuais que não devem ser copiadas

O registry atual ainda viola a própria meta de auto-compreensão:

- 37 de 223 contratos não têm type explícito;
- 49 de 223 não têm description;
- três nomes públicos ainda começam por termos hoje proibidos:
  color-surface-page-background-color,
  color-surface-raised-background-color e
  color-sidebar-section-label-color;
- component.tokens.json conserva 20 tokens mecânicos históricos com descrições
  do tipo lote B0001;
- 2.252 ocorrências de utilities de paleta mostram que a migração física ainda
  é grande;
- a camada compatibility possui orçamento, mas continua sendo dívida.

Portanto o método é replicável; o checkout atual não é um template perfeito.
Use os templates desta skill, que corrigem essas lacunas.

## Proveniência

Esta reconstrução combina Git, fontes atuais, relatórios históricos, contagens
reexecutadas e manifesto de evidência. Números de relatórios antigos foram
mantidos como marcos, não promovidos a estado atual.

O registro decisão por decisão está em 21-tengwar-decision-ledger.md.
