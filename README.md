# calc

## O que esta pasta faz
Módulo Python plano com funções de cálculo. Cada função é pura e recebe inteiros. `soma` e `multiplica` devolvem inteiro; `divide` devolve `float`. Não há pacotes nem camadas.

## Arquivos
- `calc.py` — funções `soma(a, b)`, `multiplica(a, b)` e `divide(a, b)`. `divide` levanta `ValueError` quando `b` é zero.
- `test_calc.py` — testes pytest das funções de `calc.py`.

## Testes
- `test_soma`: verifica que 2 + 3 dá 5.
- `test_multiplica`: verifica que 3 x 4 dá 12.
- `test_divide`: verifica que 10 dividido por 2 dá 5.
- `test_divide_por_zero`: verifica que dividir 1 por 0 levanta `ValueError` (e não `ZeroDivisionError`).

## Como rodar os testes
- `pytest`
- Gate completo (formatação, lint e testes): `scripts/gate.sh`

## Decisões locais
- `multiplica` só faz `a * b`, sem validar tipos, igual a `soma`. Ver [Decisões do projeto](CLAUDE.md#decisões-do-projeto).
- `divide` usa divisão verdadeira (`float`) e checa `b == 0` antes de dividir. Ver [decisões desta entrega](docs/decisoes/2026-12-22-adicionar-fun-o-divide-a-b-em-calc-py-qu.md).
