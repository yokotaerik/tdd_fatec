import pytest
from triangulo import Triangulo


@pytest.fixture
def t():
    return Triangulo()


# ###region Triângulos válidos

# CT01 - Triângulo escaleno válido
def test_escaleno_valido(t):
    assert t.classificar(3, 4, 5) == Triangulo.ESCALENO


# CT02 - Triângulo isósceles válido
def test_isosceles_valido(t):
    assert t.classificar(5, 5, 3) == Triangulo.ISOSCELES


# CT03 - Triângulo equilátero válido
def test_equilatero_valido(t):
    assert t.classificar(3, 3, 3) == Triangulo.EQUILATERO


# CT04, CT05, CT06 - Isósceles válido com permutação dos valores
def test_isosceles_permutacao_ab(t):
    assert t.classificar(5, 5, 3) == Triangulo.ISOSCELES


def test_isosceles_permutacao_ac(t):
    assert t.classificar(5, 3, 5) == Triangulo.ISOSCELES


def test_isosceles_permutacao_bc(t):
    assert t.classificar(3, 5, 5) == Triangulo.ISOSCELES

# ###endregion


# ###region Triângulos inválidos

# CT07 - Um valor zero
def test_um_valor_zero(t):
    assert t.classificar(0, 4, 3) == Triangulo.INVALIDO


# CT08 - Um valor negativo
def test_um_valor_negativo(t):
    assert t.classificar(-1, 4, 3) == Triangulo.INVALIDO


# CT09 - A soma de 2 lados é igual ao terceiro lado (a + b == c)
def test_soma_igual_terceiro_ab_c(t):
    assert t.classificar(1, 2, 3) == Triangulo.INVALIDO


# CT10, CT11 - Permutações do CT09
def test_soma_igual_terceiro_ac_b(t):
    assert t.classificar(3, 1, 2) == Triangulo.INVALIDO


def test_soma_igual_terceiro_bc_a(t):
    assert t.classificar(2, 3, 1) == Triangulo.INVALIDO


# CT12 - A soma de 2 lados é menor que o terceiro lado
def test_soma_menor_terceiro(t):
    assert t.classificar(1, 1, 3) == Triangulo.INVALIDO


# CT13, CT14 - Permutações do CT12
def test_soma_menor_terceiro_permutacao_1(t):
    assert t.classificar(3, 1, 1) == Triangulo.INVALIDO


def test_soma_menor_terceiro_permutacao_2(t):
    assert t.classificar(1, 3, 1) == Triangulo.INVALIDO


# CT15 - Os três valores iguais a zero
def test_tres_valores_zero(t):
    assert t.classificar(0, 0, 0) == Triangulo.INVALIDO

# ###endregion
