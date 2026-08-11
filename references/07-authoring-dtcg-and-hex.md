# Fonte humana, DTCG e HEX

## Decisão

DTCG é um formato de intercâmbio. Ele define representação, grupos, tipos e
aliases; não escolhe a arquitetura semântica do produto.

Se o projeto valoriza uma fonte humana compacta, cores em HEX normal podem ser
o formato canônico de autoria. Quando uma integração exige DTCG estrito para
color, gere um artefato separado com colorSpace e components.

## Dois artefatos, duas responsabilidades

### Fonte de autoria

- pequena;
- legível em diff;
- nomes e descrições semânticos;
- HEX quando apropriado;
- aliases claros;
- editada por humanos.

### Artefato de intercâmbio

- gerado;
- validado contra a versão declarada do schema;
- pode usar objetos de cor sRGB;
- não deve ser editado;
- possui hash/proveniência da fonte.

## Por que não converter mecanicamente a fonte

A conversão aumenta ruído e custo de revisão sem melhorar a semântica. No caso
Tengwar, 166 cores foram transformadas em objetos sRGB, elevando a fonte de
11.889 para 47.878 bytes e adicionando cerca de 1.865 linhas. O runtime não
consumia esse formato. A decisão foi revertida.

## Honestidade de validação

Um validador local que verifica campos selecionados deve se chamar validação de
perfil ou subset. Só declare conformidade integral quando o schema oficial
correspondente for realmente executado e todas as extensões forem tratadas.

## Aliases

Preserve aliases na saída quando possível. Resolver tudo para literals apaga a
relação entre decisão e identidade e torna o diff menos informativo.

Referências oficiais:

- DTCG Design Tokens Format 2025.10
  https://www.designtokens.org/tr/2025.10/format/
- Style Dictionary formats e outputReferences
  https://styledictionary.com/reference/hooks/formats/
