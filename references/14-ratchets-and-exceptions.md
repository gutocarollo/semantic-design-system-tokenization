# Ratchets e exceções

## Ratchet

Um ratchet permite que legado existente permaneça temporariamente, mas impede
crescimento.

Para cada categoria registre:

- count atual;
- arquivos;
- limite máximo;
- direção esperada;
- owner;
- data/condição de remoção.

Categorias úteis:

- compatibility refs;
- utilities de paleta;
- literals desconhecidos;
- primitive refs diretas;
- componentes sem receita;
- tokens sem metadata.

## Repo-wide versus fronteira

Defina explicitamente a fronteira:

- runtime público;
- emails;
- vendor;
- migrations;
- fixtures;
- mídia/arte;
- código gerado.

Não chame um gate de repo-wide se ele só percorre templates.

## Exceções nominais

Exceção válida possui:

- glob ou arquivo específico;
- categoria;
- owner;
- motivo;
- tipo de valor permitido;
- condição de remoção.

Exemplos legítimos: logo oficial de plataforma, arte do usuário, HTML de email
sem runtime CSS, vendor imutável.

## Exceção não é conclusão

Zero unknown pode coexistir com dezenas de literals excepcionados. Relate os
dois números. O registry de exceções explica o resíduo; não o elimina.

## Orçamento

O limite deve diminuir em commits de migração. Aumentá-lo exige uma decisão
registrada, não uma atualização automática do baseline.
