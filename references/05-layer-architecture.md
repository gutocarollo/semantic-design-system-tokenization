# Arquitetura em camadas

## 1. Reference / identity

Valores de autoria: pigmentos, família tipográfica, unidades, escalas e
identidade de marca. Podem ser literais. Não são API de consumer.

Exemplo:

    color.identity.ruby.600 = #a3131b

## 2. System / functional

Decisões funcionais reutilizadas por múltiplos owners: canvas, text default,
focus ring, divider e estados globais. Use apenas quando a intenção é realmente
compartilhada.

Exemplo:

    color.system.focus.ring

## 3. Component

Decisões pertencentes a um owner e que podem variar independentemente:

    color.button.brand.primary.background.default
    color.button.brand.primary.background.hover

Nem toda propriedade precisa de um alias de componente. Crie esta camada quando
ela compra independência, clareza ou theming.

## 4. Private / generated / compatibility

- private: detalhe interno sem promessa pública;
- generated: resolução determinística, nunca fonte de autoria;
- compatibility: ponte para consumers legados, com orçamento decrescente.

## Regra de dependência

component pode apontar para system ou reference; system pode apontar para
reference. O inverso é proibido. Compatibility pode apontar para o contrato
novo durante a migração, mas não se torna vocabulário canônico.

## O erro do alias ornamental

Uma cadeia reference → semantic → component sem nenhuma decisão independente
adiciona nomes, não significado. Cada alias deve responder: qual mudança futura
ele permite sem alterar o contrato de outra entidade?
