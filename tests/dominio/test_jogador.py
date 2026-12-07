from datetime import date

import pytest

from torneio.dominio.jogador import Jogador


@pytest.fixture
def jogador_valido() -> Jogador:
    return Jogador(
        id=1,
        nome="Ana Costa",
        data_nascimento=date(1998, 5, 17),
        rating_fide=1850,
    )


def test_jogador_guarda_dados_obrigatorios(jogador_valido: Jogador) -> None:
    """R-J01: o jogador representa seus dados especificados."""
    assert jogador_valido.id == 1
    assert jogador_valido.nome == "Ana Costa"
    assert jogador_valido.data_nascimento == date(1998, 5, 17)
    assert jogador_valido.rating_fide == 1850


@pytest.mark.parametrize("rating_fide", [0, None, 1850])
def test_aceita_rating_fide_valido(rating_fide: int | None) -> None:
    """R-J02: rating não negativo ou ausente é válido."""
    jogador = Jogador(
        id=1,
        nome="Ana Costa",
        data_nascimento=date(1998, 5, 17),
        rating_fide=rating_fide,
    )

    assert jogador.rating_fide == rating_fide


def test_rejeita_rating_fide_negativo() -> None:
    """R-J02: rating negativo é inválido."""
    with pytest.raises(ValueError):
        Jogador(
            id=1,
            nome="Ana Costa",
            data_nascimento=date(1998, 5, 17),
            rating_fide=-1,
        )


@pytest.mark.parametrize("nome", ["", "   "])
def test_rejeita_nome_vazio_ou_so_com_espacos(nome: str) -> None:
    """R-N01: nome vazio ou composto apenas por espaços é inválido."""
    with pytest.raises(ValueError):
        Jogador(
            id=1,
            nome=nome,
            data_nascimento=date(1998, 5, 17),
            rating_fide=1850,
        )


@pytest.mark.parametrize(
    ("nascimento", "referencia", "idade_esperada"),
    [
        (date(1998, 5, 17), date(2027, 5, 17), 29),
        (date(1998, 5, 17), date(2027, 5, 16), 28),
        (date(2000, 2, 29), date(2027, 2, 28), 26),
        (date(2000, 2, 29), date(2028, 2, 28), 27),
        (date(2000, 2, 29), date(2027, 3, 1), 27),
        (date(2000, 2, 29), date(2028, 2, 29), 28),
        (date(1998, 5, 17), date(1998, 5, 17), 0),
    ],
)
def test_idade_em_casos_de_fronteira(
    nascimento: date,
    referencia: date,
    idade_esperada: int,
) -> None:
    """R-J03, R-J04 e R-J06: idade nos casos de fronteira da especificação."""
    jogador = Jogador(
        id=1,
        nome="Ana Costa",
        data_nascimento=nascimento,
        rating_fide=None,
    )

    assert jogador.idade_em(referencia) == idade_esperada


def test_idade_em_referencia_anterior_ao_nascimento_gera_value_error() -> None:
    """R-J05: referência anterior ao nascimento é rejeitada."""
    jogador = Jogador(
        id=1,
        nome="Ana Costa",
        data_nascimento=date(1998, 5, 17),
        rating_fide=None,
    )

    with pytest.raises(ValueError):
        jogador.idade_em(date(1998, 5, 16))
