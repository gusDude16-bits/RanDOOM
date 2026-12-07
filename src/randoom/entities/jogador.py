from __future__ import annotations
from typing import TYPE_CHECKING
from ..config import DEFAULT_FOV, DEFAULT_SPEED
from ..scenes import Mapa
from .entity import Entity
import math

if TYPE_CHECKING:
    from .sprite import Sprite

class Jogador (Entity):
    """
        Classe jogador, responsável por guardar posição, campo de visão e
        controlar a movimentação e o hp restante do jogador.
    """

    def __init__(self, px: float, py: float, angulo: float, hp: int, FOV: float = DEFAULT_FOV, raio: float = 0.2) -> None:
        super().__init__(px, py, angulo)
        
        self.FOV = FOV
        self.velocidade = DEFAULT_SPEED
        self.hp = hp
        self.hp_max = hp
        self.raio = raio
        
        self.fase_movimento = 0.0   # Em que fase da função seno que descreve o balanço da visão do jogador está
        self.amplitude_balanco = 0.0
        self.velocidade_balanco = 0.4

    def isDead(self) -> bool:
        return self.hp <= 0

    def movimentar(self, mapa: Mapa, frente: int, giro: int, correndo: bool, decoracoes: list[Sprite]) -> None:
        passo = frente * (self.velocidade if not correndo else self.velocidade * 1.6)
        self.angulo += giro * 0.1

        dx = math.cos(self.angulo) * passo
        dy = math.sin(self.angulo) * passo

        if not self.colidiu(mapa, self.x + dx, self.y, decoracoes):
            self.x += dx
        if not self.colidiu(mapa, self.x, self.y + dy, decoracoes):
            self.y += dy

        # Velocidade e Amplitude alvo para a função de balanço de visão
        if frente != 0:
            velocidade_alvo = 0.6 if correndo else 0.4
            amplitude_alvo = 10 if correndo else 6

            self.fase_movimento += self.velocidade_balanco
        else:
            velocidade_alvo = 0.3
            amplitude_alvo = 0.0

        # Efeito de movimento
        self.amplitude_balanco += (amplitude_alvo - self.amplitude_balanco) * 0.15
        self.velocidade_balanco += (velocidade_alvo - self.velocidade_balanco) * 0.15

    def colidiu(self, mapa: Mapa, nx: float, ny: float, decoracoes: list[Sprite]) -> bool:
        if any(mapa.parede(nx + ox, ny + oy) for ox in (-self.raio, self.raio) for oy in (-self.raio, self.raio)):
            return True

        for sprite in decoracoes:
            if not sprite.atravessavel:
                if abs(nx - sprite.x) < self.raio + 0.6 and abs(ny - sprite.y) < self.raio + 0.6:
                    return True

        return False

