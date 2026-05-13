import pytest
from funcionario import Funcionario, Cargo


def func(cargo, salario):
    return Funcionario("Joao Silva", "joao@email.com", salario, cargo)


# ###region DESENVOLVEDOR

def test_desenvolvedor_salario_abaixo_3000():
    f = func(Cargo.DESENVOLVEDOR, 2000)
    assert f.calcular_salario_liquido() == 1800.0


def test_desenvolvedor_salario_igual_3000():
    f = func(Cargo.DESENVOLVEDOR, 3000)
    assert f.calcular_salario_liquido() == 2400.0


def test_desenvolvedor_salario_acima_3000():
    f = func(Cargo.DESENVOLVEDOR, 5000)
    assert f.calcular_salario_liquido() == 4000.0

# ###endregion


# ###region DBA

def test_dba_salario_abaixo_2000():
    f = func(Cargo.DBA, 1500)
    assert f.calcular_salario_liquido() == 1275.0


def test_dba_salario_igual_2000():
    f = func(Cargo.DBA, 2000)
    assert f.calcular_salario_liquido() == 1500.0


def test_dba_salario_acima_2000():
    f = func(Cargo.DBA, 3000)
    assert f.calcular_salario_liquido() == 2250.0

# ###endregion


# ###region TESTADOR

def test_testador_salario_abaixo_2000():
    f = func(Cargo.TESTADOR, 1500)
    assert f.calcular_salario_liquido() == 1275.0


def test_testador_salario_igual_2000():
    f = func(Cargo.TESTADOR, 2000)
    assert f.calcular_salario_liquido() == 1500.0


def test_testador_salario_acima_2000():
    f = func(Cargo.TESTADOR, 4000)
    assert f.calcular_salario_liquido() == 3000.0

# ###endregion


# ###region GERENTE

def test_gerente_salario_abaixo_5000():
    f = func(Cargo.GERENTE, 4000)
    assert f.calcular_salario_liquido() == 3200.0


def test_gerente_salario_igual_5000():
    f = func(Cargo.GERENTE, 5000)
    assert f.calcular_salario_liquido() == 3500.0


def test_gerente_salario_acima_5000():
    f = func(Cargo.GERENTE, 8000)
    assert f.calcular_salario_liquido() == 5600.0

# ###endregion


# ###region Cargo inválido

def test_cargo_invalido_lanca_value_error():
    f = Funcionario("Joao Silva", "joao@email.com", 3000, None)
    with pytest.raises((ValueError, AttributeError)):
        f.calcular_salario_liquido()

# ###endregion
