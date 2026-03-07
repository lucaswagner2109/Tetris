from dataclasses import dataclass
from tkinter import Scale

@dataclass
class GameConfig:
    title: str = "Tetris"

    window_width: int = 320
    window_height: int = 320
    window_scale:float = 2.0
    window_size: tuple = (window_width*window_scale, window_height*window_scale)

    fps: int = 60

    bg_color:tuple = ( 24, 20, 37)
    tx_color:tuple = (252,252,252)
