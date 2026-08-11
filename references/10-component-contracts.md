# Contratos de componente

## Comece pelo comportamento

Antes de estilizar, identifique a família:

- Button: dispara ação;
- link: navega;
- tab: muda painel;
- option: seleciona alternativa;
- menu-item: ação dentro de menu;
- Toggle: altera estado binário imediatamente;
- checkbox: participa de seleção/formulário.

A tag HTML ajuda acessibilidade, mas não define sozinha o componente visual.

## Eixos ortogonais

Um eixo é útil quando responde uma pergunta independente:

- type: hierarquia;
- tone: intenção;
- size: densidade/alvo;
- border: intensidade do stroke;
- shape: geometria;
- width: ocupação;
- content: label ou icon;
- elevation: camada;
- state: condição.

Evite enums planos como primary-danger-small-pill-full. A combinação explode e
mistura decisões.

## Tokens dimensionais

Para cada size, defina explicitamente:

- min-height;
- padding-inline;
- padding-block;
- gap;
- icon size;
- font size;
- line height;
- font weight;
- target-size policy.

Um nome como spacing.12 não diz onde aplicar. Prefira dimension.button.md.gap
quando a decisão pertence ao Button.

## Cromático por tema, dimensão compartilhada

Em geral, temas alteram pigmento e contraste, não a geometria. Mantenha
dimensões globais até haver evidência de que um tema precisa divergir.

## Opt-in de aparência

Um classificador pode adicionar data-ds-control para inventário. Só a classe ou
componente explícito ativa a aparência canônica. Isso evita que um codemod
transforme tabs, opções e triggers apenas porque são tags button.
