from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .jogador import Jogador
    from .torneio import Torneio


class Inscricao:
    def __init__(
        self,
        id: int,
        jogador: Jogador,
        torneio: Torneio,
    ) -> None:
        self.id = id
        self.jogador = jogador
        self.torneio = torneio
