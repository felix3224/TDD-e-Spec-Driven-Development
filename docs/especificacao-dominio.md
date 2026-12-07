# Especificação do domínio

Este documento consolida as decisões da etapa de especificação. Os tipos e regras abaixo são as decisões fornecidas para Jogador, Torneio, Inscrição e Partida; não representam uma implementação.

## Convenções gerais

- **R-ID01 — Identificação:** cada entidade exige apenas um `id` inteiro (`int`); garantir unicidade é responsabilidade da persistência e está fora do escopo do núcleo e dos testes atuais.
- **R-N01 — Nome:** rejeitar nomes que sejam string vazia (`""`) ou contenham somente espaços.
- **R-TYPE01 — Validação de tipos:** o núcleo não valida tipos em tempo de execução; valida apenas as regras listadas nesta especificação.
- Toda violação de uma regra desta especificação gera `ValueError`.
- Dois Jogadores são o mesmo jogador se tiverem o mesmo `id`. Essa igualdade vale para duplicidade de inscrição, `esta_inscrito` e para Brancas e Pretas serem diferentes.

## Jogador

### Atributos e tipos

| Atributo | Tipo e restrições |
|---|---|
| `id` | `int` |
| `nome` | `str`, não pode ser vazio nem conter somente espaços |
| `data_nascimento` | `datetime.date` |
| `rating_fide` | `int >= 0` ou `None` se o jogador não tiver rating |

### Relacionamentos

- Um jogador pode ser inscrito em um torneio por meio de uma Inscrição.
- Um jogador pode participar de uma Partida como Brancas ou Pretas.
- A idade é calculada em relação à data de início do torneio.

### Regras e invariantes

- **R-J01 — Dados do jogador:** representar `id`, nome, data de nascimento e rating FIDE.
- **R-J02 — Rating FIDE:** o rating, quando informado, é inteiro não negativo; `None` representa a ausência de rating.
- **R-J03 — Idade no torneio:** calcular a idade do jogador na data de início do torneio.
- **R-J04 — Aniversário em 29/02:** em ano não bissexto, considerar o aniversário completado em 01/03.
- **R-J05 — Data de referência anterior ao nascimento:** se a data de referência for anterior à data de nascimento, o cálculo da idade gera `ValueError`.
- **R-J06 — Método de cálculo:** `Jogador.idade_em(data_referencia)` calcula a idade na data indicada.

### Casos de fronteira para idade

| Nascimento | Referência | Idade esperada |
|---|---|---|
| 17/05/1998 | 17/05/2027 | 29 (no dia) |
| 17/05/1998 | 16/05/2027 | 28 (véspera) |
| 29/02/2000 | 28/02/2027 | 26 |
| 29/02/2000 | 28/02/2028 | 27 |
| 29/02/2000 | 01/03/2027 | 27 |
| 29/02/2000 | 29/02/2028 | 28 (ano bissexto) |
| 17/05/1998 | 17/05/1998 | 0 (nascimento = referência) |

### Exemplo

Jogador `id=1`, nome “Ana Costa”, nascida em 17/05/1998, rating FIDE `1850`. Para um jogador sem rating, `rating_fide=None` é válido.

### Critérios de aceitação

- É possível representar um jogador com `id` inteiro, nome não vazio nem composto somente por espaços e `data_nascimento` do tipo `datetime.date`.
- Rating `0` e `None` são aceitos; valores negativos não são aceitos.
- Para nascimento em 29/02, a idade aumenta em 01/03 nos anos não bissextos.
- Uma data de referência anterior ao nascimento gera `ValueError`.
- `Jogador.idade_em(data_referencia)` calcula a idade na referência informada.

## Torneio

### Atributos e tipos

| Atributo | Tipo e restrições |
|---|---|
| `id` | `int` |
| `nome` | `str`, não pode ser vazio nem conter somente espaços |
| `data_inicio` | `datetime.date` |
| `data_fim` | `datetime.date`, maior ou igual a `data_inicio` |

### Relacionamentos

- Um Torneio pode ter Inscrições de jogadores.
- O Torneio guarda as inscrições e oferece as operações `inscrever` e `esta_inscrito`. `inscrever` recebe uma `Inscricao(id, jogador, torneio)` já criada, com o ID fornecido por quem chama, rejeita duplicata do mesmo jogador e gera `ValueError` se `inscricao.torneio` não for o próprio Torneio.
- Uma Partida pertence a um Torneio.
- A data de início do torneio é a referência para calcular a idade dos jogadores.

### Regras e invariantes

- **R-T01 — Período do torneio:** as datas de início e fim são `datetime.date`; o intervalo é inclusivo.
- **R-T02 — Ordem das datas:** `data_fim >= data_inicio`.
- **R-T03 — Referência para idade:** a idade no torneio é `jogador.idade_em(torneio.data_inicio)`.
- **R-T04 — Responsabilidade pelas inscrições:** o Torneio guarda as inscrições, permite inscrever e verificar se um jogador está inscrito, e `inscrever` rejeita duplicata do mesmo jogador com `ValueError`.

### Exemplo

Torneio `id=10`, nome “Aberto Municipal”, de 10/07/2027 a 12/07/2027, incluindo os dois dias.

### Critérios de aceitação

- É possível representar torneio com `id` inteiro, nome não vazio nem composto somente por espaços e datas de início e fim.
- O período de um torneio de um único dia é válido quando início e fim são iguais.
- Uma data final anterior à data inicial é rejeitada.
- O cálculo da idade no torneio usa `jogador.idade_em(torneio.data_inicio)`.
- O Torneio guarda suas inscrições; `inscrever` recebe uma `Inscricao` já criada, rejeita duplicata ou uma inscrição vinculada a outro Torneio com `ValueError`, e `esta_inscrito` permite verificar a inscrição de um jogador.

## Inscrição

### Atributos e tipos

| Atributo | Tipo e restrições |
|---|---|
| `id` | `int`, fornecido por quem chama |
| Jogador | Referência a um Jogador |
| Torneio | Referência a um Torneio |

### Relacionamentos

- Cada Inscrição associa um jogador a um torneio.
- A Inscrição identifica a participação do jogador no torneio para fins de registro de partidas.

### Regras e invariantes

- **R-I01 — Inscrição:** é possível inscrever um jogador em um torneio.
- **R-I02 — Sem duplicidade:** `Torneio.inscrever` recebe uma `Inscricao(id, jogador, torneio)` já criada e rejeita duplicata do mesmo jogador no torneio com `ValueError`.

### Exemplo

Quem chama cria a Inscrição `id=100`, associando a Jogadora `id=1` ao Torneio `id=10`, e a fornece a `Torneio.inscrever`. Fornecer outra Inscrição do mesmo jogador para esse torneio causa `ValueError`.

### Critérios de aceitação

- É possível registrar a associação entre um jogador e um torneio.
- O ID da Inscrição é fornecido por quem chama.
- Fornecer uma segunda inscrição do mesmo jogador para o mesmo torneio a `Torneio.inscrever` gera `ValueError`.

## Partida

### Atributos e tipos

| Atributo | Tipo e restrições |
|---|---|
| `id` | `int` |
| Torneio | Referência ao Torneio a que pertence |
| Brancas | Referência a um Jogador inscrito no torneio |
| Pretas | Referência a um Jogador inscrito no torneio |
| `resultado` | Enum: `BRANCAS`, `PRETAS` ou `EMPATE` |
| `movimentos` | `list[str]`; pode ser vazia e cada item deve ser não vazio |
| `relogio_brancas` | `int >= 0` ou `None`, sujeito à regra conjunta dos relógios |
| `relogio_pretas` | `int >= 0` ou `None`, sujeito à regra conjunta dos relógios |

### Relacionamentos

- Cada Partida pertence a um Torneio.
- Cada Partida tem exatamente dois participantes: um jogador de Brancas e um jogador de Pretas.
- Ambos os jogadores precisam estar inscritos no torneio da partida.

### Regras e invariantes

- **R-P01 — Participantes:** uma partida tem exatamente dois participantes, Brancas e Pretas.
- **R-P02 — Inscrição dos participantes:** a Partida recebe o Torneio e rejeita Brancas ou Pretas se não estiverem inscritos nele.
- **R-P03 — Resultado:** `BRANCAS` representa `1-0`, `PRETAS` representa `0-1` e `EMPATE` representa `1/2-1/2`.
- **R-P04 — Movimentos:** movimentos são uma lista de strings; cada item deve ser não vazio, mas a especificação não exige validação do formato SAN. A lista pode ser vazia, por exemplo, em uma vitória por W.O.
- **R-P05 — Relógios:** `relogio_brancas` e `relogio_pretas` devem ser ambos `None` ou ambos inteiros não negativos, em segundos.
- **R-P06 — Participantes distintos:** Brancas e Pretas devem ter `id` diferentes.

### Exemplo

Partida `id=501` do Torneio `id=10`, com Ana (`id=1`) de Brancas e Bruno (`id=2`) de Pretas, jogadores diferentes e ambos inscritos no torneio. Resultado `BRANCAS` (`1-0`), movimentos `["e4", "e5"]`, `relogio_brancas=754` e `relogio_pretas=630`. Em uma vitória por W.O., `movimentos=[]` é válido; se os relógios não forem informados, ambos são `None`.

### Critérios de aceitação

- A quantidade de participantes é garantida pela estrutura (campos Brancas e Pretas obrigatórios); não requer teste.
- Cada participante ocupa exatamente um dos papéis: Brancas ou Pretas; devem ser jogadores diferentes e ambos inscritos no torneio da partida.
- Os três valores de resultado correspondem aos placares especificados.
- Uma lista de movimentos vazia é aceita; cada item de uma lista não vazia é uma string não vazia. Não é exigida validação de SAN.
- Os relógios são aceitos quando ambos são `None` ou ambos são inteiros não negativos; combinações mistas e valores negativos não são aceitos.
