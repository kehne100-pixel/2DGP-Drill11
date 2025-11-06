import random
import math
import game_framework
import game_world

from pico2d import *

# zombie Run Speed
PIXEL_PER_METER = (10.0 / 0.3)  # 10 pixel 30 cm
RUN_SPEED_KMPH = 10.0  # Km / Hour
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

# zombie Action Speed
TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 10.0

animation_names = ['Walk']

class Zombie:
    images = None

    def load_images(self):
        if Zombie.images is None:
            Zombie.images = {}
            for name in animation_names:
                Zombie.images[name] = [
                    load_image("./zombie/" + name + " (%d).png" % i) for i in range(1, 11)
                ]

    def __init__(self):
        self.x, self.y = random.randint(1600 - 800, 1600), 150
        self.load_images()
        self.frame = random.randint(0, 9)  # 시작 프레임 랜덤
        self.dir = random.choice([-1, 1])  # 처음 방향 랜덤(좌/우)

        # ---- 피격 관련 상태 ----
        self.hit_count = 0
        self.scale = 1.0

    def get_bb(self):
        """
        현재 스케일을 반영한 충돌 박스 반환.
        원래 절반 크기가 100이던 것을 scale을 곱해 반영.
        """
        half_w = 100 * self.scale
        half_h = 100 * self.scale
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h

    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % FRAMES_PER_ACTION
        self.x += RUN_SPEED_PPS * self.dir * game_framework.frame_time
        if self.x > 1600:
            self.dir = -1
        elif self.x < 800:
            self.dir = 1
        self.x = clamp(800, self.x, 1600)
        pass


    def draw(self):
        if self.dir < 0:
            Zombie.images['Walk'][int(self.frame)].composite_draw(0, 'h', self.x, self.y, 200, 200)
        else:
            Zombie.images['Walk'][int(self.frame)].draw(self.x, self.y, 200, 200)
        draw_rectangle(*self.get_bb())

    def handle_event(self, event):
        pass