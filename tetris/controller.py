from tetris.config import TetrisConfig
from pygame import Vector2 as vec

class ShapeController:

    def __init__(self):
        self.shape = None

    def set_shape(self, shape):
        self.shape = shape

    def move_shape(self, dir):
        new_pos = vec(
            self.shape.pos.x + dir.x * TetrisConfig.block_size, 
            self.shape.pos.y + dir.y *  TetrisConfig.block_size
            )
        self.shape.update(new_pos)