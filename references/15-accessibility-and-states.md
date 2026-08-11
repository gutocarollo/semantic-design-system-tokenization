# Acessibilidade e estados

## Contraste em dois pontos

1. definição: cada par foreground/background previsto pela receita;
2. uso: a composição real no DOM, inclusive overlays, opacity e ancestors.

Validar só o token não prova o pixel final. Validar só uma página não prova
todos os temas.

## Patamares

WCAG 2.2 exige, em geral, 4.5:1 para texto normal e 3:1 para texto grande.
Contraste de componentes e estados deve seguir os critérios aplicáveis e a
política do produto. Documente quando um gate adota nível superior ao mínimo.

Referências:

- https://www.w3.org/TR/WCAG22/
- https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html

## Focus

Não remova outline sem substituto visível. Capture focus-visible por teclado,
não apenas aplicando classe artificial. O anel precisa contrastar com áreas
adjacentes.

## Hover

Hover de controle não deve mover o elemento. Evite translate, mudança de
border-width e alteração de padding. Mudanças cromáticas, sombra ou outline
preservando geometria são aceitáveis.

## Disabled

Disabled não é apenas baixa opacidade:

- não dispara ação;
- expõe semântica adequada;
- mantém legibilidade suficiente;
- não apresenta hover enganoso.

## Loading

Preserve largura para evitar layout shift, comunique progresso e impeça duplo
submit. Se o componente não suporta loading, não prometa cobertura desse estado.
