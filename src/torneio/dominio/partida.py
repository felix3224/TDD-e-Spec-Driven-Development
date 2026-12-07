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
        if brancas == pretas:
            raise ValueError("Brancas e Pretas devem ser jogadores diferentes.")
        if not torneio.esta_inscrito(brancas) or not torneio.esta_inscrito(pretas):
            raise ValueError("Ambos os jogadores devem estar inscritos no torneio.")
        if any(movimento == "" for movimento in movimentos):
            raise ValueError("Os movimentos não podem ser strings vazias.")
        if (relogio_brancas is None) != (relogio_pretas is None):
            raise ValueError("Os relógios devem estar ambos informados ou ambos ausentes.")
        if (
            relogio_brancas is not None
            and relogio_brancas < 0
            or relogio_pretas is not None
            and relogio_pretas < 0
        ):
            raise ValueError("O tempo dos relógios não pode ser negativo.")

        self.id = id
        self.torneio = torneio
        self.brancas = brancas
        self.pretas = pretas
        self.resultado = resultado
        self.movimentos = movimentos
        self.relogio_brancas = relogio_brancas
        self.relogio_pretas = relogio_pretas
