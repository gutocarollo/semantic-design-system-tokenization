# Pesquisa de mercado e stack

## Objetivo

Não comece criando um formato, gerador ou componente próprio. Primeiro descubra
o que a stack já oferece e o que pode ser integrado sem importar uma semântica
incompatível.

## Pesquisa mínima

Para cada capacidade, avalie pelo menos uma solução madura e a documentação
oficial:

| Capacidade | Referências iniciais | Pergunta |
|---|---|---|
| formato interoperável | DTCG | precisa ser fonte humana ou output? |
| transformação/build | Style Dictionary | preserva aliases e suporta check determinístico? |
| primitives acessíveis | Radix, React Aria, Headless UI | comportamento pode ser reaproveitado sem impor tema? |
| distribuição de componentes | shadcn e equivalentes da stack | código copiado pode ser refeito com tokens locais? |
| acessibilidade | WCAG/WAI | quais níveis e estados o produto adotará? |
| inspeção visual | Playwright/DevTools | consegue acionar e provar estados reais? |

Pesquise também repositórios maduros da mesma stack, awesome-lists e relatos de
adoção. Registre estrelas, manutenção, licença, data de release, dependências e
custos de migração; popularidade sozinha não decide.

## Integrar sem terceirizar a semântica

Uma biblioteca pode fornecer:

- comportamento acessível;
- focus management;
- portals;
- primitives;
- transformadores;
- harness de browser.

Ela não conhece os owners, temas, intenções e contratos do produto. Use a
infraestrutura madura e mantenha a taxonomia local.

## Evidência do Tengwar

O método adotou:

- formato DTCG como referência de intercâmbio;
- Style Dictionary como ferramenta de build em parte da história;
- eixos ortogonais semelhantes aos de Radix como precedente;
- CSS variables como API runtime.

Também rejeitou copiar o formato estrito de cor para a fonte humana quando isso
adicionou 36 KB e cerca de 1.865 linhas sem benefício de runtime.

## Saída

Registre uma matriz build/buy/adapt:

| capacidade | candidato | adaptar | construir | decisão e dado |
|---|---|---|---|---|

Construir do zero só vence quando nenhuma opção madura atende às restrições
comprovadas.

Referências oficiais de partida:

- https://www.designtokens.org/tr/2025.10/format/
- https://styledictionary.com/reference/hooks/formats/
- https://www.radix-ui.com/themes/docs/components/button
- https://ui.shadcn.com/docs/theming
- https://www.w3.org/TR/WCAG22/
