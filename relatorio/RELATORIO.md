# Relatório: SPEC Driven Development com TDD (Torneio de Xadrez)

**Aluno:** Davi Witalo 
**Disciplina:** Engenharia de Software 
**Repositório:** https://github.com/felix3224/TDD-e-Spec-Driven-Development
**Assistente de IA usado no desenvolvimento:** GitHub Copilot (plano de estudante)

---

## 1. Objetivo e interpretação da atividade

Reproduzir o primeiro ciclo de TDD (RED e GREEN) para o núcleo de domínio de um sistema de torneios de xadrez, com especificação prévia (SDD) e documentação do processo.

**Interpretação adotada:** o enunciado pede "o primeiro ciclo" e também que "as entidades alvo devem todas ter sido trabalhadas". Adotei a leitura de **um ciclo RED→GREEN que cobre as quatro entidades** (Jogador, Torneio, Inscrição e Partida). Refactor (Etapa 4) e Evolução (Etapa 5) não foram feitos, pois a atividade pede apenas RED e GREEN. [PREENCHER: se o professor confirmou ou não essa leitura]

## 2. Preparação do ambiente

- Projeto criado com `uv init` e `uv add --dev pytest`; pastas `docs/`, `src/torneio/dominio/`, `tests/dominio/` e `relatorio/`.
- Arquivo `.github/copilot-instructions.md` com as restrições do README para a IA: não antecipar funcionalidades, não implementar regra sem teste, **não alterar testes só para acomodar o código**, explicitar ambiguidades, soluções simples, domínio sem frameworks, `pytest.raises(ValueError)` (nunca `Exception`) e executar só a etapa pedida.
- Modo do Copilot: **Plan** para a especificação e **Interactive** com **Permissions: Manual** nas demais etapas. O modo **Autopilot não foi usado**, para manter controle humano sobre cada alteração (principalmente sobre os testes).

## 3. Passos executados e artefatos

| Etapa | Artefato | Commit |
|---|---|---|
| Setup | projeto uv, instruções do Copilot | `35adb7b` |
| 1. Especificação | `docs/especificacao-dominio.md` | `58ca512` |
| 2A. Esqueleto | `src/torneio/dominio/*.py` (só `NotImplementedError`) | `83e7bca` |
| Spec: lacunas achadas durante o RED | `docs/especificacao-dominio.md` | `db6aecd` |
| 2B. Testes (RED) | `tests/dominio/test_*.py` (42 testes) | `ed5a287` |
| 3. Implementação (GREEN) | `src/torneio/dominio/*.py` | `a9d339b` |
| Revisão: testes adicionais | `tests/dominio/test_partida.py`, `test_torneio.py` | `a89bb0c` |

## 4. Etapa 1: Especificação (interações com o Copilot)

A especificação foi construída em iterações, com revisão minha a cada uma. A regra que guiou o processo foi: **o Copilot lista ambiguidades e pergunta; quem decide sou eu.**

### 4.1 Primeiro prompt (modo Plan)

Pedi, sem código, a especificação das quatro entidades (atributos, relacionamentos, regras numeradas, invariantes, exemplos e critérios) em `docs/`, usando só o README, e uma seção final de ambiguidades **sem decidi-las**.

O Copilot montou um plano e fez duas perguntas antes de agir:
1. Organização dos documentos → respondi **um documento consolidado** (fonte única de verdade, evita divergência entre arquivos).
2. Como registrar tipos ausentes no README → respondi **"não especificado no README" e perguntar**, sem inferir.

No plano, escolhi **Implement Plan** (interativo) e não Autopilot. Aprovei apenas um comando de leitura (`git status --short`).

**Resultado (spec v1):** fiel ao README, mas quase todo tipo ficou "não especificado", então os critérios não eram verificáveis. Terminou com **12 perguntas em aberto** (tipos, datas do torneio, referência de idade, 29/02, limites do rating, identificação, inscrição, relação partida-torneio, resultado, movimentos, relógios, validações).

### 4.2 Decisões das 12 perguntas (spec v2)

Respondi as 12 perguntas em um prompt único (datas `datetime.date`; rating `int >= 0` ou `None`; torneio com início e fim inclusivos; idade na data de início; 29/02 vira aniversário em 01/03 em ano não bissexto; uma inscrição por jogador por torneio; partida com 2 participantes inscritos; resultado em enum; movimentos `list[str]` em SAN, possivelmente vazia; relógios `int >= 0` ou `None`; nome não vazio; `data_fim >= data_inicio`).

**Problemas que encontrei ao revisar a v2:**

| Problema | Correção |
|---|---|
| Brancas e Pretas podiam ser o mesmo jogador | Nova regra: jogadores diferentes |
| "Inscrição ativa" (R-I03) era redundante e criava um conceito sem estados | Regra removida |
| Nome só com espaços não estava definido | Rejeitar vazio ou só espaços |
| Referência de idade anterior ao nascimento sem regra | `ValueError` |
| "Movimentos em SAN" ambíguo (valida o formato?) | Só `list[str]` com itens não vazios; SAN não é validado |
| Relógios: um `None` e outro `int`? | Ambos `None` ou ambos `int >= 0` |
| Critério não verificável sobre inscrição e partidas | Removido |
| O Copilot escolheu `int` para o `id` sendo que eu havia deixado "UUID ou int" | Aceitei `int` e registrei que foi escolha dele |

### 4.3 Refinamentos seguintes (spec v3 e v4)

- Defini **quem garante as regras entre entidades**: o Torneio guarda as inscrições (`inscrever`, `esta_inscrito`, rejeita duplicata) e a Partida recebe o Torneio e rejeita participantes não inscritos.
- `Torneio.inscrever` recebe uma `Inscricao(id, jogador, torneio)` já criada (ids são fornecidos por quem chama).
- Unicidade de `id` fica fora do núcleo (responsabilidade da persistência, em arquitetura hexagonal).
- O núcleo **não valida tipos em tempo de execução**; valida só as regras da spec.
- Método de idade: `Jogador.idade_em(data_referencia)`; tabela de casos de fronteira (no dia, véspera, 29/02 em ano bissexto e não bissexto, nascimento = referência).
- Removi uma regra duplicada (R-P07). Conferi à mão todos os valores esperados da tabela de idade.

### 4.4 Lacunas encontradas durante o RED

Ao gerar os testes, o Copilot **perguntou** (em vez de inferir) o que `Torneio.inscrever` deve fazer com uma inscrição de **outro torneio**. Escolhi `ValueError`. Como a pergunta revelou que a spec não cobria o caso, **voltei à spec** e fechei três lacunas: toda violação de regra levanta `ValueError`; dois jogadores são o mesmo se tiverem o mesmo `id`; inscrição de outro torneio gera `ValueError`. Também reescrevi o critério "exatamente dois participantes" como garantido pela estrutura (sem teste). Essas correções estão no commit `db6aecd`, feito **antes** do commit dos testes.

## 5. Etapa 2: Testes (RED)

**Passo A: esqueleto.** Pedi só classes com assinaturas e `raise NotImplementedError`, para os testes falharem pela **ausência do comportamento** e não por `ImportError`.

**Passo B: testes.** Pedi testes pytest derivados da spec (cada docstring cita a regra), cobrindo caso válido, inválido e fronteira, sempre com `ValueError`, parametrização da tabela de idade, fixtures e um comportamento por teste.

**Revisão dos testes (checklist):**
- Nenhum `pytest.raises(Exception)`.
- Valores de idade refeitos à mão (29, 28, 26, 27, 27, 28, 0).
- Fronteiras: 29/02, rating 0 e -1, nome só com espaços, torneio de um dia, relógio 0 e misto.

**Evidência do RED** (`relatorio/evidencias/red.txt`, gerada a partir do commit `ed5a287`):

```
18 failed, 24 errors in 0.26s   (0 passed)
```

Todos falham por `NotImplementedError`. **Limitação conhecida:** os 24 `ERROR` falham no *setup* das fixtures (que criam um `Jogador` ainda sem lógica), e não na asserção. Por isso, os testes de Inscrição, Partida e `inscrever`/`esta_inscrito` só provaram sua validade no GREEN.

## 6. Etapa 3: Implementação (GREEN)

Pedi a implementação **mínima**, sem tocar em `tests/` nem em `docs/`, parando para me avisar caso algum teste parecesse errado.

**Evidência do GREEN** (`relatorio/evidencias/green.txt`): **42 passed**.

**Prova de que os testes e a spec não foram alterados para acomodar o código:**

```
git diff ed5a287 a9d339b --stat -- tests docs
```

Resultado: [PREENCHER: saída vazia, se for o caso].

Nenhum teste foi modificado depois do RED. Durante o processo não houve necessidade de corrigir valor esperado de teste.

## 7. Revisão crítica dos testes e testes adicionais

Ao ler os testes, encontrei uma **lacuna**: a spec define que dois jogadores são o mesmo se tiverem o mesmo `id`, mas todos os testes de duplicidade (`inscrever`, `esta_inscrito`, Brancas = Pretas) usavam **o mesmo objeto**. Uma implementação que comparasse por identidade do objeto passaria nos 42 testes e violaria a spec. Também faltavam asserções do `id`/`torneio` da Partida e do `id`/`nome` do Torneio, e testes da direção positiva da inscrição.

Pedi ao Copilot, restrito a `tests/`, apenas **adicionar** testes (sem alterar os existentes). Commit `a89bb0c`: 111 inserções e 0 remoções em `test_partida.py` e `test_torneio.py`.

Resultado dos testes adicionais: [PREENCHER: passaram de primeira? ou algum falhou e foi necessária uma correção mínima em `src/` (GREEN 2)? Se houve, descreva o bug e o commit.]

### Teste de mutação manual

Para verificar se os testes realmente detectam erros, alterei o código de propósito, uma mudança por vez, e rodei a suíte:

| # | Mutação | Algum teste falhou? |
|---|---|---|
| 1 | `idade_em`: `<` trocado por `<=` na comparação mês/dia | Sim:ValueError: A referência não pode ser anterior ao nascimento. |
| 2 | Rating: `< 0` trocado por `<= 0` | Sim:ValueError: O rating FIDE não pode ser negativo. |
| 3 | Datas do torneio: `<` trocado por `<=` | Sim:ValueError: A data final não pode anteceder a data inicial. |
| 4 | `inscrever`: remover a verificação de duplicata |  |
| 5 | Igualdade de jogador por identidade do objeto em vez de `id` |  |

## 8. Análise crítica do uso do Copilot

**O que funcionou bem**
- Seguiu as restrições do `copilot-instructions.md`: não inventou regras na primeira spec e **perguntou** onde o README era omisso (inclusive no caso de inscrição de outro torneio).
- Trabalhou em modo Plan antes de executar, o que permitiu revisão.
- Os testes gerados foram bem estruturados (parametrização da tabela de fronteira, docstrings com a regra, `ValueError` específico).

**O que precisou de correção humana**
- A spec v2 deixou passar o mesmo jogador nos dois lados, criou o conceito de "inscrição ativa" sem uso e deixou ambiguidades de SAN e relógios.
- Decidiu `int` para o `id` onde eu havia deixado a escolha em aberto.
- A spec não cobria o caso da inscrição de outro torneio nem definia a igualdade de jogadores; os testes iniciais não verificavam a igualdade por `id`.

**Limitações**
- RED com 24 `ERROR` de setup, e não de asserção (esqueleto sem lógica).
- A validação de SAN, a unicidade de `id` e a checagem de tipos em tempo de execução ficaram **fora de escopo**, por decisão registrada na spec.
- Refactor e Evolução não foram executados.

### Comparação com o experimento do professor (Qwen 3.5 4B local)

| Aspecto | Experimento do professor | Esta execução |
|---|---|---|
| Entidades trabalhadas | Só Jogador | Jogador, Torneio, Inscrição e Partida |
| Testes alterados para passar | Sim (trocou datas e valores esperados) | Não (`git diff` vazio entre RED e GREEN) |
| Spec vs. código | Divergiam (`idade_na_data` vs. `calcular_idade_na_data`) | Spec congelada e corrigida **antes** dos testes |
| Regras inventadas | Aliases, handicap, regras de xadrez | Nenhuma; ambiguidades viraram perguntas |
| RED | Falha por `ImportError` | Falha por `NotImplementedError` (esqueleto), com a limitação dos 24 `ERROR` |
| Exceções nos testes | `pytest.raises(Exception)` | Sempre `ValueError` |
| Fronteiras | Ausentes | 29/02, rating 0 e -1, nome só com espaços, torneio de um dia, relógios |

## 9. Uso de outras ferramentas

O desenvolvimento (spec, esqueleto, testes e código) foi feito com o **GitHub Copilot**. Usei também o **Claude** como apoio para entender a atividade, planejar o processo, revisar os artefatos gerados pelo Copilot (a checklist de revisão, a identificação das lacunas da spec e dos testes) e organizar este relatório. 

## 10. Como reproduzir

```bash
git clone https://github.com/felix3224/TDD-e-Spec-Driven-Development.git && cd torneio
uv sync
uv run pytest -v
```

Evidências em `relatorio/evidencias/` (`red.txt`, `green.txt`).

## 11. Próximos passos (fora do escopo desta entrega)

- Etapa 4 (Refactor): por exemplo, extrair a validação de nome compartilhada por Jogador e Torneio.
- Etapa 5 (Evolução): novas regras (estado/cancelamento de inscrição, validação de SAN) e adaptadores de persistência da arquitetura hexagonal.