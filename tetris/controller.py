from tetris.config import TetrisConfig
from pygame import Vector2 as vec

class ShapeController:

    def __init__(self):
        self.shape = None
        self.r_idx = 0

    def set_shape(self, shape):
        self.shape = shape

    def remove_shape(self):
        self.shape = None

    def move_shape(self, dir, rot):
        if rot:
            self.r_idx = (self.r_idx + 1) % 4
        new_shape_pos = vec(
            self.shape.pos.x + dir.x * TetrisConfig.block_size, 
            self.shape.pos.y + dir.y * TetrisConfig.block_size
            )
        
        new_blocks_pos = self.shape.cal_blocks_pos(new_shape_pos, self.r_idx)

        # validate new shape pos here 

        self.shape.update(new_shape_pos, new_blocks_pos)