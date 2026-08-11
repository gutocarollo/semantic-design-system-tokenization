# Semantic Design System Tokenization

Skill para reconstruir, projetar, migrar e provar um design system semântico em
aplicações brownfield.

Ela nasceu da engenharia reversa da tokenização do Tengwar. O objetivo não é
copiar o estado final de um projeto, mas replicar o método de decisão:

- medir o estado anterior antes de criar tokens;
- separar fatos, inferências, decisões e dívidas;
- escolher owner e intenção antes do pigmento;
- manter a fonte humana compacta e legível;
- separar reference, system, component, generated e compatibility;
- modelar componentes por eixos ortogonais;
- migrar consumers sem substituir semântica por igualdade de HEX;
- exigir apenas invariantes verificáveis e orientar escolhas contextuais;
- provar estados reais no navegador com uma matriz finita;
- encerrar com ratchets e limitações explícitas.

## O que ela não é

Esta não é uma biblioteca visual pronta, um gerador de paletas ou um codemod
automático. Ela não transforma todo elemento HTML button em Button, não trata
DTCG como arquitetura de produto e não converte a fonte humana para objetos
sRGB apenas para satisfazer um schema.

DTCG pode ser usado como artefato de intercâmbio gerado. A fonte de autoria pode
continuar em HEX quando legibilidade e manutenção forem requisitos do projeto.

## Como usar

Copie esta pasta para a localização de skills do agente ou mantenha-a como
skill versionada do próprio projeto:

    cp -R semantic-design-system-tokenization \
      <project>/.agents/skills/semantic-design-system-tokenization

Ao usar a skill, leia SKILL.md e siga o fluxo F0–F9. O caminho
<skill-root> abaixo é a pasta que contém esse arquivo.

Inventário mecânico:

    python3 <skill-root>/scripts/audit_design_system.py --root <project>

Comparação com um snapshot pré-tokenização:

    python3 <skill-root>/scripts/audit_design_system.py \
      --root <project> --baseline <snapshot>

Validação do registry:

    python3 <skill-root>/scripts/validate_registry.py \
      <project>/tokens/theme-registry.json --strict-names

Validação da própria skill:

    python3 <skill-root>/scripts/validate_skill.py <skill-root>

Os scripts são read-only. Eles não aplicam codemods nem alteram o projeto
auditado.

## Fluxo F0–F9

| Fase | Pergunta respondida | Saída |
|---|---|---|
| F0 | Qual SHA e qual baseline estão sendo auditados? | âncora Git e snapshots |
| F1 | Onde estão literals, consumers, estados e temas? | inventário mecânico e semântico |
| F2 | O que é fato, inferência, decisão ou hipótese? | decision ledger |
| F3 | Quem é o owner e qual camada possui a decisão? | nomes e arquitetura |
| F4 | Qual fonte humana e qual registry são canônicos? | tokens, contratos e gerador |
| F5 | Quais eixos descrevem cada componente? | recipes e tokens dimensionais |
| F6 | Como migrar sem apagar significado? | lotes por owner e compatibility ratchet |
| F7 | Os estados e contrastes são acessíveis? | gates de definição e uso |
| F8 | Os pixels e interações foram comprovados? | matriz browser com SHA e hashes |
| F9 | O que realmente está concluído? | relatório com resíduos e limitações |

## Button como exemplo

O Button não é um enum plano. A receita compõe:

    control × type × tone × size × border × shape × width × content × elevation × state

type representa hierarquia (primary, secondary, tertiary) e tone representa
intenção (brand, neutral, danger, warning). size deve definir min-height,
padding, gap, tipografia e alvo; border, shape, width, content e elevation
permanecem eixos independentes.

Tabs, options e menu items podem usar a tag HTML button sem receber a aparência
Button. Metadata classifica; opt-in explícito estiliza.

## Conteúdo do pacote

- SKILL.md: contrato de execução e roteamento progressivo.
- references/: 22 referências, incluindo auditoria de baseline, naming,
  DTCG/HEX, registry, Button, PageHeader, Toggle, acessibilidade, evidência,
  falhas e portabilidade.
- templates/: fonte humana, registry, dimensões, exceções, matriz visual,
  ledger e plano de migração.
- examples/: markup bom/ruim, tokens bons/ruins, manifesto, lineage e
  métricas antes/depois do Tengwar.
- scripts/: scanner read-only, validador de registry e validador do pacote.
- manifest.json: versão e proveniência do estudo de caso.

## Estudo de caso: Tengwar

O caso documentado usa o baseline
2261cc9c08c66ac7853eef2e8281aaecb30ff26c e o estado auditado
22b3b64042c225322904486d96c280cb3ef36ec7.

O scanner reproduz estes sinais:

| Métrica | Antes | Atual | Variação |
|---|---:|---:|---:|
| literais cromáticos | 1.022 | 179 | -82,5% |
| arquivos com literais | 91 | 48 | -47,3% |
| utilities de paleta | 2.680 | 2.252 | -16,0% |
| referências var() | 1.864 | 2.740 | +47,0% |
| data-ds-control | 0 | 428 | +428 |

O estudo também registra o que não deve ser copiado: o registry atual ainda
possui 37 contratos sem tipo explícito, 49 sem descrição, três nomes ambíguos,
tokens mecânicos históricos e uma camada compatibility residual.

Leia [references/19-tengwar-case-study.md](references/19-tengwar-case-study.md)
e o [ledger completo](references/21-tengwar-decision-ledger.md) antes de
portar qualquer regra.

## Princípios de encerramento

Uma execução não está concluída apenas porque o build passa. Build, testes,
registry, contraste, ratchets e screenshots respondem perguntas diferentes.

O relatório final deve distinguir:

- comprovado no SHA;
- parcialmente comprovado por fronteira;
- não comprovado por falta de evidência;
- falhou em um gate;
- fora do escopo por exceção nominal;
- dívida conhecida com owner e condição de remoção.

## Referências externas

- [DTCG Design Tokens Format 2025.10](https://www.designtokens.org/TR/2025.10/format/)
- [Style Dictionary formats](https://styledictionary.com/reference/hooks/formats/)
- [Radix Themes Button](https://www.radix-ui.com/themes/docs/components/button)
- [shadcn theming](https://ui.shadcn.com/docs/theming)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## Proveniência

Versão do pacote: 1.0.0.

O método e os anti-exemplos foram reconstruídos a partir do Git, fontes,
relatórios históricos, métricas reexecutadas e evidência visual do Tengwar.
Motivos não registrados no código são explicitamente rotulados como inferência
no ledger.
