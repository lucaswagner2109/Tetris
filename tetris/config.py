from dataclasses import dataclass

from pygame import Vector2 as vec

@dataclass
class TetrisConfig:
    block_size = 16
    shapes = {
        "I": {
            "encoding": [
                [(-1,0), (0,0), (1,0), (2,0)]
            ],
            "color": "blue"
        },
        "J": {
            "encoding": [
                [(-1,0), (0,0), (1,0), (1,1)]
            ],
            "color": "green"
        },
        "L": {
            "encoding": [
                [(-1,0), (0,0), (1,0), (-1,1)]
            ],
            "color": "orange"
        },
        "O": {
            "encoding": [
                [(1,0), (0,0), (0,1), (1,1)]
            ],
            "color": "red"
        },
        "S": {
            "encoding": [
                [(1,0), (0,0), (0,1), (-1,1)]
            ],
            "color": "purple"
        },
        "Z": {
            "encoding": [
                [(-1,0), (0,0), (0,1), (1,1)]
            ],
            "color": "yellow"
        },
        "T": {
            "encoding": [
                [(0,1), (0,0), (1,0), (0,-1)]
            ],
            "color": "pink"
        },
    }
