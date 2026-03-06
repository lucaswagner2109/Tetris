class State():
    def __init__(self, game):
        self.game = game

    def on_enter(self):
        pass

    def on_exit(self):
        pass

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):
        pass

class StateStack():
    def __init__(self):
        self._stack: list[State] = []

    def push(self, state:State):
        self._stack.append(state)
        state.on_enter()

    def pop(self):
        if not self._stack:
            return
        top = self._stack.pop()
        top.on_exit()

    def switch(self, state:State):
        self.pop()
        self.push(state)

    def peek(self):
        return self._stack[-1] if self._stack else None
    
    def handle_event(self, event):
        s = self.peek()
        if s:
            s.handle_event(event)
    
    def update(self, dt):
        s = self.peek()
        if s:
            s.update(dt)

    def draw(self, screen):
        s = self.peek()
        if s:
            s.draw(screen)

    def empty(self):
        return not self._stack