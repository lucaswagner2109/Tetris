class Timer:
    def __init__(self, interval):
        self.interval = interval
        self.t = 0.0

    def tick(self, dt:float):
        self.t += dt
        return self.t >= self.interval
    
    def reset(self):
        self.t = 0.0