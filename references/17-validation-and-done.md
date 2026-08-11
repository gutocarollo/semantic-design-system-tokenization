# Validação e definição de pronto

## Loop final único

Execute após todas as ondas:

1. fonte e JSON parse;
2. aliases e bindings;
3. registry estrito;
4. gerador em check;
5. build;
6. testes focados;
7. testes amplos;
8. ratchets;
9. contraste;
10. evidência browser;
11. git diff --check;
12. atribuição de dirty paths.

## Gates independentes

Um green não substitui outro:

- build prova compilação;
- teste prova comportamento coberto;
- registry prova estrutura;
- contraste prova pares medidos;
- screenshot prova pixels de um caso;
- static finder prova descoberta, não carregamento correto;
- hash prova identidade, não qualidade.

## Vocabulário do relatório

- comprovado: evidência executada no SHA;
- parcialmente comprovado: fronteira explícita;
- não comprovado: ausência de evidência;
- falhou: gate executado com erro;
- fora do escopo: fronteira nominal;
- dívida: conhecido, aceito temporariamente e com owner.

## Critério de encerramento

O capítulo pode encerrar quando:

- nenhum bloqueador/critical/high definido permanece;
- APIs públicas têm metadata completa;
- novos consumers só entram por contratos;
- compatibilidade não cresce;
- superfícies críticas foram renderizadas;
- resíduos possuem orçamento e plano;
- o relatório não confunde ausência de detecção com ausência física.
