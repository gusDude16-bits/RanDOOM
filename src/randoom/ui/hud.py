from __future__ import annotations
from typing import TYPE_CHECKING
from ..config import SCREEN_HEIGHT, SCREEN_WIDTH
from .minimapa import Minimapa
from .botao import Botao
import pygame

if TYPE_CHECKING:
    from ..scenes import Mapa
    from ..entities import Jogador

class Hud:
    """
        Classe responsável por gerenciar a hud do jogador.
    """
    
    def __init__(self, surface: pygame.Surface, escala: int, mapa: Mapa, entidades: list):
        pygame.font.init()

        #Fontes
        self.fonte = pygame.font.SysFont("Palatino Linotype", 30)
        self.fonte_gameover = pygame.font.SysFont("Palatino Linotype", 175)
        self.fonte_score_gameover = pygame.font.SysFont("Palatino Linotype", 145)
        self.fonte_botao = pygame.font.SysFont("Palatino Linotype", 125)
        self.posicao_gameOver = SCREEN_HEIGHT // 2 - 200

        self.tela = surface
        self.mapa = mapa
        self.ESCALA = escala
        self.exibir_minimapa = True
        self.minimapa = Minimapa(mapa, escala, entidades)
        self.botao_reiniciar = Botao(texto="REINICIAR",centro=(SCREEN_WIDTH//2, 
            self.posicao_gameOver + self.fonte_gameover.get_height() + 20 +self.fonte_score_gameover.get_height() + 20),
            fonte=self.fonte_botao, largura= 700, altura= 120)
        self.botao_sair = Botao(texto="SAIR", centro=(SCREEN_WIDTH//2,
            self.posicao_gameOver + self.fonte_gameover.get_height() + 20 + self.fonte_score_gameover.get_height() + 20 +
            self.fonte_botao.get_height() + 40), fonte=self.fonte_botao, largura=700, altura=120)

    def indicarScore(self, score):
        superficie_score = self.fonte.render(f"SCORE: {score}", False, "#ffffff")
        self.tela.blit(superficie_score, (SCREEN_WIDTH-150, 10))

    def desenharMinimapa(self, player: Jogador) -> None:
        self.minimapa.renderizar(self.tela, player)
        
    def indicarDano(self) -> None:
        indicador = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        indicador.set_alpha(100)
        indicador.fill("red")
        
        self.tela.blit(indicador, (0,0))

    def desenharHud(self, fps: pygame.time.Clock, debug_ativado: bool, player: Jogador) -> None:
        if debug_ativado:
            superficie_fps = self.fonte.render(f"FPS: {fps.get_fps():.2f}", False, "#3cff00")
            self.tela.blit(superficie_fps, (10, 10))

            superficie_x = self.fonte.render(f"X: {player.x:.2f}", False, "#ff0000")
            self.tela.blit(superficie_x, (10, 40))

            superficie_y = self.fonte.render(f"Y: {player.y:.2f}", False, "#fffb00")
            self.tela.blit(superficie_y, (10, 70))

            superficie_ang = self.fonte.render(f"θ: {player.angulo:.2f}", False, "#ffffff")
            self.tela.blit(superficie_ang, (10, 100))

    def gameOver(self, score):
        #GAMEOVER
        superficie_gameover = self.fonte_gameover.render(f"GAME OVER", False, "#ffffff")
        rect_gameover = superficie_gameover.get_rect()
        rect_gameover.midbottom = (SCREEN_WIDTH // 2, self.posicao_gameOver)
        self.tela.blit(superficie_gameover, rect_gameover)

        #SCORE
        superficie_score = self.fonte_gameover.render(f"SCORE: {score}", False, "#ffffff")
        rect_score = superficie_score.get_rect()
        rect_score.midtop = (SCREEN_WIDTH // 2, rect_gameover.bottom + 20)
        self.tela.blit(superficie_score, rect_score)

        #BOTAO REINICIAR
        self.botao_reiniciar.desenhar(tela=self.tela, posicao_mouse=pygame.mouse.get_pos())

        #BOTAO SAIR
        self.botao_sair.desenhar(tela=self.tela, posicao_mouse=pygame.mouse.get_pos())