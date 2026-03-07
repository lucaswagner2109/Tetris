from core.state import State
from core.scene import Scene
from tetris.shape import Shape

class Play(State):
    def on_enter(self):
        self.all_sprites = Scene()

        Shape(
            type="I",
            pos=(160,160),
            groups=self.all_sprites
        )

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        self.all_sprites.update()

    def draw(self):
        self.all_sprites.draw()

    def __repr__(self):
        return "Play"