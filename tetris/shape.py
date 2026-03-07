from tetris.config import TetrisConfig
from sprites.block import Block

class Shape:

    def __init__(self, type, pos, groups):
        self.type = type
        self.pos = pos
        self.groups = groups

        self.encodings = TetrisConfig.shapes[type]["encoding"][0]
        self.color = TetrisConfig.shapes[type]["color"]

        self.blocks_pos = []
        self.blocks = []

        self.update_blocks_pos(pos)
        self.create_blocks()

    def update_blocks_pos(self, pos):
        size = TetrisConfig.block_size
        self.blocks_pos = [(x * size + pos.x, y * size + pos.y) for (x,y) in self.encodings]
        self.pos = pos
    
    def create_blocks(self):
        for pos in self.blocks_pos:
            self.blocks.append(
                Block(
                    pos=pos,
                    color=self.color,
                    groups=self.groups
                )
            )

    def delete_blocks(self):
        for block in self.blocks:
            block.kill()
        self.blocks = []

    def update(self, pos):
        self.delete_blocks()
        self.update_blocks_pos(pos)
        self.create_blocks()