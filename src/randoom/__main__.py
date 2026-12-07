import pygame
import random
from .config import *
from .entities import Jogador, Inimigo, Medkit, Spawner, Sprite
from .scenes import Mapa, Raycaster
from .ui import Hud, Arma
from .sound import Audio

class Jogo:
    """
        Classe responsável por controlar os principais aspectos do jogo 
        por meio da biblioteca pygame.
    """
    
    def __init__(self) -> None:
        pygame.init()
        
        pygame.display.set_caption(TITLE)
        self.tela = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SCALED | pygame.FULLSCREEN)
        self.relogio = pygame.time.Clock()
        self.estado = Estado.MENU
        self.rodando: bool = True
        self.debug_ativado: bool = False

        # Cooldown de dano
        self.cooldown_dano = 800 # ms
        self.ultimo_dano = -self.cooldown_dano

        # Indicador de dano
        self.duracao_flash = 400 # ms
        self.ultimo_flash = -self.duracao_flash
        
        # Indicador de dano no inimigo
        self.duracao_numero = 800 # ms
        
        # Screen Shake
        self.duracao_shake = 300 # ms
        self.intensidade_shake = 8 # px

        # Score do jogo
        self.score = 0

        # Controle de áudio
        self.audio = Audio()
        self.proximo_ronco = 0
        self.audio.musica(MUSICA_MENU)

        #fundo da tela de game over
        self.morto = False
        self.gameOver_background = None

        self.ESCALA = SCREEN_WIDTH // 75
        self.COLUNAS = SCREEN_WIDTH // 5
        self.LARGURA = SCREEN_WIDTH // self.COLUNAS
        self.paredes = [CAMINHO_PAREDE, CAMINHO_PAREDE_LIMPA]

        self.vida_max = 100
        self.player = Jogador(10.5, 15.5, 0.0, self.vida_max)
        self.mapa = Mapa()
        self.entidades = []
        self.spawner = Spawner(pygame.time.get_ticks())
        self.raycaster = Raycaster(self.tela, self.COLUNAS, self.paredes)
        self.hud = Hud(self.tela, self.ESCALA, self.mapa, self.entidades)
        self.numeros_dano: list[dict] = []
        
        self.decoracoes: list[Sprite] = [
            # --- SALA NOROESTE (Arquivo / Biblioteca) ---
            Sprite(11.5, 3.5, 0.0, SPRITE_ESTANTE, no_chao=True),
            Sprite(14.5, 3.5, 0.0, SPRITE_ESTANTE, no_chao=True),
            Sprite(21.5, 5.5, 0.0, SPRITE_ARMARIO_F, no_chao=True),

            # --- SALA NORDESTE (Depósito de Suprimentos) ---
            Sprite(38.5, 3.5, 0.0, SPRITE_BOX, escala=0.3, no_chao=True, atravessavel=True),
            Sprite(39.5, 4.2, 0.0, SPRITE_BOX, escala=0.3, no_chao=True, atravessavel=True),
            Sprite(48.5, 3.5, 0.0, SPRITE_ARMARIO_F, no_chao=True),
            Sprite(48.5, 5.5, 0.0, SPRITE_ARMARIO_A, no_chao=True),
            Sprite(48.75, 5.5, 0.0, SPRITE_RESENHA, escala=0.3, no_chao=True),

            # --- BAIA OESTE (Sala de Máquinas) ---
            Sprite(5.5, 12.5, 0.0, SPRITE_MAQUINA_1, no_chao=True),
            Sprite(5.5, 15.5, 0.0, SPRITE_MAQUINA_2, no_chao=True),
            Sprite(8.5, 16.5, 0.0, SPRITE_BOX, escala=0.3, no_chao=True, atravessavel=True),

            # --- BAIA LESTE (Laboratório / Servidores) ---
            Sprite(54.5, 12.5, 0.0, SPRITE_MAQUINA_1, no_chao=True),
            Sprite(54.5, 15.5, 0.0, SPRITE_MAQUINA_2, no_chao=True),
            Sprite(51.5, 11.5, 0.0, SPRITE_ESTANTE, no_chao=True),

            # --- ÁREA CENTRAL (Ponto de Interesse) ---
            Sprite(26.5, 14.5, 0.0, CORPO_FEMININO, escala=0.25, no_chao=True, atravessavel=True),
            Sprite(33.5, 13.5, 0.0, SPRITE_BOX, escala=0.3, no_chao=True, atravessavel=True),

            # --- SALA SUDOESTE (Vestiário / Armários) ---
            Sprite(11.5, 24.5, 0.0, SPRITE_ARMARIO_F, no_chao=True),
            Sprite(13.5, 24.5, 0.0, SPRITE_ARMARIO_A, no_chao=True),
            Sprite(21.5, 22.5, 0.0, SPRITE_ESTANTE, no_chao=True),

            # --- SALA SUDESTE (Almoxarifado) ---
            Sprite(48.5, 24.5, 0.0, SPRITE_BOX, escala=0.3, no_chao=True, atravessavel=True),
            Sprite(47.2, 24.5, 0.0, SPRITE_BOX, escala=0.3, no_chao=True, atravessavel=True),
            Sprite(38.5, 22.5, 0.0, SPRITE_ARMARIO_A, no_chao=True),

        ]
        
        self.armas: list[Arma] = []
        self.armas.append(Arma(20, 2, SPRITES_ARMA))

    def iniciaJogo(self):
        self.debug_ativado = False
        self.score = 0
        self.morto = False
        self.gameOver_background = None
        self.player = Jogador(10.5, 15.5, 0.0, 100)
        self.mapa = Mapa()
        self.entidades.clear()
        self.spawner = Spawner(pygame.time.get_ticks())
        self.raycaster = Raycaster(self.tela, self.COLUNAS, self.paredes)
        self.hud = Hud(self.tela, self.ESCALA, self.mapa, self.entidades)
        self.numeros_dano: list[dict] = []
        self.armas.clear()
        self.armas.append(Arma(20, 2, SPRITES_ARMA))
        self.proximo_ronco = 0
        self.audio.parar_musica()
        self.audio.musica(MUSICA_JOGO)
        self.ultimo_dano  = -self.cooldown_dano
        self.ultimo_flash = -self.duracao_flash
        self.estado = Estado.JOGANDO

    def iniciaGameOver(self, tempo_atual):
        self.renderizaMundo(tempo_atual)
        self.gameOver_background = self.tela.copy()

        escurecer = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        escurecer.set_alpha(200)
        escurecer.fill("black")
        self.gameOver_background.blit(escurecer, (0,0))
        self.audio.parar_musica()
        self.audio.tocar("gameover")

        self.estado = Estado.GAMEOVER
            
    def checar_eventos(self) -> None:
        """
            Verifica se o jogo deve ser encerrado com base nos eventos 
            que ocorrem dentro do loop.
        """
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.rodando = False

            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    self.rodando = False
                elif evento.key == pygame.K_g:
                    if self.debug_ativado is False:
                        self.debug_ativado = True
                    else:
                        self.debug_ativado = False
                        
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if self.estado == Estado.MENU:
                    if self.hud.botao_iniciar.foi_clicado(evento):
                        self.iniciaJogo()
                        
                elif self.estado == Estado.GAMEOVER:
                    if self.hud.botao_reiniciar.foi_clicado(evento):
                        self.iniciaJogo()
                    elif self.hud.botao_sair.foi_clicado(evento):
                        self.rodando = False
    
    def atualizar(self) -> None:
        """
            Gerencia as interações jogador-jogo no loop principal.
        """

        tempo_atual = pygame.time.get_ticks()
        teclas = pygame.key.get_pressed()
        
        giro = teclas[pygame.K_RIGHT] - teclas[pygame.K_LEFT]
        frente = teclas[pygame.K_UP] - teclas[pygame.K_DOWN]
        correndo = teclas[pygame.K_LCTRL] or teclas[pygame.K_RCTRL]

        self.spawner.atualizar_inimigos(tempo_atual, self.player, self.mapa, self.entidades)
        self.spawner.atualizar_medkits(tempo_atual, self.player, self.mapa, self.entidades)

        self.player.movimentar(self.mapa, frente, giro, correndo, self.decoracoes)

        arma = self.armas[0]
        arma.atirando = False

        if teclas[pygame.K_SPACE] and tempo_atual - arma.ultimo_tiro >= arma.vel:
            arma.atirando = True
            arma.ultimo_tiro = tempo_atual
            self.audio.tocar("tiro")
        
        for entidade in self.entidades:
            if isinstance(entidade, Inimigo):
                entidade.movimentar(self.player, self.mapa)
        
                if entidade.contatoJogador(self.player) and tempo_atual - self.ultimo_dano >= self.cooldown_dano:
                    self.ultimo_dano = tempo_atual
                    self.player.hp -= entidade.dano
                    self.ultimo_flash = tempo_atual
                    self.audio.tocar("dano_jogador")
                    if self.player.isDead():
                        self.morto = True

            if isinstance(entidade, Medkit):
                ja_coletado = entidade.coletado
                entidade.curar(self.player)

                if entidade.coletado and not ja_coletado:
                    self.audio.tocar("medkit")

        if self.morto:
            self.iniciaGameOver(tempo_atual)

        if self.armas[0].atirando:
            no_alcance = [
                e for e in self.entidades 
                if isinstance(e, Inimigo) 
                and e.acertou(self.player, self.raycaster.zBuffer[len(self.raycaster.zBuffer) // 2])
            ]

            if no_alcance:
                alvo = min(no_alcance, key = lambda e: e.sprite.distancia(self.player))
                multi = random.choices([1, 3], weights=(95, 5), k=1)[0]
                dano = (self.armas[0].dano + random.randint(-3, 3)) * multi
                alvo.hp -= dano
                self.numeros_dano.append({
                    "x": alvo.x, "y": alvo.y, "valor": dano,
                    "nasceu": tempo_atual, "dx": random.randint(-25, 25),
                    "critico" : True if multi == 3 else False
                })

        novas = []
        for e in self.entidades:
            if isinstance(e, Inimigo):
                if not e.isDead(): 
                    novas.append(e) 
                else:
                    self.score += e.score # Se, da lista, n for removido um inimigo, da merda, vê dps
                    self.audio.tocar_em("inimigo_morre", e.x, e.y, self.player)
            elif isinstance(e, Medkit) and not e.coletado:
                novas.append(e)

        if tempo_atual >= self.proximo_ronco:
            vivos = [e for e in self.entidades if isinstance(e, Inimigo)]
            if vivos:
                mais_perto = min(vivos, key=lambda e: e.sprite.distancia(self.player))
                self.audio.tocar_em("inimigo_ronco", mais_perto.x, mais_perto.y, self.player)
            self.proximo_ronco = tempo_atual + random.randint(2500, 6000)

        self.entidades.clear()
        self.entidades.extend(novas)

    def desenharNumerosDano(self, tempo_atual: int) -> None:
        restantes = []
        for num in self.numeros_dano:
            idade = tempo_atual - num["nasceu"]
            if idade >= self.duracao_numero:
                continue
            restantes.append(num)

            z = 1.0 + 0.5 * idade / self.duracao_numero          # sobe devagar
            pos = self.raycaster.projetar(num["x"], num["y"], z, self.player)
            if pos is None:
                continue

            texto = self.hud.fonte.render(str(num["valor"]), False, "#16ff2a" if num["critico"] else "#ff4d4d" )
            texto.set_alpha(255 - int(255 * idade / self.duracao_numero))   # some aos poucos
            self.tela.blit(texto, texto.get_rect(center=(pos[0] + num["dx"], pos[1])))

        self.numeros_dano = restantes
    
    def renderizaMundo(self, tempo_atual):
        self.tela.fill("#09005e") # Teto
       
        pygame.draw.rect(
            self.tela, 
            "#464646", 
            (0, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT)
        ) # Chão

        self.raycaster.raycasting(self.player, self.mapa)

        sprites = list(self.decoracoes)

        for e in self.entidades:
            if isinstance(e, Inimigo) and not e.isDead():
                sprites.append(e.sprite)
            if isinstance(e, Medkit) and not e.coletado:
                sprites.append(e.sprite)

        sprites.sort(key = lambda s: s.distancia(self.player), reverse=True)

        for sprite in sprites:
            self.raycaster.desenhar_sprite(sprite, self.player)

        self.desenharNumerosDano(tempo_atual)
        self.armas[0].animacao_tiro(self.tela, tempo_atual, self.player)
        
    def renderizaHud(self, tempo_atual):
        self.hud.indicarScore(self.score)
        self.hud.barraHp(self.player.hp, self.vida_max)
        self.hud.desenharHud(self.relogio, self.debug_ativado, self.player)
        
        tempo_decorrido = tempo_atual - self.ultimo_flash
                
        if tempo_decorrido < self.duracao_flash:
            self.hud.indicarDano()
        
        if tempo_decorrido < self.duracao_shake:
            forca = self.intensidade_shake * (1 - tempo_decorrido / self.duracao_shake)
            dx = random.randint(-int(forca), int(forca))
            dy = random.randint(-int(forca), int(forca))

            copia = self.tela.copy()
            self.tela.fill("#000000")
            self.tela.blit(copia, (dx, dy))

        if pygame.key.get_pressed()[pygame.K_TAB]:
            self.hud.desenharMinimapa(self.player)

            if self.debug_ativado:
                self.raycaster.desenhar_raios_debug(self.player, self.ESCALA, self.hud.minimapa)

    def renderizar(self):
        """
            Renderiza o jogo com base no estado atual.
        """
        tempo_atual = pygame.time.get_ticks()

        self.renderizaMundo(tempo_atual)
        self.renderizaHud(tempo_atual)
        pygame.display.flip()

    def executar(self) -> None:
        """
            Loop principal do jogo
        """
                           
        while self.rodando:
            self.checar_eventos()
            if self.estado == Estado.MENU:
                self.hud.menuInicial()
                pygame.display.flip()
            elif self.estado ==  Estado.JOGANDO:
                self.atualizar()
                self.renderizar()
            elif self.estado == Estado.GAMEOVER:
                self.tela.blit(self.gameOver_background, (0, 0))
                self.hud.gameOver(self.score)
                pygame.display.flip()
            self.relogio.tick(FPS)
        pygame.quit()
    
def main() -> None:
    RanDOOM = Jogo()
    RanDOOM.executar()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Programa Encerrado.")