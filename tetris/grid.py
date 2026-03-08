from re import M
from tkinter import N

from tetris.config import TetrisConfig

class Cell:
    def __init__(self, pos):
        self.pos = pos
        self.block = None

    def is_occupied(self):
        return not self.block

    def set_block(self, block):
        self.block = block
    
    def delete_block(self):
        if self.is_occupied():
            self.block.kill()
            self.block = None

class Row:
    def __init__(self, pos, n_cells):
        self.pos = pos
        self.cells = []

        self.create(n_cells)
        print(self.pos)

    def create(self, n_cells):
        b = TetrisConfig.block_size
        for i in range(0, n_cells):
            self.cells.append(
                Cell(
                    pos=(self.pos[0] + i*b, self.pos[1])
                )
            )

    def is_full(self):
        return all([cell.is_occupied() for cell in self.cells])
    
class Grid:
    def __init__(self, pos, size):
        self.pos = pos
        self.rows = []

        self.create(size)

    def create(self, size):
        x, y = size
        b = TetrisConfig.block_size
        for i in range(0, y):
            self.rows.append(
                Row(
                    pos=(self.pos[0], i*b),
                    n_cells=x 
                )
            )

    def get_all_cells(self):
        cells = []
        for row in self.rows:
            cells.extend(row.cells)
        return cells