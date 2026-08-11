# Ledger reconstruído de decisões do Tengwar

Âncora: baseline 2261cc9, estado auditado 22b3b64. Este ledger diferencia
evidência direta de inferência. Relatórios históricos descrevem seu próprio
marco; o código atual decide o estado presente.

## Fundação e autoridade

### TDS-001 — Tokenizar o brownfield em vez de apenas documentar estilos

- Status: aceita.
- Evidência: a54c2a0 introduziu a infraestrutura; o baseline não possui tokens/.
- Decisão: criar fonte, build e consumers tokenizados.
- Motivo inferido: reduzir decisões locais e divergência entre temas.
- Gate atual: build, geração e scans de consumer.

### TDS-002 — Não confundir branches experimentais com história entregue

- Status: aceita nesta reconstrução.
- Evidência: b778703 e fbbb299 não são ancestrais de 22b3b64.
- Decisão: usar ancestralidade Git para a cronologia.
- Consequência: números desses lotes não descrevem automaticamente o HEAD.

### TDS-003 — Camadas explícitas

- Status: aceita.
- Evidência: AGENTS.md e theme-registry.json distinguem reference, system,
  component, public, private/generated e compatibility.
- Decisão: dependência desce da decisão pública para identidade; nunca o
  contrário.
- Gate: registry/generator.

### TDS-004 — Registry como autoridade de contratos

- Status: aceita.
- Evidência: theme-registry.json declara owners, layers, contracts e recipes;
  gen_themes.py o consome.
- Decisão: o gerador não cria uma segunda linguagem semântica.
- Risco atual: metadata ainda incompleta em parte dos contratos.

## Cores, temas e formatos

### TDS-005 — Owner antes do pigmento

- Status: aceita.
- Evidência: pedido original, PLAN.md e grammar atual; correções eliminaram usos
  como banner.info em Button.
- Decisão: escolher entidade, variante, propriedade e estado antes do valor.
- Gate: pares proibidos e auditoria de contracts/consumers.

### TDS-006 — Igualdade de HEX não funde contratos

- Status: aceita.
- Evidência: plan2.md centraliza pigmentos e mantém contratos distintos.
- Decisão: decisões independentes podem apontar para o mesmo primitive.
- Benefício: banner e Button podem divergir depois sem breaking change.

### TDS-007 — Fonte humana compacta em HEX

- Status: aceita após reversão.
- Evidência: theme-color.tokens.json atual tem 136 HEX e zero objetos sRGB.
- Decisão: normal HEX é o formato de autoria deste projeto.
- Motivo: legibilidade e diff; runtime não precisava de objetos.

### TDS-008 — Objetos sRGB na fonte humana

- Status: rejeitada.
- Evidência: conversão de 166 cores elevou o arquivo de 11.889 para 47.878
  bytes e cerca de 1.865 linhas; a alteração foi revertida.
- Motivo da rejeição: custo alto sem ganho semântico ou runtime.
- Alternativa: gerar DTCG estrito separado quando uma integração exigir.

### TDS-009 — DTCG é intercâmbio, não arquitetura

- Status: aceita.
- Evidência: formato oficial define tipos, grupos e aliases, mas não owners ou
  taxonomia de produto.
- Decisão: perfil humano e artefato estrito podem ser separados.
- Gate: não anunciar subset local como validação integral.

### TDS-010 — Tema resolve contratos, consumer não escolhe pigmento

- Status: aceita.
- Evidência: seis arquivos de tema + default, contracts e aliases.
- Decisão: consumer usa contrato estável; cada tema resolve o valor.
- Causa histórica: aliases genéricos aplicavam cores claras no faz-onix.

### TDS-011 — Manifesto de URL estável

- Status: aceita.
- Evidência: templates/base.html carrega themes.css após o CSS principal;
  themes.css importa a arquitetura modular.
- Decisão: consumer não conhece a lista física de temas.

### TDS-012 — Fonte pigmentária única e output modular

- Status: aceita.
- Evidência: primitives.css concentra valores gerados; contracts e temas não
  repetem a autoridade manual.
- Decisão: um valor pode alimentar vários aliases sem duplicação de autoria.

### TDS-013 — Evitar dupla ingestão no Style Dictionary

- Status: aceita após correção.
- Evidência: histórico de style-dictionary.config.json e plan2.md.
- Decisão: cada fonte entra uma vez em uma pipeline.
- Gate: inspeção de fontes + provenance hash.

## API pública, utilities e legado

### TDS-014 — Separar public contracts, utilities e compatibility

- Status: aceita.
- Evidência: manifesto e arquivos gerados atuais.
- Decisão: API pública não se mistura a bridge Tailwind ou nomes legados.
- Consequência: compatibility pode ser medida e removida.

### TDS-015 — Servir tokens não cromáticos

- Status: aceita.
- Evidência: component.tokens.json e stylesheet não cromático importado.
- Decisão: font-size, weight, padding, gap, radius e z-index fazem parte do
  sistema, não só cor.
- Dívida: 20 tokens mecânicos históricos ainda têm descrição de lote.

### TDS-016 — Generated é imutável

- Status: aceita.
- Evidência: gen_themes.py possui modo check e hashes de proveniência.
- Decisão: corrigir fonte/registry/gerador, nunca editar output.

### TDS-017 — Compatibility usa ratchet

- Status: aceita, ainda em curso.
- Evidência: token-consumer-exceptions.json define limites.
- Decisão: legado pode existir, mas não crescer silenciosamente.
- Resíduo: utilities e compatibility continuam volumosos.

### TDS-018 — Exceções são nominais

- Status: aceita.
- Evidência: globs e categorias para logos, arte, email e outros runtimes.
- Decisão: zero unknown e total físico são relatados separadamente.

## Componentes

### TDS-019 — PageHeader é contrato de container + tipografia + espaço

- Status: aceita.
- Evidência: API ds-page-header e 53 elementos h1 no inventário atual.
- Decisão: variantes standard, compact, auth e modificador flush.
- Limite: não criar hero sem callsites que comprovem quarto contexto.

### TDS-020 — Button usa eixos ortogonais

- Status: aceita.
- Evidência: e2662da e recipes atuais.
- Decisão: control, type, tone, size, border, shape, width, content, elevation e
  state são perguntas separadas.

### TDS-021 — Hierarquia e intenção são eixos distintos

- Status: aceita após refactor.
- Evidência: 359cd01.
- Decisão: primary/secondary/tertiary não compartilham enum com
  brand/neutral/danger/warning.

### TDS-022 — Tamanhos carregam geometria e tipografia

- Status: aceita.
- Evidência: component.tokens.json e recipes de Button.
- Decisão: size determina min-height, paddings, gap, icon, font-size,
  line-height e weight.
- Limite: valores exatos foram calibrados para Tengwar, não são universais.

### TDS-023 — Cromático por tema; dimensão compartilhada

- Status: aceita.
- Evidência: f933bad e fonte não cromática separada.
- Decisão: tema altera slots cromáticos; dimensões só divergem com evidência.

### TDS-024 — Metadata não altera pixels

- Status: aceita após regressão.
- Evidência: f771412 tornou ds-button opt-in; classificador é metadata-only.
- Decisão: data-ds-control classifica; classe/componente explícito estiliza.
- Causa: aplicação automática removeu paddings e ampliou IconButtons/tabs.

### TDS-025 — Toda tag button recebe família, não aparência Button

- Status: aceita.
- Evidência: auditoria diferencia button, tab, option e menu-item.
- Decisão: exigir classificação completa, orientar receita por contexto.

### TDS-026 — Toggle versus checkbox é decisão comportamental

- Status: aceita.
- Evidência: recipe Toggle e skill local.
- Decisão: Toggle para efeito binário imediato; checkbox para seleção/submit.

### TDS-027 — Slots de channel item pertencem ao owner

- Status: aceita após regressão visual.
- Evidência: 60c27de.
- Decisão: avatar, plataforma e health/reconnect têm slots próprios; botão
  textual grande não substitui ícone de status.

## Migração e prova

### TDS-028 — Migrar owner por owner, não HEX por HEX

- Status: aceita.
- Evidência: correções pontuais em composer_ai.js e create_landing.html.
- Decisão: semelhança visual não autoriza alias cruzado.

### TDS-029 — Contraste em definição e uso

- Status: aceita.
- Evidência: gerador possui gates de pares; browser cobre composição.
- Decisão: um gate não substitui o outro.

### TDS-030 — Hover sem movimento e foco visível

- Status: aceita.
- Evidência: contratos e regras de componente.
- Decisão: estados preservam geometria; keyboard focus é obrigatório.

### TDS-031 — Evidência é uma matriz finita

- Status: aceita.
- Evidência: manifesto atual registra 224 route shots + 308 interaction shots,
  sete temas e dois viewports.
- Decisão: route × state × theme × viewport substitui a promessa impossível de
  todos os fluxos possíveis.

### TDS-032 — Artefato visual precisa de integridade

- Status: aceita após achado adversarial.
- Evidência: evidência antiga tinha arquivos .png com MIME JPEG e alturas
  divergentes do manifesto; a22fed1 endureceu o harness.
- Decisão: verificar seletor, MIME, dimensões, hash, estado e SHA.

### TDS-033 — Green estreito não prova fechamento app-wide

- Status: aceita nesta auditoria.
- Evidência: testes semânticos podem passar enquanto utilities, metadata ou
  regressões visuais permanecem.
- Decisão: relatório separa cada gate e sua fronteira.

## Dívidas abertas no SHA auditado

- 37/223 contratos sem type explícito;
- 49/223 sem description;
- três nomes com segmentos proibidos pela convenção atual;
- 20 tokens mecânicos históricos com descrição não semântica;
- 2.252 utilities de paleta pelo scanner desta skill;
- compatibility ainda ativa.

Essas dívidas são objeto de ratchet. Não devem ser copiadas para um projeto
novo.
