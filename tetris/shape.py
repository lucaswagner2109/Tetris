from tetris.config import TetrisConfig
from sprites.block import Block

class Shape:

    def __init__(self, type, pos, groups):
        self.type = type
        self.pos = pos
        self.groups = groups

        self.encodings = TetrisConfig.shapes[type]["encoding"][0]
        self.color = TetrisConfig.shapes[type]["color"]

        self.blocks_pos = self.cal_blocks_pos(self.pos)
        self.blocks = []
        self.create_blocks()

    def cal_blocks_pos(self, pos):
        size = TetrisConfig.block_size
        return [(x * size + pos[0], y * size + pos[1]) for (x,y) in self.encodings]
    
    def create_blocks(self):
        for pos in self.blocks_pos:
            self.blocks.append(
                Block(
                    pos=pos,
                    color=self.color,
                    groups=self.groups
                )
            )