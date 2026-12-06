from __future__ import annotations
from typing import TYPE_CHECKING
import math
import random

from .inimigo import Inimigo
from ..config import CAMINHO_INIMIGO

if TYPE_CHECKING:
    from .jogador import Jogador
    from ..scenes import Mapa

class Spawner:
    """
        Cria inimigos em posições aleatórias do mapa aumentando a
        dificuldade ao longo do tempo.
    """

    def __init__(self, tempo_inicial: int) -> None:
        self.inicio = tempo_inicial
        self.ultimo_spawn = tempo_inicial

        # Controle de quantidade de inimigos
        self.minimo = 2
        self.maximo_inicial = 5
        self.maximo_final = 20

        # Intervalo entre spawns (ms)
        self.intervalo_inicial = 4000
        self.intervalo_final = 1000

        self.dist_min = 8
        self.dist_max = 25

        self.tempo_dificuldade_max = 180000 # ms

    def dificuldade(self, tempo_atual: int) -> float:
        """
            Retorna um valor de 0.0 (inicio do jogo) até 1.0 (dificuldade máxima).
            
            Args:
                tempo_atual (int) : O tempo atual do jogo em ms.

            Returns:
                float : O valor da dificuldade atual.
        """
        return min(1.0, (tempo_atual - self.inicio) / self.tempo_dificuldade_max)

    def posicao_valida(self, mapa: Mapa, player: Jogador) -> tuple[float, float] | None:
        """
            Sorteia uma posição válida no mapa, None se não achar.

            Args:
                mapa (Mapa) : Mapa atual do jogo.
                player (Jogador) : Jogador Principal

            Returns:
                tuple[float, float] : Posição válida.
                None : Se não encontrar.
        """

        linhas = len(mapa.DESENHO)
        colunas = len(mapa.DESENHO[0])

        for i in range(30):
            x = random.randint(1, colunas - 2) + 0.5
            y = random.randint(1, linhas - 2) + 0.5

            if mapa.parede(x, y):
                continue

            dist = math.hypot(x - player.x, y - player.y)

            if self.dist_min <= dist <= self.dist_max:
                return x, y


        return None

    def atualizar(self, tempo_atual: int, player: Jogador, mapa: Mapa, entidades: list) -> None:
        vivos = sum(1 for e in entidades if isinstance(e, Inimigo))
        dificuldade_atual = self.dificuldade(tempo_atual)

        maximo = math.ceil(self.maximo_inicial + dificuldade_atual * (self.maximo_final - self.maximo_inicial))
        intervalo = self.intervalo_inicial + dificuldade_atual * (self.intervalo_final - self.intervalo_inicial)

        if vivos >= maximo:
            return

        if vivos >= self.minimo and tempo_atual - self.ultimo_spawn < intervalo:
            return

        pos = self.posicao_valida(mapa, player)

        if pos is None:
            return

        x, y = pos

        hp = int(100 + 100 * dificuldade_atual)
        dano = int(10 + 5 * dificuldade_atual)

        entidades.append(Inimigo(x, y, 0.0, hp, dano, CAMINHO_INIMIGO, 0.3))

        self.ultimo_spawn = tempo_atual  