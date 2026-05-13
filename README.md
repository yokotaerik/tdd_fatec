# Exercícios Práticos de TDD — FATEC/SJC


**Aluno:** Erik Camara Yokota  
**Linguagem:** Python 3.9  
**Framework de testes:** pytest + pytest-cov  

---

## Estrutura do Projeto

```
tdd/
├── exercicio1/
│   ├── triangulo.py
│   └── test_triangulo.py
├── exercicio2/
│   ├── models.py
│   ├── person_dao.py
│   └── test_person_dao.py
└── exercicio3/
    ├── funcionario.py
    └── test_funcionario.py
```

---

## Exercícios

| Exercício | README | Implementação | Testes |
|-----------|--------|---------------|--------|
| Exercício 1 — Triângulo | [README](exercicio1/README.md) | [triangulo.py](exercicio1/triangulo.py) | [test_triangulo.py](exercicio1/test_triangulo.py) |
| Exercício 2 — Person / PersonDAO | [README](exercicio2/README.md) | [person_dao.py](exercicio2/person_dao.py) · [models.py](exercicio2/models.py) | [test_person_dao.py](exercicio2/test_person_dao.py) |
| Exercício 3 — Calculadora de Salário | [README](exercicio3/README.md) | [funcionario.py](exercicio3/funcionario.py) | [test_funcionario.py](exercicio3/test_funcionario.py) |

---

## Configuração do ambiente

### 1. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 2. Ativar o ambiente virtual

**Windows (PowerShell)**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD)**
```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install pytest pytest-cov
```

---

## Resumo de Cobertura

| Exercício   | Testes | Resultado     | Cobertura |
|-------------|--------|---------------|-----------|
| Exercício 1 | 15     | 15 passed     | **100%**  |
| Exercício 2 | 20     | 20 passed     | **100%**  |
| Exercício 3 | 13     | 13 passed     | **100%**  |
| **Total**   | **48** | **48 passed** | **100%**  |
