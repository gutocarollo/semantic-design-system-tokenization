# Geração de temas

## Arquitetura recomendada

Mantenha um URL estável carregado pela aplicação e divida a implementação:

    themes.css
      -> primitives.css
      -> public-contracts.css
      -> utilities.css
      -> compatibility.css
      -> theme-a.css
      -> theme-b.css

O manifesto pode permanecer estável enquanto cada tema muda isoladamente.

## Fonte única de pigmentos

Centralizar não significa repetir o HEX no contrato e no consumer. Uma
autoridade pigmentária pode alimentar múltiplos contratos semanticamente
distintos por aliases.

O objetivo não é necessariamente um único arquivo gigante; é uma única
autoridade de autoria e um grafo de referências resolvível.

## Responsabilidades do gerador

- validar owners, bindings, temas e aliases;
- emitir output determinístico e ordenado;
- preservar referências quando possível;
- impedir contrato sem resolução em qualquer tema suportado;
- escrever hash de proveniência;
- oferecer modo check sem mutação;
- produzir arquivos separados por responsabilidade.

## O gerador não pode

- criar novos nomes semânticos fora do registry;
- escolher owner por semelhança de pigmento;
- esconder fallback silencioso;
- duplicar a mesma fonte por duas pipelines;
- tornar arquivo generated a fonte de verdade.

## Estilo Dictionary

Verifique a lista exata de fontes. O mesmo arquivo capturado por dois globs pode
produzir colisões ou uma falsa sensação de validação duplicada. Teste a
proveniência, não apenas o exit code.

## Breakeven modular

Com dois ou mais temas, contrato compartilhado + arquivos de resolução tende a
ser superior a copiar um arquivo completo por tema. Ainda assim, meça o custo:
um projeto de um único tema pode não precisar desta divisão.
