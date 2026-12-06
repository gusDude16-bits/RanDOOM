from __future__ import annotations
import pygame

class Botao:
    
    def __init__(self, texto: str, centro: tuple[int, int], fonte: pygame.font.Font, largura: int = 300, altura: int = 60):
        self.rect = pygame.Rect(0, 0, largura, altura)
        self.rect.center = centro

        self.cor = "#3a3a3a"
        self.cor_hover = "#7a1f1f"
        self.cor_borda = "#ffffff"

        # O texto é renderizado uma vez só, aqui, e centralizado no botão
        self.imagem_texto = fonte.render(texto, False, "#ffffff")
        self.rect_texto = self.imagem_texto.get_rect(center=self.rect.center)

    def desenhar(self, tela: pygame.Surface, posicao_mouse: tuple[int, int]) -> None:
        cor = self.cor_hover if self.rect.collidepoint(posicao_mouse) else self.cor
        pygame.draw.rect(tela, cor, self.rect)
        pygame.draw.rect(tela, self.cor_borda, self.rect, 2)
        tela.blit(self.imagem_texto, self.rect_texto)

    def foi_clicado(self, evento: pygame.event.Event) -> bool:
        return (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
            and self.rect.collidepoint(evento.pos)
        )