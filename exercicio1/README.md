# Exercício 1 — Triângulo

## Como executar

```bash
cd exercicio1
pytest test_triangulo.py -v --cov=triangulo --cov-report=term-missing
```

## Casos de Teste

| CT   | Entrada    | Esperado   |
|------|------------|------------|
| CT01 | (3, 4, 5)  | ESCALENO   |
| CT02 | (5, 5, 3)  | ISOSCELES  |
| CT03 | (3, 3, 3)  | EQUILATERO |
| CT04 | (5, 5, 3)  | ISOSCELES  |
| CT05 | (5, 3, 5)  | ISOSCELES  |
| CT06 | (3, 5, 5)  | ISOSCELES  |
| CT07 | (0, 4, 3)  | INVALIDO   |
| CT08 | (-1, 4, 3) | INVALIDO   |
| CT09 | (1, 2, 3)  | INVALIDO   |
| CT10 | (3, 1, 2)  | INVALIDO   |
| CT11 | (2, 3, 1)  | INVALIDO   |
| CT12 | (1, 1, 3)  | INVALIDO   |
| CT13 | (3, 1, 1)  | INVALIDO   |
| CT14 | (1, 3, 1)  | INVALIDO   |
| CT15 | (0, 0, 0)  | INVALIDO   |

![Resultado testes](image.png)