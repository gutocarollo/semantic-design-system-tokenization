# Evidência visual

## Universo finito

Não prometa todos os fluxos possíveis. Construa um registry finito:

    routes × states × themes × viewports

O registry deve cobrir criticidade, owners alterados e estados suportados.

## Metadados por captura

- SHA;
- dirty paths relevantes;
- URL/route;
- usuário/fixture;
- tema;
- viewport;
- DPR, se relevante;
- estado;
- seletor-alvo;
- ação executada;
- MIME real;
- dimensões;
- hash;
- console/network failures.

## Estados

Para hover, focus, active, menu aberto e modal, a captura deve provar que o
estado foi realmente acionado. Screenshot estático da rota não prova interação.

## Antes/depois

Use a mesma fixture, viewport, tema e estado. Se o baseline não pode mais ser
executado, rotule a comparação como evidência histórica, não replay equivalente.

## Integridade

- Verifique magic bytes; extensão PNG pode esconder JPEG.
- Faça a captura falhar se seletor não existir.
- Não recorte controles de forma que padding e alinhamento fiquem invisíveis.
- Preserve original resolution.
- Registre imagem ausente como falha, não como skip silencioso.

## Cobertura

Um número alto de screenshots pode repetir o mesmo estado. Reporte cobertura
por dimensão, não apenas total bruto.
