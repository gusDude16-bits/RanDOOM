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

        # Fontes
        self.fonte = pygame.font.SysFont("Palatino Linotype", max(16, int(SCREEN_HEIGHT * 0.05)))
        self.fonte_titulo = pygame.font.SysFont("Palatino Linotype", int(SCREEN_HEIGHT * 0.2) )
        self.fonte_gameover = pygame.font.SysFont("Palatino Linotype", int(SCREEN_HEIGHT * 0.16))
        self.fonte_score_gameover = pygame.font.SysFont("Palatino Linotype", int(SCREEN_HEIGHT * 0.12))
        self.fonte_botao = pygame.font.SysFont("Palatino Linotype", int(SCREEN_HEIGHT * 0.09))

        # Fundo do Menu
        self.fundo_escuro = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fundo_escuro.set_alpha(255)
        self.fundo_escuro.fill("black")

        self.posicao_titulo = int(SCREEN_HEIGHT * 0.3)
        self.posicao_gameOver = int(SCREEN_HEIGHT * 0.3)
        self.espaco_entre = int(SCREEN_HEIGHT * 0.06)

        self.tela = surface
        self.mapa = mapa
        self.ESCALA = escala
        self.exibir_minimapa = True
        self.minimapa = Minimapa(mapa, escala, entidades)

        y_apos_score = (
            self.posicao_gameOver 
            + self.fonte_score_gameover.get_height() 
            + (self.espaco_entre * 2)
        )
        altura_botao = self.fonte_botao.get_height()

        self.botao_iniciar = Botao(
            texto="INICIAR",
            centro=(
                SCREEN_WIDTH // 2,
                self.posicao_titulo 
                + self.fonte_titulo.get_height()
                + (self.espaco_entre * 2)
            ),
            fonte=self.fonte_botao,
            largura=int(SCREEN_WIDTH * 0.3), 
            altura=int(altura_botao * 1.2)
        )

        self.botao_reiniciar = Botao(
            texto="REINICIAR",
            centro=(
                SCREEN_WIDTH // 2, 
                y_apos_score + (altura_botao // 2)
            ),
            fonte=self.fonte_botao, 
            largura=int(SCREEN_WIDTH * 0.3), 
            altura=int(altura_botao * 1.2)
        )

        self.botao_sair = Botao(
            texto="SAIR", 
            centro=(
                SCREEN_WIDTH//2, 
                y_apos_score + altura_botao + self.espaco_entre + (altura_botao // 2)
            ), 
            fonte=self.fonte_botao, 
            largura=int(SCREEN_WIDTH * 0.3), 
            altura=int(altura_botao * 1.2)
        )

    def indicarScore(self, score):
        superficie_score = self.fonte.render(f"SCORE: {score}", False, "#ffffff")
        rect_score = superficie_score.get_rect(topright=(SCREEN_WIDTH - int(SCREEN_WIDTH * 0.015), int(SCREEN_HEIGHT * 0.015)))
        self.tela.blit(superficie_score, rect_score)

    def desenharMinimapa(self, player: Jogador) -> None:
        self.minimapa.renderizar(self.tela, player)
        
    def indicarDano(self) -> None:
        indicador = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        indicador.set_alpha(100)
        indicador.fill("red")
        
        self.tela.blit(indicador, (0,0))

    def barraHp(self, vida: float, vida_maxima: float = 100):
        margem_x = int(SCREEN_WIDTH * 0.015)
        margem_y = int(SCREEN_HEIGHT * 0.015)
        largura = int(SCREEN_WIDTH * 0.25)
        altura = int(self.fonte.get_height() * 1.2)
        espessura_borda = max(2, int(SCREEN_HEIGHT * 0.004))

        x = margem_x
        y = SCREEN_HEIGHT - altura - margem_y
        proporcao = max(0, min(vida / vida_maxima, 1))

        # cor muda conforme a vida: verde, amarelo, vermelho
        if proporcao > 0.5:
            cor = "#2ecc40"
        elif proporcao > 0.25:
            cor = "#ffdc00"
        else:
            cor = "#ff4136"

        pygame.draw.rect(self.tela, "#3a0000", (x, y, largura, altura))               # fundo
        pygame.draw.rect(self.tela, cor, (x, y, int(largura * proporcao), altura))    # vida atual
        pygame.draw.rect(self.tela, "#ffffff", (x, y, largura, altura), espessura_borda)  # borda

        texto = self.fonte.render(f"{max(0, int(vida))}", False, "#ffffff")
        self.tela.blit(texto, texto.get_rect(center=(x + largura // 2, y + altura // 2)))

    def desenharHud(self, fps: pygame.time.Clock, debug_ativado: bool, player: Jogador) -> None:
        margem_x = int(SCREEN_WIDTH * 0.01)
        linha_altura = self.fonte.get_height() + 2
        
        if debug_ativado:
            superficie_fps = self.fonte.render(f"FPS: {fps.get_fps():.2f}", False, "#3cff00")
            self.tela.blit(superficie_fps, (margem_x, 10))

            superficie_x = self.fonte.render(f"X: {player.x:.2f}", False, "#ff0000")
            self.tela.blit(superficie_x, (margem_x, 10 + linha_altura))

            superficie_y = self.fonte.render(f"Y: {player.y:.2f}", False, "#fffb00")
            self.tela.blit(superficie_y, (margem_x, 10 + linha_altura * 2))

            superficie_ang = self.fonte.render(f"θ: {player.angulo:.2f}", False, "#ffffff")
            self.tela.blit(superficie_ang, (margem_x, 10 + linha_altura * 3))


    def menuInicial(self):
        #Fundo Escuro
        self.tela.blit(self.fundo_escuro, (0,0))

        #RANDOOM
        superfice_titulo = self.fonte_titulo.render(f"RANDOOM", False, "#ffffff")
        rect_titulo = superfice_titulo.get_rect()
        rect_titulo.midbottom = (SCREEN_WIDTH // 2, self.posicao_titulo)
        self.tela.blit(superfice_titulo, rect_titulo)

        # BOTAO INICIAR
        self.botao_iniciar.desenhar(tela=self.tela, posicao_mouse=pygame.mouse.get_pos())

    def gameOver(self, score):
        # GAME OVER
        superficie_gameover = self.fonte_gameover.render(f"GAME OVER", False, "#ffffff")
        rect_gameover = superficie_gameover.get_rect()
        rect_gameover.midbottom = (SCREEN_WIDTH // 2, self.posicao_gameOver)
        self.tela.blit(superficie_gameover, rect_gameover)

        # SCORE
        superficie_score = self.fonte_score_gameover.render(f"SCORE: {score}", False, "#ffffff")
        rect_score = superficie_score.get_rect()
        rect_score.midtop = (SCREEN_WIDTH // 2, rect_gameover.bottom + 20)
        self.tela.blit(superficie_score, rect_score)

        # BOTAO REINICIAR
        self.botao_reiniciar.desenhar(tela=self.tela, posicao_mouse=pygame.mouse.get_pos())

        # BOTAO SAIR
        self.botao_sair.desenhar(tela=self.tela, posicao_mouse=pygame.mouse.get_pos())