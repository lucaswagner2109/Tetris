from pygame import Vector2 as vec

from tetris.input import Input
from tetris.config import TetrisConfig

class ShapeController:

    def __init__(self):
        self.shape = None

        self.input = Input()

        self.m_dir = vec()
        self.r_idx = 0

    def set_shape(self, shape):
        self.shape = shape

    def remove_shape(self):
        self.shape = None
    
    def move_shape(self):
        new_shape_pos = vec(
            self.shape.pos.x + self.m_dir.x * TetrisConfig.block_size, 
            self.shape.pos.y + self.m_dir.y * TetrisConfig.block_size
            )
        
        new_blocks_pos = self.shape.cal_blocks_pos(new_shape_pos, self.r_idx)

        # validate new shape pos here 

        self.shape.update(new_shape_pos, new_blocks_pos)

    def update(self, dt):
        self.m_dir, r_dir = self.input.get(dt)
        self.r_idx = (self.r_idx + r_dir) % 4
        self.move_shape()