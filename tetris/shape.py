from tetris.config import TetrisConfig
from sprites.block import Block

class Shape:

    def __init__(self, type, pos, groups):
        self.type = type
        self.pos = pos
        self.groups = groups

        self.encodings = TetrisConfig.shapes[type]["encoding"]
        self.color = TetrisConfig.shapes[type]["color"]

        self.blocks_pos = self.cal_blocks_pos(pos, 0)
        self.blocks = []

        self.create_blocks()

    def cal_blocks_pos(self, pos, r_idx):
        size = TetrisConfig.block_size
        enc = self.encodings[r_idx]
        return [(x * size + pos.x, y * size + pos.y) for (x,y) in enc]
    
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

    def update(self, new_pos, blocks_pos):
        self.delete_blocks()
        self.pos = new_pos
        self.blocks_pos = blocks_pos
        self.create_blocks()