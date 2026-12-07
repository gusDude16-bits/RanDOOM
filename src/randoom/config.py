"""
    Configurações globais e constantes do jogo.
"""

from enum import Enum, auto
from pathlib import Path
import math

class Estado(Enum):
    MENU = auto()
    JOGANDO = auto()
    GAMEOVER = auto()

SCREEN_WIDTH: int = 1280
SCREEN_HEIGHT: int = 720
FPS: int = 20
TITLE: str = "RanDOOM"
DEFAULT_FOV: float = math.pi / 3
DEFAULT_SPEED: float = 0.2

CAMINHO_PAREDE_LIMPA: Path = Path(__file__).parent / "assets" / "Parede_limpa.png"
CAMINHO_PAREDE: Path = Path(__file__).parent / "assets" / "Parede.png"
CAMINHO_CEU: Path = Path(__file__).parent / "assets" / "teto.png"
CAMINHO_INIMIGO: Path = Path(__file__).parent / "assets" / "Inimigo.png"
SPRITE_MEDKIT: Path = Path(__file__).parent / "assets" / "medkit.png"
SPRITE_MAQUINA_1: Path = Path(__file__).parent / "assets" / "maquina_1.png"
SPRITE_MAQUINA_2: Path = Path(__file__).parent / "assets" / "maquina_2.png"
SPRITE_BOX: Path = Path(__file__).parent / "assets" / "box.png"
SPRITE_ESTANTE: Path = Path(__file__).parent / "assets" / "estante.png"
SPRITE_ARMARIO_A: Path = Path(__file__).parent / "assets" / "armario_aberto.png"
SPRITE_ARMARIO_F: Path = Path(__file__).parent / "assets" / "armario_fechado.png"
SPRITE_RESENHA: Path = Path(__file__).parent / "assets" / "averiguando-possivel-resenha.png"
CORPO_FEMININO: Path = Path(__file__).parent / "assets" / "corpo_feminino.png"
SPRITES_ARMA: list[Path] = [
    Path(__file__).parent / "assets" / "pistola (1).png",
    Path(__file__).parent / "assets" / "pistola (2).png",
    Path(__file__).parent / "assets" / "pistola (3).png",
    Path(__file__).parent / "assets" / "pistola (4).png",
    Path(__file__).parent / "assets" / "pistola (5).png",
    Path(__file__).parent / "assets" / "pistola (6).png",
]
ALTURA_ARMA = 300
LARGURA_ARMA = 400

PASTA_SONS: Path = Path(__file__).parent / "assets" / "sons"
SONS: dict[str, tuple[str, float]] = {
    "tiro" : ("tiro.wav", 0.6),
    "inimigo_ronco" : ("inimigo_ronco.wav", 0.8),
    "inimigo_morre" : ("inimigo_morre.wav", 0.8),
    "dano_jogador" : ("dano_jogador.wav", 0.9),
    "medkit" : ("medkit.wav", 0.7),
    "game_over" : ("game_over.wav", 0.8)
}

MUSICA_MENU: str = "menu.mp3"
MUSICA_JOGO: str = "jogo.mp3"