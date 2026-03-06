from dataclasses import dataclass

from pygame import Vector2 as vec

@dataclass
class GameConfig:
    width: int = 960
    height: int = 540
    fps: int = 60
    title: str = "Game State Template"

