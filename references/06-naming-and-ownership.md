# Nomes e ownership

## Gramática recomendada

Para contratos de componente:

    category.owner.variant.anatomy.property.state

Nem todos os segmentos são obrigatórios, mas a ordem deve ser estável. A
entidade vem antes da aparência.

Exemplos:

- color.button.brand.primary.background.default
- color.button.danger.secondary.border.hover
- dimension.button.md.height
- typography.page-header.standard.title
- color.field.invalid.border

## Perguntas que o nome deve responder

1. Que tipo de decisão é esta?
2. Quem é o owner?
3. Qual variante ou intenção?
4. Que anatomia/propriedade controla?
5. Em qual estado?

Um modelo não deveria precisar abrir o HEX para escolher o token.

## Estados

Use um vocabulário pequeno e comportamental:

- default;
- hover;
- focus-visible;
- active/pressed;
- selected/checked;
- disabled;
- loading;
- invalid;
- success;
- warning.

Não crie sinônimos locais como hover-active ou on-hover sem necessidade.

## Termos suspeitos

surface, content, label, foreground, generic e semantic podem ser válidos como
anatomia em contextos específicos, mas são owners fracos. Se aparecerem no
início do nome, exija uma justificativa: que entidade tomará a decisão?

## Igualdade de valor não implica igualdade de contrato

button.danger.background e banner.error.background podem resolver para o mesmo
pigmento hoje. Fundi-los acopla duas decisões. Mantenha contratos separados se
podem divergir sem que o produto esteja inconsistente.

## Descrição

Todo contrato público deve explicar:

- onde usar;
- onde não usar;
- estado;
- relação com a receita/componente.

Repetir o nome em prosa não conta como descrição.
