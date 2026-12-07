from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .inscricao import Inscricao
    from .jogador import Jogador


class Torneio:
    def __init__(
        self,
        id: int,
        nome: str,
        data_inicio: date,
        data_fim: date,
    ) -> None:
        raise NotImplementedError

    def inscrever(self, inscricao: Inscricao) -> None:
        raise NotImplementedError

    def esta_inscrito(self, jogador: Jogador) -> bool:
        raise NotImplementedError
