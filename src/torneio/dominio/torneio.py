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
        if nome.strip(" ") == "":
            raise ValueError("O nome do torneio não pode ser vazio.")
        if data_fim < data_inicio:
            raise ValueError("A data final não pode anteceder a data inicial.")

        self.id = id
        self.nome = nome
        self.data_inicio = data_inicio
        self.data_fim = data_fim
        self._inscricoes: list[Inscricao] = []

    def inscrever(self, inscricao: Inscricao) -> None:
        if inscricao.torneio is not self:
            raise ValueError("A inscrição pertence a outro torneio.")
        if self.esta_inscrito(inscricao.jogador):
            raise ValueError("O jogador já está inscrito neste torneio.")

        self._inscricoes.append(inscricao)

    def esta_inscrito(self, jogador: Jogador) -> bool:
        return any(inscricao.jogador == jogador for inscricao in self._inscricoes)
