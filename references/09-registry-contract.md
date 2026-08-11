# Registry público de contratos

## Finalidade

O registry é a API semântica legível por ferramenta e por modelo. Ele separa a
decisão pública da sintaxe do CSS gerado.

## Campos mínimos de contrato

- name;
- type explícito;
- owner;
- description;
- value ou resolução por tema;
- bindings;
- states, quando aplicável;
- lifecycle: public, deprecated ou compatibility.

Não dependa de tipo herdado para contratos públicos destinados a agentes. A
economia de bytes reduz a auto-compreensão.

## Owners

O registry deve declarar owners antes dos contratos. Cada owner informa:

- responsabilidade;
- anatomias permitidas;
- propriedades;
- estados;
- consumidores de referência.

## Bindings

Binding conecta o contrato à propriedade real:

    background-color
    color
    border-color
    box-shadow
    outline-color

Sem binding, um modelo ainda precisa inferir como aplicar o token.

## Receitas

Receitas descrevem combinações válidas de componente. Elas não substituem
tokens, mas impedem combinações incoerentes.

Exemplo reduzido:

    Button:
      requiredAxes: type, tone, size, border, shape, width, content, elevation
      allowed:
        type: primary, secondary, tertiary
        tone: brand, neutral, danger, warning

## Validação

Use scripts/validate_registry.py. O template em
templates/theme-registry.template.json satisfaz o perfil estrito.

Um registry com todos os aliases resolvendo ainda pode ser semanticamente ruim.
Valide também completude de metadata, ownership e nomes.
