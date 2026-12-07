from __future__ import annotations

from datetime import date


class Jogador:
    def __init__(
        self,
        id: int,
        nome: str,
        data_nascimento: date,
        rating_fide: int | None,
    ) -> None:
        raise NotImplementedError

    def idade_em(self, data_referencia: date) -> int:
        raise NotImplementedError
