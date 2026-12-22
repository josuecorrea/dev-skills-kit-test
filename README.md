# calc

## O que esta pasta faz
Módulo Python plano com funções de cálculo. Cada função é pura, recebe inteiros e devolve um inteiro. Não há pacotes nem camadas.

## Arquivos
- `calc.py` — funções `soma(a, b)` e `multiplica(a, b)`.
- `test_calc.py` — testes pytest das funções de `calc.py`.

## Testes
- `test_soma`: verifica que 2 + 3 dá 5.
- `test_multiplica`: verifica que 3 x 4 dá 12.

## Como rodar os testes
- `pytest`
- Gate completo (formatação, lint e testes): `scripts/gate.sh`

## Decisões locais
- `multiplica` só faz `a * b`, sem validar tipos, igual a `soma`. Ver [Decisões do projeto](CLAUDE.md#decisões-do-projeto).
