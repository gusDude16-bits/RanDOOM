from __future__ import annotations
from typing import TYPE_CHECKING
import math
import pygame
from ..config import PASTA_SONS, SONS

if TYPE_CHECKING:
    from ..entities import Jogador

class Audio:
    """
        Gerencia os efeitos sonoros e a música do jogo. Se o áudio não puder ser
        iniciado, ou se um arquivo não existir, o jogo segue normalmente, só sem som.
    """

    def __init__(self) -> None:
        self.sons: dict[str, pygame.mixer.Sound] = {}
        self.musica_atual: str | None = None
        self.ALCANCE = 14

        if pygame.mixer.get_init() is None:
            try:
                pygame.mixer.init()

            except pygame.error:
                print("[audio] Áudio indisponível: o jogo vai rodar sem som.")
                return

        pygame.mixer.set_num_channels(16)

        for nome, (arquivo, volume) in SONS.items():
            caminho = PASTA_SONS / arquivo

            if not caminho.exists():
                print(f"[audio] arquivo não encontrado: {caminho.name}")
                continue
            som = pygame.mixer.Sound(caminho)
            som.set_volume(volume)
            self.sons[nome] = som

    def tocar(self, nome: str) -> None:
        """
            Toca um efeito sonoro com o mesmo volume nos dois lados
        """

        som = self.sons.get(nome)
        if som:
            som.play()

    def tocar_em(self, nome: str, x: float, y: float, player: Jogador) -> None:
        """
            Toca um efeito sonoro vindo de um ponto do mapa: quanto mais longe o ponto,
            mais baixo o som, e ele sai mais forte no lado em que a fonte está.
        """
        som = self.sons.get(nome)
        if not som:
            return

        dx, dy = x - player.x, y - player.y
        volume = max(0.0, 1.0 - math.hypot(dx, dy) / self.ALCANCE) ** 2
        if volume <= 0.0:
            return

        pan = math.sin(math.atan2(dy, dx) - player.angulo)   # -1 = esquerda, 1 = direita

        canal = som.play()
        if canal:
            canal.set_volume(volume * (1 - max(0.0, pan)), volume * (1 + min(0.0, pan)))

    def musica(self, arquivo: str, volume: float = 0.4) -> None:
        """
            Toca uma música em loop. Se ela já estiver tocando, não reinicia.
        """
        if arquivo == self.musica_atual or pygame.mixer.get_init() is None:
            return

        caminho = PASTA_SONS / arquivo
        if not caminho.exists():
            print(f"[audio] arquivo não encontrado: {caminho.name}")
            return

        pygame.mixer.music.load(caminho)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1, fade_ms=1000)   # -1 = repete para sempre
        self.musica_atual = arquivo

    def parar_musica(self) -> None:
        if pygame.mixer.get_init() is not None:
            pygame.mixer.music.stop()
        self.musica_atual = None