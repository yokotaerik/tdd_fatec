import pytest
from models import Person, Email
from person_dao import PersonDAO


@pytest.fixture
def dao():
    return PersonDAO()


def email(name="usuario@email.com"):
    return Email(1, name)


# ###region Nome

def test_nome_valido(dao):
    p = Person(1, "Erik Yokota", 25, [email()])
    assert dao.isValidToInclude(p) == []


def test_nome_apenas_uma_parte(dao):
    p = Person(1, "Erik", 25, [email()])
    erros = dao.isValidToInclude(p)
    assert any("2 partes" in e for e in erros)


def test_nome_com_numeros(dao):
    p = Person(1, "Erik Yokota2", 25, [email()])
    erros = dao.isValidToInclude(p)
    assert any("letras" in e for e in erros)


def test_nome_com_caractere_especial(dao):
    p = Person(1, "Erik Yoko@ta", 25, [email()])
    erros = dao.isValidToInclude(p)
    assert any("letras" in e for e in erros)


def test_nome_vazio(dao):
    p = Person(1, "", 25, [email()])
    erros = dao.isValidToInclude(p)
    assert any("2 partes" in e for e in erros)

# ###endregion


# ###region Idade

def test_idade_valida_minima(dao):
    p = Person(1, "Erik Yokota", 1, [email()])
    assert dao.isValidToInclude(p) == []


def test_idade_valida_maxima(dao):
    p = Person(1, "Erik Yokota", 200, [email()])
    assert dao.isValidToInclude(p) == []


def test_idade_zero(dao):
    p = Person(1, "Erik Yokota", 0, [email()])
    erros = dao.isValidToInclude(p)
    assert any("intervalo" in e for e in erros)


def test_idade_negativa(dao):
    p = Person(1, "Erik Yokota", -1, [email()])
    erros = dao.isValidToInclude(p)
    assert any("intervalo" in e for e in erros)


def test_idade_acima_do_limite(dao):
    p = Person(1, "Erik Yokota", 201, [email()])
    erros = dao.isValidToInclude(p)
    assert any("intervalo" in e for e in erros)

# ###endregion


# ###region Email

def test_sem_emails(dao):
    p = Person(1, "Erik Yokota", 25, [])
    erros = dao.isValidToInclude(p)
    assert any("Email" in e for e in erros)


def test_email_formato_valido(dao):
    p = Person(1, "Erik Yokota", 25, [email("a@b.c")])
    assert dao.isValidToInclude(p) == []


def test_email_sem_arroba(dao):
    p = Person(1, "Erik Yokota", 25, [email("emailsemarroba.com")])
    erros = dao.isValidToInclude(p)
    assert any("formato" in e for e in erros)


def test_email_sem_ponto(dao):
    p = Person(1, "Erik Yokota", 25, [email("email@sempontocom")])
    erros = dao.isValidToInclude(p)
    assert any("formato" in e for e in erros)


def test_email_parte_antes_arroba_vazia(dao):
    p = Person(1, "Erik Yokota", 25, [email("@dominio.com")])
    erros = dao.isValidToInclude(p)
    assert any("formato" in e for e in erros)


def test_email_parte_depois_ponto_vazia(dao):
    p = Person(1, "Erik Yokota", 25, [email("usuario@dominio.")])
    erros = dao.isValidToInclude(p)
    assert any("formato" in e for e in erros)


def test_multiplos_emails_validos(dao):
    p = Person(1, "Erik Yokota", 25, [email("a@b.c"), email("x@y.z")])
    assert dao.isValidToInclude(p) == []


def test_multiplos_erros_ao_mesmo_tempo(dao):
    p = Person(1, "Erik", 0, [])
    erros = dao.isValidToInclude(p)
    assert len(erros) >= 3

# ###endregion


# ###region save()

def test_save_pessoa_valida_nao_lanca_excecao(dao):
    p = Person(1, "Erik Yokota", 25, [email()])
    dao.save(p)  # nao deve lancar


def test_save_pessoa_invalida_lanca_value_error(dao):
    p = Person(1, "Erik", 0, [])
    with pytest.raises(ValueError):
        dao.save(p)

# ###endregion
