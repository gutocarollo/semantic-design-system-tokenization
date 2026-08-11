# PageHeader e Toggle

## PageHeader

Padronize o contrato, não apenas o h1:

- container e alinhamento;
- margem e padding;
- título: size, line-height, weight e tracking;
- subtítulo;
- slot de ações;
- comportamento responsivo.

Variantes devem nascer do inventário. Um conjunto comum:

- standard: rota principal;
- compact: ferramenta densa;
- auth: jornada fora do shell;
- flush: modificador quando o header é a própria barra.

Não invente hero, modal ou settings sem callsites que provem função distinta.

Ao migrar, remova utilities conflitantes do elemento. Uma classe canônica
combinada a text-xl, mb-6 e px-4 legados não padroniza nada.

## Toggle versus checkbox

Use Toggle quando:

- a mudança é binária;
- entra em vigor imediatamente;
- o label descreve estado/capacidade.

Use checkbox quando:

- itens serão enviados juntos;
- há seleção múltipla;
- há consentimento;
- a alteração depende de submit.

## Estados do Toggle

- off;
- off-hover;
- checked;
- checked-hover;
- focus-visible;
- disabled;
- disabled-checked, se possível.

O track, thumb, outline e label possuem owners/bindings explícitos. Não use
button tokens só porque o controle também é clicável.
