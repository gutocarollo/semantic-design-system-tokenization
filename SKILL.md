---
name: semantic-design-system-tokenization
description: Reconstrói, projeta, migra e prova um design system semântico em aplicações brownfield. Use para centralizar tokens, criar temas, padronizar PageHeader, Button, Toggle e outros componentes, reduzir hardcodes, construir ratchets e produzir evidência visual auditável sem transformar DTCG, geradores ou classificadores em autoridades semânticas.
---

# Semantic Design System Tokenization

Esta skill replica o método que levou o Tengwar de estilos dispersos a uma
arquitetura de tokens, mas não copia cegamente o seu estado atual. Ela preserva
as decisões que se sustentaram, registra as decisões rejeitadas e obriga a
descobrir no projeto-alvo aquilo que depende de contexto.

## Resultado obrigatório

Ao encerrar uma execução, uma pessoa ou modelo deve conseguir responder com
alta confiança:

1. qual fonte humana é canônica;
2. qual owner possui cada decisão;
3. por que um token existe e onde pode ser usado;
4. quais eixos descrevem cada componente;
5. como cada tema resolve o mesmo contrato;
6. quais consumidores ainda estão em compatibilidade;
7. quais estados e jornadas foram renderizados no mesmo SHA;
8. quais afirmações são fatos, inferências ou decisões de produto.

Se duas interpretações incompatíveis continuarem igualmente plausíveis, a
tokenização ainda não é autoexplicativa.

## O que esta skill não faz

- Não inventa uma paleta ou escala antes de medir o produto existente.
- Não trata o formato DTCG como arquitetura semântica.
- Não converte a fonte de autoria em objetos sRGB só para satisfazer um schema.
- Não chama todo elemento HTML button de componente Button.
- Não cria um token novo para cada seletor ou valor repetido.
- Não considera testes unitários prova de pixels.
- Não declara centralização total enquanto compatibility, literals ou utilities
  residuais estiverem apenas mascarados por exceções.

Para ideação visual greenfield, use uma skill de UI/design. Para migração,
governança e prova brownfield, use esta.

## Autoridades e ordem de decisão

1. Comportamento e intenção do produto.
2. Inventário do código e renderização do SHA fixado.
3. Ledger de decisões e owners.
4. Fonte humana de tokens.
5. Registry público de contratos e receitas.
6. Gerador determinístico.
7. CSS/artefatos gerados.
8. Consumers.
9. Gates e evidência de navegador.

Uma camada inferior nunca deve inventar semântica que não exista nas camadas
superiores. O gerador resolve decisões; não as cria.

Antes de escolher ferramentas, leia
references/00-market-and-stack-research.md. Reaproveite infraestrutura madura,
mas não terceirize a semântica do produto.

## Fluxo obrigatório

### F0 — Fixar o objeto auditado

- Registre repositório, branch, SHA, dirty paths e ambiente.
- Encontre o último marco anterior à infraestrutura de tokens.
- Diferencie commits ancestrais de experimentos em side branches.
- Preserve um snapshot antes/depois reproduzível.

Leia references/01-before-state-audit.md.

### F1 — Inventariar antes de normatizar

- Conte literals, variáveis, utilities, elementos e estados.
- Agrupe por owner e intenção, não só por igualdade de cor.
- Catalogue temas, rotas, componentes, estados, viewports e exceções nominais.
- Registre conflitos visuais reais e também divergências invisíveis no código.

Use scripts/audit_design_system.py e leia
references/02-inventory-and-classification.md.

### F2 — Formular e questionar decisões

Para cada regra proposta, registre:

- evidência;
- hipótese causal;
- alternativas;
- decisão;
- consequência;
- reversibilidade;
- gate que impedirá regressão.

Classifique a regra como universal, contextual ou temporária. Uma regra
contextual não vira MUST global. Leia references/03-decision-ledger.md e
references/04-require-versus-guide.md.

### F3 — Definir camadas, owners e nomes

Use quatro camadas:

1. reference/identity;
2. system/functional;
3. component;
4. private/generated/compatibility.

O nome público começa pela entidade proprietária. Estado vem no fim. Tokens
iguais podem continuar distintos quando representam decisões independentes.
Leia references/05-layer-architecture.md e
references/06-naming-and-ownership.md.

### F4 — Definir autoria, registry e geração

- Mantenha a fonte humana compacta e legível.
- Use HEX normal quando essa é a necessidade de autoria do projeto.
- Gere um artefato DTCG estrito separado se interoperabilidade exigir objetos
  de cor.
- Centralize contratos e receitas em um registry estruturado.
- Preserve aliases na saída quando a ferramenta suportar referências.
- Faça o gerador falhar em alias, binding ou owner ausente.

Leia references/07-authoring-dtcg-and-hex.md,
references/08-theme-generation.md e references/09-registry-contract.md.

### F5 — Modelar componentes por eixos ortogonais

Comece pela família comportamental; depois componha decisões independentes.
Para Button, a matriz de referência é:

control × type × tone × size × border × shape × width × content × elevation × state.

Dimensões compartilhadas podem ser globais; decisões cromáticas resolvem por
tema. Metadata de inventário não pode ativar aparência. Leia
references/10-component-contracts.md,
references/11-button-system.md e
references/12-page-header-toggle.md.

### F6 — Migrar consumers sem apagar significado

- Migre um owner e uma superfície por vez.
- Remova classes conflitantes ao ativar o componente canônico.
- Não faça replace pigmento-por-pigmento entre contextos distintos.
- Classificadores podem adicionar metadata; aparência exige opt-in explícito.
- Compatibilidade é uma ponte com orçamento decrescente.

Leia references/13-consumer-migration.md e
references/14-ratchets-and-exceptions.md.

### F7 — Provar acessibilidade e comportamento

- Valide contraste na definição e no ponto de uso.
- Cubra default, hover, focus-visible, active, disabled e loading quando
  suportados.
- Não use movimento em hover para controles.
- Diferencie Toggle de checkbox pelo comportamento, não pela aparência.

Leia references/15-accessibility-and-states.md.

### F8 — Provar pixels no navegador

Construa uma matriz finita de rotas × estados × temas × viewports. Cada prova
deve guardar SHA, URL, viewport, seletor-alvo, estado, MIME real e hash.
Falha ao atingir o seletor ou o estado é falha da captura.

Leia references/16-visual-evidence.md.

### F9 — Fechar sem exagerar

Rode, no fim, o loop completo:

1. geração em modo check;
2. validação estrutural;
3. build;
4. testes;
5. auditoria de consumers;
6. contraste;
7. matriz visual;
8. diff e dirty-path attribution.

Reporte separadamente: concluído, compatibilidade residual, exceções nominais,
falhas fora do escopo e ausência de prova. Leia
references/17-validation-and-done.md e references/18-failure-catalog.md.

## MUST versus SHOULD

MUST bloqueia apenas quando há uma propriedade invariável e verificável:
owner válido, binding existente, metadata completa, referência resolvível,
contraste mínimo adotado, estado obrigatório ou ausência de hardcode em uma
fronteira definida.

SHOULD orienta decisões que dependem do contexto: tamanho do botão, hierarquia,
density, variante do header, necessidade de um contrato componente ou escolha
entre Toggle e checkbox.

Nunca transforme uma preferência histórica do projeto-doador em lei universal.

## Artefatos mínimos

- snapshot e relatório antes/depois;
- ledger de decisões;
- fonte humana;
- registry de owners, contratos e receitas;
- gerador e manifesto estável;
- inventário de exceções;
- gates com baseline/ratchet;
- matriz de evidência visual;
- relatório final com limitações;
- plano de remoção da camada compatibility.

Templates prontos estão em templates/. Exemplos bons e ruins estão em
examples/. O estudo de caso completo do Tengwar está em
references/19-tengwar-case-study.md, com o ledger completo em
references/21-tengwar-decision-ledger.md. O roteiro para outro repositório está
em references/20-porting-playbook.md.

## Comandos da skill

Inventário atual:

    python3 <skill-root>/scripts/audit_design_system.py --root .

Comparação com snapshot:

    python3 <skill-root>/scripts/audit_design_system.py \
      --root . --baseline /path/to/pre-tokenization

Validar um registry:

    python3 <skill-root>/scripts/validate_registry.py path/to/theme-registry.json

Validar o pacote:

    python3 <skill-root>/scripts/validate_skill.py <skill-root>

Substitua <skill-root> pela pasta que contém este SKILL.md. Os scripts são
read-only por padrão. Não aplique codemod sem um plano de owners e uma prova de
navegador.
