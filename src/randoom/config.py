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
CAMINHO_CHAO: Path = Path(__file__).parent / "assets" / "chao.png"
CAMINHO_INIMIGO: Path = Path(__file__).parent / "assets" / "inimigo.png"
SPRITE_MEDKIT: Path = Path(__file__).parent / "assets" / "medkit.png"
SPRITE_MAQUINA_1: Path = Path(__file__).parent / "assets" / "maquina_1.png"
SPRITE_MAQUINA_2: Path = Path(__file__).parent / "assets" / "maquina_2.png"
SPRITE_BOX: Path = Path(__file__).parent / "assets" / "box.png"
SPRITE_ESTANTE: Path = Path(__file__).parent / "assets" / "estante.png"
SPRITE_ARMARIO_A: Path = Path(__file__).parent / "assets" / "armario_aberto.png"
SPRITE_ARMARIO_F: Path = Path(__file__).parent / "assets" / "armario_fechado.png"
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