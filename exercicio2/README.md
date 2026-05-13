# Exercício 2 — Person / PersonDAO

## Como executar

```bash
cd exercicio2
pytest test_person_dao.py -v --cov=person_dao --cov=models --cov-report=term-missing
```

## Casos de Teste

| CT   | Descrição                               | Esperado        |
|------|-----------------------------------------|-----------------|
| CT01 | Nome e dados válidos                    | lista vazia     |
| CT02 | Nome com apenas uma parte               | erro de nome    |
| CT03 | Nome com número na segunda parte        | erro de nome    |
| CT04 | Nome com caractere especial             | erro de nome    |
| CT05 | Nome vazio                              | erro de nome    |
| CT06 | Idade mínima válida (1)                 | lista vazia     |
| CT07 | Idade máxima válida (200)               | lista vazia     |
| CT08 | Idade zero                              | erro de idade   |
| CT09 | Idade negativa                          | erro de idade   |
| CT10 | Idade acima do limite (201)             | erro de idade   |
| CT11 | Sem emails associados                   | erro de email   |
| CT12 | Email válido (a@b.c)                    | lista vazia     |
| CT13 | Email sem arroba                        | erro de formato |
| CT14 | Email sem ponto                         | erro de formato |
| CT15 | Parte antes do @ vazia                  | erro de formato |
| CT16 | Parte após o ponto vazia                | erro de formato |
| CT17 | Múltiplos emails válidos                | lista vazia     |
| CT18 | Múltiplos erros simultâneos             | >= 3 erros      |
| CT19 | save() com pessoa válida                | sem exceção     |
| CT20 | save() com pessoa inválida              | ValueError      |


![Resultado testes](image.png)