from enum import Enum


class Cargo(Enum):
    DESENVOLVEDOR = "DESENVOLVEDOR"
    DBA = "DBA"
    TESTADOR = "TESTADOR"
    GERENTE = "GERENTE"


class Funcionario:
    def __init__(self, nome: str, email: str, salario_base: float, cargo: Cargo):
        self.nome = nome
        self.email = email
        self.salario_base = salario_base
        self.cargo = cargo

    def calcular_salario_liquido(self) -> float:
        if self.cargo == Cargo.DESENVOLVEDOR:
            desconto = 0.20 if self.salario_base >= 3000 else 0.10
        elif self.cargo == Cargo.DBA:
            desconto = 0.25 if self.salario_base >= 2000 else 0.15
        elif self.cargo == Cargo.TESTADOR:
            desconto = 0.25 if self.salario_base >= 2000 else 0.15
        elif self.cargo == Cargo.GERENTE:
            desconto = 0.30 if self.salario_base >= 5000 else 0.20
        else:
            raise ValueError(f"Cargo desconhecido: {self.cargo}")

        return round(self.salario_base * (1 - desconto), 2)
