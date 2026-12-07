from __future__ import annotations
from typing import TYPE_CHECKING

from .entity import Entity
from .sprite import Sprite
from ..config import SPRITE_MEDKIT

if TYPE_CHECKING:
    from .jogador import Jogador
    from pathlib import Path

class Medkit (Entity):
    def __init__(self, x: float, y: float, angulo: float, cura: int, imagem: Path = SPRITE_MEDKIT):
        super().__init__(x, y, angulo)
        self.sprite = Sprite(x, y, angulo, imagem, escala=0.3, no_chao=True)
        self.cura = cura
        self.coletado = False

    def contatoJogador(self, player: Jogador) -> bool:
        return self.sprite.distancia(player) <= 1

    def curar(self, player: Jogador) -> None:
        if player.hp >= player.hp_max or not self.contatoJogador(player):
            return

        player.hp = min(player.hp + self.cura, player.hp_max)
        self.coletado = True