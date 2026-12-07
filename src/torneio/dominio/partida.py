from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .jogador import Jogador
    from .torneio import Torneio


class Resultado(Enum):
    BRANCAS = "BRANCAS"
    PRETAS = "PRETAS"
    EMPATE = "EMPATE"


class Partida:
    def __init__(
        self,
        id: int,
        torneio: Torneio,
        brancas: Jogador,
        pretas: Jogador,
        resultado: Resultado,
        movimentos: list[str],
        relogio_brancas: int | None,
        relogio_pretas: int | None,
    ) -> None:
        raise NotImplementedError
