# Exigir versus orientar

## Pergunta central

Um design system reduz decisões locais, mas não deve apagar decisões de
produto. O gate só deve exigir aquilo que pode ser provado sem adivinhar
contexto.

## Exigir

Exija quando a regra é invariável e mecanicamente verificável:

- todo contrato público tem owner, tipo, descrição e binding;
- todo alias resolve;
- arquivo gerado está sincronizado;
- consumer público não usa primitive proibido;
- receita declarada existe;
- foco é visível;
- contraste satisfaz o patamar adotado;
- exceção possui categoria, motivo e condição de remoção.

## Orientar

Oriente quando o contexto escolhe entre opções válidas:

- primary versus secondary;
- brand versus danger;
- sm versus md;
- PageHeader standard versus compact;
- Toggle versus checkbox;
- contrato system versus component;
- full versus fit.

O sistema deve tornar a escolha explícita, oferecer critérios e exemplos, mas
não escolher pelo desenvolvedor com heurística frágil.

## Teste de uma regra

Pergunte:

1. Existe um caso legítimo que violaria a regra?
2. O gate conhece a intenção ou só o elemento/selector?
3. Bloquear produziria semântica melhor ou apenas conformidade textual?
4. Há uma exceção nominal auditável?

Se o gate não conhece a intenção, ele pode exigir classificação, não aparência.

## Exemplo

Todo elemento button deve declarar sua família comportamental: exigência.
Todo elemento button deve parecer o componente Button: regra errada. Tabs,
options e menu items podem usar a tag button sem pertencer à mesma família
visual.
