from __future__ import annotations
import pygame
import math
import random
from typing import TYPE_CHECKING
from ..config import SCREEN_HEIGHT, SCREEN_WIDTH

if TYPE_CHECKING:
    from ..entities import Jogador, Sprite
    from .mapa import Mapa
    from pathlib import Path
    from ..ui import Minimapa

class Raycaster:
    """
        Classe responsável por gerenciar o raycaster, que gera o
        efeito 2.5D do jogo.
    """
    
    def __init__(self, surface: pygame.Surface, colunas: int, caminhos_paredes: list[Path]) -> None:
        self.tela = surface
        self.colunas = colunas
        self.largura_tela = SCREEN_WIDTH
        self.altura_tela = SCREEN_HEIGHT
        self.largura_coluna = self.largura_tela // self.colunas
        self.zBuffer = [0] * self.colunas
        self.pontos_impacto: list[tuple[float, float]] = []
        
        self.texturas_paredes: list[pygame.Surface] = []
        
        for path in caminhos_paredes:
            self.texturas_paredes.append(pygame.image.load(path).convert())
            
        self.tex_largura = self.texturas_paredes[0].get_width()
        self.tex_altura = self.texturas_paredes[0].get_height()
        
        self.textura_da_celula: dict[tuple[int, int], int] = {}

    def raycasting(self, player: Jogador, mapa: Mapa) -> None:
        """
            Envia raios por todo o campo de visão do jogador e renderiza as paredes do mapa
            conforme a distância percorrida pelo raio.
            
            Args:
                player (Jogador) : Jogador Principal
                mapa (Mapa) : Mapa atual
                escala (int) : A escala para desenhar os raios no minimapa
                debug_ativado (bool) : Se ativo, mostra os raios desenhados no minimapa
        """
        self.pontos_impacto.clear()

        for i in range(self.colunas):
            angulo_raio = player.angulo - player.FOV / 2 + player.FOV * i / self.colunas
            distancia_real, lado, celula = mapa.raio(angulo_raio, player.x, player.y)

            # Correção do efeito "olho de peixe":
            distancia_raio = distancia_real * math.cos(angulo_raio - player.angulo)
            self.zBuffer[i] = distancia_raio 
            
            luz = max(30, 230 - distancia_raio * 22)
            
            # Ponto onde o raio bateu
            px = player.x + distancia_real * math.cos(angulo_raio)
            py = player.y + distancia_real * math.sin(angulo_raio)

            self.pontos_impacto.append((px, py))

            if lado == 0:
                luz *= 0.7
                pos_na_parede = py - math.floor(py)
            else:
                pos_na_parede = px - math.floor(px)
            
            # Escolho uma textura de parede aleatória para a célula do mapa
            if celula not in self.textura_da_celula:
                self.textura_da_celula[celula] = random.choices(
                    range(len(self.texturas_paredes)),
                    weights=(1, 4)
                )[0]
                
            textura = self.texturas_paredes[self.textura_da_celula[celula]]

            # Calcula a posição x da textura na coluna atual
            tex_x = int(pos_na_parede * self.tex_largura)

            altura = min(int(self.altura_tela / distancia_raio), self.altura_tela * 4)
            y_top = (self.altura_tela / 2 - altura / 2)
            
            fatia = textura.subsurface((tex_x, 0, 1, self.tex_altura))
            fatia = pygame.transform.scale(fatia, (self.largura_coluna, altura))
            fatia.fill((luz, luz, luz), special_flags=pygame.BLEND_MULT)
            
            self.tela.blit(fatia, (i * self.largura_coluna, y_top))
            
    def desenhar_raios_debug(self, player: Jogador, escala: int, minimapa: Minimapa) -> None:    
        for px, py in self.pontos_impacto:
            pygame.draw.line(
                self.tela,
                "yellow",
                (player.x * escala + minimapa.ox, player.y * escala + minimapa.oy),
                (px * escala + minimapa.ox, py * escala + minimapa.oy)
            )


    def desenhar_sprite(self, sprite: Sprite, player: Jogador, escala: float = 1.0, no_chao: bool = False) -> None:
        """
            Desenha os sprites presentes na tela conforme as distâncias do jogador ao
            sprite e do jogador a parede guardadas no zBuffer do Raycaster.
            
            Args:
                sprite (Sprite) : A imagem a ser desenhada na tela.
                player (Jogador) : Jogador Principal
        """
        
        angulo_relativo = sprite.anguloRelativo(player)
        
        if not(- math.pi / 2 < angulo_relativo < math.pi / 2):
            return  # Se não estiver no campo de visão, n faz nada
        
        distancia_real = math.sqrt(sprite.distancia(player))
        distancia_raio_sprite = abs(distancia_real * math.cos(angulo_relativo))

        altura_parede = self.altura_tela / distancia_raio_sprite

        # Dimensões do sprite
        altura_sprite = min(self.altura_tela, self.altura_tela / distancia_raio_sprite) * escala
        proporcao = sprite.imagem.get_width() / sprite.imagem.get_height()
        largura_sprite = altura_sprite * proporcao

        coluna = (angulo_relativo + player.FOV / 2) * self.colunas / player.FOV

        centro_px = coluna * self.largura_coluna
        esquerda = centro_px - largura_sprite / 2
        direita = centro_px + largura_sprite / 2

        if no_chao:
            y_top = self.altura_tela / 2 + altura_parede / 2 - altura_sprite
        else:
            y_top = self.altura_tela / 2 - altura_sprite / 2

        imagem = pygame.transform.scale(sprite.imagem, (int(largura_sprite), int(altura_sprite)))
        for i in range(int(max(esquerda / self.largura_coluna, 0)), int(min(direita / self.largura_coluna, self.colunas))):
            if self.zBuffer[i] > distancia_raio_sprite:
                posicao_na_tela = (
                    i * self.largura_coluna,
                    y_top,
                )

                faixa_do_sprite = (
                    i * self.largura_coluna - esquerda,     # Posição X na imagem do sprite
                    0,                                      # Posição Y na imagem do sprite
                    self.largura_coluna,
                    altura_sprite
                )

                self.tela.blit(imagem, posicao_na_tela, faixa_do_sprite)