# Sistema de Button

## Ordem de decisão

1. control: Button, IconButton ou outra família;
2. type: primary, secondary, tertiary;
3. tone: brand, neutral, danger, warning;
4. size: xs, sm, md, lg, xl;
5. border: none, subtle, strong;
6. shape: compact, standard, soft, pill;
7. width: fit, full;
8. content: label, icon;
9. elevation: flat, raised;
10. state.

## Type não é tone

Type expressa hierarquia. Tone expressa intenção. Destructive não deve ocupar o
mesmo eixo que primary.

Exemplo:

- abrir fluxo de exclusão: secondary + danger;
- confirmar exclusão irreversível: primary + danger;
- salvar fluxo principal: primary + brand;
- cancelar: tertiary + neutral.

## Tamanhos de referência

São ponto de partida, não constantes universais. Meça densidade, fonte e alvo
de toque do projeto.

| size | min-height | padding inline | font | weight | uso |
|---|---:|---:|---:|---:|---|
| xs | 28 px | 8 px | 12 px | 600 | tabela densa |
| sm | 32 px | 12 px | 13 px | 600 | toolbar |
| md | 40 px | 16 px | 14 px | 600 | padrão |
| lg | 48 px | 20 px | 16 px | 600 | CTA |
| xl | 56 px | 24 px | 18 px | 600 | marketing/hero |

Para icon-only, preserve alvo acessível mesmo se o glifo for menor.

## Estados obrigatórios

- default;
- hover sem deslocamento;
- focus-visible;
- active;
- disabled;
- loading quando suportado.

Hover não pode mudar padding, border width total ou posição. Se a borda muda de
intensidade, reserve a geometria em default.

## Markup

Veja examples/button-markup-good.html e examples/button-markup-bad.html.

## Precedente externo

Radix Themes também separa size, variant, color e radius. Isso valida a
ortogonalidade como padrão de mercado, mas a taxonomia local continua sendo
decisão do produto:

https://www.radix-ui.com/themes/docs/components/button
