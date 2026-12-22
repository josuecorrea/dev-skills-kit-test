# feat(calc): adicionar função divide(a, b) com ValueError para b zero

- Card: adicionar função divide(a, b) em calc.py que levanta ValueError quando b é zero
- Branch: agent/adicionar-fun-o-divide-a-b-em-calc-py-qu-1222183244
- Data: 2026-12-22
- Arquitetura: EXISTING
- Veredito: PASS (rodada 1 de 4)

## Problema
O card pedia uma função `divide(a, b)` em `calc.py`. Quando `b` é zero, ela deve levantar `ValueError`. Também pedia testes para o caso normal e para a divisão por zero.

## Decisões

### `divide` devolve `float` (divisão verdadeira, `a / b`)
- **Onde**: `calc.py:10`
- **Motivo**: o card não diz se a divisão é inteira ou não. Escolhi `/`. Os parâmetros continuam `int`, como em `soma` e `multiplica` (`calc.py:1`).
- **Alternativas descartadas**: divisão inteira `//`. Não registrado no plano além disso.
- **Pendente de revisão humana**: sim. É regra de negócio e o tipo de retorno difere do das outras funções.

### Checar `b == 0` antes da operação e levantar `ValueError("divisão por zero")`
- **Onde**: `calc.py:11-12`
- **Motivo**: o card pede `ValueError`. Com a checagem antes, nenhum `ZeroDivisionError` escapa.
- **Alternativas descartadas**: capturar `ZeroDivisionError` e relançar. Não registrado no plano.
- **Pendente de revisão humana**: não. O texto da mensagem é livre e não é testado.

### Sem validação de tipos dos argumentos
- **Onde**: `calc.py:10-13`
- **Motivo**: segue a decisão já tomada para `multiplica` (ver `CLAUDE.md`, Decisões do projeto).
- **Alternativas descartadas**: validar tipos. Fora do escopo do card.
- **Pendente de revisão humana**: não.

### O teste de erro só confere o tipo da exceção
- **Onde**: `test_calc.py:20-22`
- **Motivo**: `pytest.raises(ValueError)` não prende o teste ao texto da mensagem. O caso normal usa `divide(10, 2) == 5`, resultado exato, sem tolerância de float.
- **Alternativas descartadas**: conferir a mensagem com `match=`; comparar floats com `pytest.approx`. Não registrado no plano.
- **Pendente de revisão humana**: não.

## Premissas
- A divisão é a verdadeira (`a / b`), não a inteira.
- A mensagem do erro é `"divisão por zero"`.
- Os tipos dos argumentos não são validados.
- O caso normal do teste usa valores com resultado exato.
- `import pytest` em `test_calc.py` não acrescenta dependência, pois o gate já usa pytest.

## Fora de escopo
- Validação de tipos dos argumentos, por consistência com `soma` e `multiplica`.
