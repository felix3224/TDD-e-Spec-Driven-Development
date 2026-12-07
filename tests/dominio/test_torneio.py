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


@pytest.fixture
def outro_torneio() -> Torneio:
    return Torneio(
        id=11,
        nome="Torneio Regional",
        data_inicio=date(2027, 8, 1),
        data_fim=date(2027, 8, 1),
    )


def test_aceita_torneio_com_periodo_valido(torneio: Torneio) -> None:
    """R-T01 e R-T02: datas em ordem formam um período válido."""
    assert torneio.data_inicio == date(2027, 7, 10)
    assert torneio.data_fim == date(2027, 7, 12)


def test_aceita_datas_iguais() -> None:
    """R-T01 e R-T02: um torneio de um dia tem início e fim iguais."""
    torneio_de_um_dia = Torneio(
        id=10,
        nome="Aberto Municipal",
        data_inicio=date(2027, 7, 10),
        data_fim=date(2027, 7, 10),
    )

    assert torneio_de_um_dia.data_inicio == torneio_de_um_dia.data_fim


def test_rejeita_data_fim_anterior_a_data_inicio() -> None:
    """R-T02: data final anterior à inicial é inválida."""
    with pytest.raises(ValueError):
        Torneio(
            id=10,
            nome="Aberto Municipal",
            data_inicio=date(2027, 7, 12),
            data_fim=date(2027, 7, 10),
        )


@pytest.mark.parametrize("nome", ["", "   "])
def test_rejeita_nome_vazio_ou_so_com_espacos(nome: str) -> None:
    """R-N01: nome vazio ou composto apenas por espaços é inválido."""
    with pytest.raises(ValueError):
        Torneio(
            id=10,
            nome=nome,
            data_inicio=date(2027, 7, 10),
            data_fim=date(2027, 7, 12),
        )


def test_esta_inscrito_retorna_verdadeiro_para_jogador_inscrito(
    torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-T04: o Torneio reconhece um jogador após inscrevê-lo."""
    torneio.inscrever(Inscricao(id=100, jogador=jogador, torneio=torneio))

    assert torneio.esta_inscrito(jogador) is True


def test_esta_inscrito_retorna_falso_para_jogador_nao_inscrito(
    torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-T04: o Torneio informa que um jogador não inscrito está ausente."""
    assert torneio.esta_inscrito(jogador) is False


def test_inscrever_rejeita_jogador_duplicado(
    torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-T04 e R-I02: duplicar a inscrição do jogador gera ValueError."""
    torneio.inscrever(Inscricao(id=100, jogador=jogador, torneio=torneio))

    with pytest.raises(ValueError):
        torneio.inscrever(Inscricao(id=101, jogador=jogador, torneio=torneio))


def test_inscrever_rejeita_inscricao_de_outro_torneio(
    torneio: Torneio,
    outro_torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-T04: inscrição vinculada a outro torneio é rejeitada."""
    inscricao = Inscricao(id=100, jogador=jogador, torneio=outro_torneio)

    with pytest.raises(ValueError):
        torneio.inscrever(inscricao)


def test_inscrever_rejeita_outro_objeto_jogador_com_mesmo_id(
    torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-I02 e convenção de igualdade por id: jogador com mesmo id é duplicata."""
    torneio.inscrever(Inscricao(id=100, jogador=jogador, torneio=torneio))
    outro_objeto = Jogador(
        id=jogador.id,
        nome="Maria Alves",
        data_nascimento=date(1980, 2, 3),
        rating_fide=None,
    )

    with pytest.raises(ValueError):
        torneio.inscrever(Inscricao(id=101, jogador=outro_objeto, torneio=torneio))


def test_esta_inscrito_reconhece_outro_objeto_com_mesmo_id(
    torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-T04 e convenção de igualdade por id: consulta reconhece o mesmo id."""
    torneio.inscrever(Inscricao(id=100, jogador=jogador, torneio=torneio))
    outro_objeto = Jogador(
        id=jogador.id,
        nome="Maria Alves",
        data_nascimento=date(1980, 2, 3),
        rating_fide=None,
    )

    assert torneio.esta_inscrito(outro_objeto) is True


def test_inscrever_aceita_jogadores_com_ids_diferentes(
    torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-T04 e R-I02: jogadores com ids diferentes podem se inscrever juntos."""
    outro_jogador = Jogador(
        id=2,
        nome="Bruno Lima",
        data_nascimento=date(1997, 3, 2),
        rating_fide=1700,
    )
    torneio.inscrever(Inscricao(id=100, jogador=jogador, torneio=torneio))
    torneio.inscrever(Inscricao(id=101, jogador=outro_jogador, torneio=torneio))

    assert torneio.esta_inscrito(jogador) is True
    assert torneio.esta_inscrito(outro_jogador) is True


def test_mesmo_jogador_pode_se_inscrever_em_dois_torneios(
    torneio: Torneio,
    outro_torneio: Torneio,
    jogador: Jogador,
) -> None:
    """R-I01 e R-T04: o mesmo jogador pode participar de torneios diferentes."""
    torneio.inscrever(Inscricao(id=100, jogador=jogador, torneio=torneio))
    outro_torneio.inscrever(
        Inscricao(id=101, jogador=jogador, torneio=outro_torneio)
    )

    assert torneio.esta_inscrito(jogador) is True
    assert outro_torneio.esta_inscrito(jogador) is True


def test_torneio_guarda_id_e_nome(torneio: Torneio) -> None:
    """R-ID01 e R-N01: o torneio guarda seu id e nome."""
    assert torneio.id == 10
    assert torneio.nome == "Aberto Municipal"
