# Ledger de decisões

## Estrutura

Cada decisão relevante deve conter:

- ID estável;
- problema observável;
- dados;
- alternativas;
- decisão;
- motivo;
- efeitos colaterais;
- reversibilidade;
- escopo: universal, contextual ou temporário;
- gate;
- status: proposta, aceita, rejeitada, substituída.

Use templates/decision-ledger.template.md.

## Engenharia reversa responsável

Há três níveis de certeza:

1. fato: diretamente verificável em Git, código, artefato ou navegador;
2. inferência forte: explica múltiplos fatos e não conflita com evidência;
3. hipótese: plausível, mas ainda requer confirmação.

Não promova uma hipótese a decisão histórica. Quando o motivo não estiver
registrado, diga que ele foi inferido.

## Decisões rejeitadas também são arquitetura

Registre tentativas abandonadas, por exemplo:

- fonte humana convertida mecanicamente para formato verboso;
- aliases genéricos compartilhados entre temas incompatíveis;
- classificador de metadata ativando aparência;
- replace por pigmento entre owners;
- validação parcial anunciada como schema oficial integral;
- screenshot sem estado-alvo realmente acionado.

Sem esse registro, outro projeto repetirá o erro porque só vê o estado final.

## Gate de qualidade do ledger

Uma decisão não está fechada se não houver:

- pelo menos uma evidência auditável;
- consequência prática;
- alternativa descartada;
- regra de reavaliação;
- owner da manutenção.
