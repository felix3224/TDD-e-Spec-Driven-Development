from __future__ import annotations

import calendar
from datetime import date


class Jogador:
    def __init__(
        self,
        id: int,
        nome: str,
        data_nascimento: date,
        rating_fide: int | None,
    ) -> None:
        if nome.strip(" ") == "":
            raise ValueError("O nome do jogador não pode ser vazio.")
        if rating_fide is not None and rating_fide < 0:
            raise ValueError("O rating FIDE não pode ser negativo.")

        self.id = id
        self.nome = nome
        self.data_nascimento = data_nascimento
        self.rating_fide = rating_fide

    def idade_em(self, data_referencia: date) -> int:
        if data_referencia < self.data_nascimento:
            raise ValueError("A referência não pode ser anterior ao nascimento.")

        nascimento = self.data_nascimento
        if (
            nascimento.month == 2
            and nascimento.day == 29
            and not calendar.isleap(data_referencia.year)
        ):
            aniversario = date(data_referencia.year, 3, 1)
        else:
            aniversario = date(
                data_referencia.year,
                nascimento.month,
                nascimento.day,
            )

        idade = data_referencia.year - nascimento.year
        if data_referencia < aniversario:
            idade -= 1
        return idade

    def __eq__(self, outro: object) -> bool:
        return isinstance(outro, Jogador) and self.id == outro.id
