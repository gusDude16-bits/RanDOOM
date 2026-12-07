from __future__ import annotations
from typing import TYPE_CHECKING
from .entity import Entity
import math
import pygame

if TYPE_CHECKING:
    from .jogador import Jogador

class Sprite (Entity):
    def __init__(self, x: float, y: float, angulo: float, imagem: str, escala: float = 1.0, no_chao: bool = False, atravessavel: bool = False) -> None:
        super().__init__(x, y, angulo)
        self.imagem = pygame.image.load(imagem).convert_alpha()
        self.escala = escala
        self.no_chao = no_chao
        self.atravessavel = atravessavel

    def distancia(self, player: Jogador) -> float:
        return (self.x - player.x) * (self.x - player.x) + (self.y - player.y) * (self.y - player.y)

    def anguloRelativo(self, player: Jogador) -> float:
        dx = self.x - player.x
        dy = self.y - player.y
        return math.remainder((math.atan2(dy, dx) - player.angulo), math.pi * 2)