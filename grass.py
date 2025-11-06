from pico2d import *
import game_world

class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def update(self): pass

    def draw(self):
        self.image.draw(400, 30)
        self.image.draw(1200, 30)
        draw_rectangle(*self.get_bb())

    def get_bb(self):
        return 0, 0, 1600, 50

    def handle_collision(self, group, other):
        # 잔디는 없어지지 않는다. 공만 멈춘다.
        if group == 'grass:ball':
            other.stopped = True
            l, b, r, t = self.get_bb()
            other.y = t + 10
