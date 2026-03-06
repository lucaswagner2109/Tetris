import sys

from core.game import Game
from states.title import Title

def main():
    debug = "debug" in sys.argv
    game = Game()
    game.states.push(Title(game))
    game.run(debug)

if __name__ == "__main__":
    main()