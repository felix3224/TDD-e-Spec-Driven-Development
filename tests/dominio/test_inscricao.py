from datetime import date

import pytest

from torneio.dominio.inscricao import Inscricao
from torneio.dominio.jogador import Jogador
from torneio.dominio.torneio import Torneio


@pytest.fixture
def jogador() -> Jogador:
    return Jogador(
        id=1,
        nome="Ana Costa",
        data_nascimento=date(1998, 5, 17),
        rating_fide=1850,
    )


@pytest.fixture
def torneio() -> Torneio:
    return Torneio(
        id=10,
        nome="Aberto Municipal",
        data_inicio=date(2027, 7, 10),
        data_fim=date(2027, 7, 12),
    )


def test_cria_inscricao_com_id_e_referencias(
    jogador: Jogador,
    torneio: Torneio,
) -> None:
    """R-I01: a inscrição associa o ID fornecido, o jogador e o torneio."""
    inscricao = Inscricao(id=100, jogador=jogador, torneio=torneio)

    assert inscricao.id == 100
    assert inscricao.jogador is jogador
    assert inscricao.torneio is torneio
