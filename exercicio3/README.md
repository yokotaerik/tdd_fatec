# Exercício 3 — Calculadora de Salário

## Como executar

```bash
cd exercicio3
pytest test_funcionario.py -v --cov=funcionario --cov-report=term-missing
```

## Casos de Teste

| CT   | Cargo         | Salário Base | Esperado            |
|------|---------------|--------------|---------------------|
| CT01 | DESENVOLVEDOR | R$ 2.000     | R$ 1.800,00 (10%)   |
| CT02 | DESENVOLVEDOR | R$ 3.000     | R$ 2.400,00 (20%)   |
| CT03 | DESENVOLVEDOR | R$ 5.000     | R$ 4.000,00 (20%)   |
| CT04 | DBA           | R$ 1.500     | R$ 1.275,00 (15%)   |
| CT05 | DBA           | R$ 2.000     | R$ 1.500,00 (25%)   |
| CT06 | DBA           | R$ 3.000     | R$ 2.250,00 (25%)   |
| CT07 | TESTADOR      | R$ 1.500     | R$ 1.275,00 (15%)   |
| CT08 | TESTADOR      | R$ 2.000     | R$ 1.500,00 (25%)   |
| CT09 | TESTADOR      | R$ 4.000     | R$ 3.000,00 (25%)   |
| CT10 | GERENTE       | R$ 4.000     | R$ 3.200,00 (20%)   |
| CT11 | GERENTE       | R$ 5.000     | R$ 3.500,00 (30%)   |
| CT12 | GERENTE       | R$ 8.000     | R$ 5.600,00 (30%)   |
| CT13 | Cargo inválido| R$ 3.000     | ValueError          |

![Resultado testes](image.png)