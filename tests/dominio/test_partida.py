from datetime import date

import pytest

from torneio.dominio.inscricao import Inscricao
from torneio.dominio.jogador import Jogador
from torneio.dominio.partida import Partida, Resultado
from torneio.dominio.torneio import Torneio


@pytest.fixture
def jogadores() -> tuple[Jogador, Jogador]:
    brancas = Jogador(
        id=1,
        nome="Ana Costa",
        data_nascimento=date(1998, 5, 17),
        rating_fide=1850,
    )
    pretas = Jogador(
        id=2,
        nome="Bruno Lima",
        data_nascimento=date(1997, 3, 2),
        rating_fide=1700,
    )
    return brancas, pretas


@pytest.fixture
def torneio() -> Torneio:
    return Torneio(
        id=10,
        nome="Aberto Municipal",
        data_inicio=date(2027, 7, 10),
        data_fim=date(2027, 7, 12),
    )


@pytest.fixture
def torneio_com_jogadores(
    torneio: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> Torneio:
    brancas, pretas = jogadores
    torneio.inscrever(Inscricao(id=100, jogador=brancas, torneio=torneio))
    torneio.inscrever(Inscricao(id=101, jogador=pretas, torneio=torneio))
    return torneio


@pytest.fixture
def partida_valida(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> Partida:
    brancas, pretas = jogadores
    return Partida(
        id=501,
        torneio=torneio_com_jogadores,
        brancas=brancas,
        pretas=pretas,
        resultado=Resultado.BRANCAS,
        movimentos=["e4", "e5"],
        relogio_brancas=754,
        relogio_pretas=630,
    )


def test_cria_partida_com_jogadores_distintos_inscritos(
    partida_valida: Partida,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P01, R-P02 e R-P06: registra dois jogadores distintos e inscritos."""
    assert partida_valida.brancas is jogadores[0]
    assert partida_valida.pretas is jogadores[1]


def test_rejeita_mesmo_jogador_nas_duas_cores(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P06: Brancas e Pretas não podem ser o mesmo jogador."""
    jogador = jogadores[0]

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio_com_jogadores,
            brancas=jogador,
            pretas=jogador,
            resultado=Resultado.EMPATE,
            movimentos=[],
            relogio_brancas=None,
            relogio_pretas=None,
        )


def test_rejeita_brancas_nao_inscritas(
    torneio: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P02: rejeita Brancas que não estejam inscritas no Torneio."""
    brancas, pretas = jogadores
    torneio.inscrever(Inscricao(id=100, jogador=pretas, torneio=torneio))

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio,
            brancas=brancas,
            pretas=pretas,
            resultado=Resultado.BRANCAS,
            movimentos=[],
            relogio_brancas=None,
            relogio_pretas=None,
        )


def test_rejeita_pretas_nao_inscritas(
    torneio: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P02: rejeita Pretas que não estejam inscritas no Torneio."""
    brancas, pretas = jogadores
    torneio.inscrever(Inscricao(id=100, jogador=brancas, torneio=torneio))

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio,
            brancas=brancas,
            pretas=pretas,
            resultado=Resultado.PRETAS,
            movimentos=[],
            relogio_brancas=None,
            relogio_pretas=None,
        )


@pytest.mark.parametrize(
    "resultado",
    [Resultado.BRANCAS, Resultado.PRETAS, Resultado.EMPATE],
)
def test_aceita_cada_resultado(
    resultado: Resultado,
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P03: os três valores de Resultado são aceitos."""
    brancas, pretas = jogadores
    partida = Partida(
        id=501,
        torneio=torneio_com_jogadores,
        brancas=brancas,
        pretas=pretas,
        resultado=resultado,
        movimentos=["e4", "e5"],
        relogio_brancas=754,
        relogio_pretas=630,
    )

    assert partida.resultado is resultado


def test_aceita_lista_de_movimentos_vazia(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P04: lista vazia de movimentos é válida."""
    brancas, pretas = jogadores
    partida = Partida(
        id=501,
        torneio=torneio_com_jogadores,
        brancas=brancas,
        pretas=pretas,
        resultado=Resultado.BRANCAS,
        movimentos=[],
        relogio_brancas=None,
        relogio_pretas=None,
    )

    assert partida.movimentos == []


def test_rejeita_movimento_vazio(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P04: cada item de movimentos deve ser não vazio."""
    brancas, pretas = jogadores

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio_com_jogadores,
            brancas=brancas,
            pretas=pretas,
            resultado=Resultado.BRANCAS,
            movimentos=[""],
            relogio_brancas=None,
            relogio_pretas=None,
        )


def test_aceita_relogios_ambos_none(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P05: ambos os relógios podem estar ausentes."""
    brancas, pretas = jogadores
    partida = Partida(
        id=501,
        torneio=torneio_com_jogadores,
        brancas=brancas,
        pretas=pretas,
        resultado=Resultado.EMPATE,
        movimentos=[],
        relogio_brancas=None,
        relogio_pretas=None,
    )

    assert partida.relogio_brancas is None
    assert partida.relogio_pretas is None


def test_aceita_relogios_com_valores_inteiros(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P05: ambos os relógios aceitam segundos inteiros não negativos."""
    brancas, pretas = jogadores
    partida = Partida(
        id=501,
        torneio=torneio_com_jogadores,
        brancas=brancas,
        pretas=pretas,
        resultado=Resultado.EMPATE,
        movimentos=[],
        relogio_brancas=754,
        relogio_pretas=630,
    )

    assert partida.relogio_brancas == 754
    assert partida.relogio_pretas == 630


def test_aceita_zero_segundos_nos_dois_relogios(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P05: zero é o limite inferior aceito para os relógios."""
    brancas, pretas = jogadores
    partida = Partida(
        id=501,
        torneio=torneio_com_jogadores,
        brancas=brancas,
        pretas=pretas,
        resultado=Resultado.EMPATE,
        movimentos=[],
        relogio_brancas=0,
        relogio_pretas=0,
    )

    assert partida.relogio_brancas == 0
    assert partida.relogio_pretas == 0


@pytest.mark.parametrize(
    ("relogio_brancas", "relogio_pretas"),
    [(None, 1), (1, None)],
)
def test_rejeita_relogios_com_apenas_um_valor_ausente(
    relogio_brancas: int | None,
    relogio_pretas: int | None,
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P05: os relógios não podem ter apenas um valor ausente."""
    brancas, pretas = jogadores

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio_com_jogadores,
            brancas=brancas,
            pretas=pretas,
            resultado=Resultado.EMPATE,
            movimentos=[],
            relogio_brancas=relogio_brancas,
            relogio_pretas=relogio_pretas,
        )


@pytest.mark.parametrize(
    ("relogio_brancas", "relogio_pretas"),
    [(-1, 0), (0, -1), (-1, -1)],
)
def test_rejeita_relogios_negativos(
    relogio_brancas: int,
    relogio_pretas: int,
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P05: valores negativos de relógio são inválidos."""
    brancas, pretas = jogadores

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio_com_jogadores,
            brancas=brancas,
            pretas=pretas,
            resultado=Resultado.EMPATE,
            movimentos=[],
            relogio_brancas=relogio_brancas,
            relogio_pretas=relogio_pretas,
        )


def test_rejeita_cores_com_objetos_jogador_diferentes_e_mesmo_id(
    torneio_com_jogadores: Torneio,
    jogadores: tuple[Jogador, Jogador],
) -> None:
    """R-P06 e convenção de igualdade por id: ids iguais não são lados distintos."""
    brancas = jogadores[0]
    pretas = Jogador(
        id=brancas.id,
        nome="Maria Alves",
        data_nascimento=date(1980, 2, 3),
        rating_fide=None,
    )

    with pytest.raises(ValueError):
        Partida(
            id=501,
            torneio=torneio_com_jogadores,
            brancas=brancas,
            pretas=pretas,
            resultado=Resultado.EMPATE,
            movimentos=[],
            relogio_brancas=None,
            relogio_pretas=None,
        )


def test_partida_valida_guarda_campos_do_registro(
    partida_valida: Partida,
    torneio_com_jogadores: Torneio,
) -> None:
    """R-P01, R-P03, R-P04 e R-P05: a partida guarda os dados especificados."""
    assert partida_valida.id == 501
    assert partida_valida.torneio is torneio_com_jogadores
    assert partida_valida.movimentos == ["e4", "e5"]
    assert partida_valida.resultado is Resultado.BRANCAS
    assert partida_valida.relogio_brancas == 754
    assert partida_valida.relogio_pretas == 630
