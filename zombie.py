import random
import game_framework
import game_world
from pico2d import *

# zombie Run Speed
PIXEL_PER_METER = (10.0 / 0.3)
RUN_SPEED_KMPH = 10.0
RUN_SPEED_MPM = (RUN_SPEED_KMPH * 1000.0 / 60.0)
RUN_SPEED_MPS = (RUN_SPEED_MPM / 60.0)
RUN_SPEED_PPS = (RUN_SPEED_MPS * PIXEL_PER_METER)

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
                Zombie.images[name] = [load_image("./zombie/" + name + " (%d).png" % i) for i in range(1, 11)]

    def __init__(self):
        self.x, self.y = random.randint(1600 - 800, 1600), 150
        self.load_images()
        self.frame = random.randint(0, 9)
        self.dir = random.choice([-1, 1])
        # --- 추가 ---
        self.hit_count = 0  # 맞은 횟수 (2회면 제거)
        self.scale = 1.0  # 1.0 -> (1회 피격) 0.5

    def get_bb(self):
        half_w = 100 * self.scale
        half_h = 100 * self.scale
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h


    def update(self):
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % FRAMES_PER_ACTION
        self.x += RUN_SPEED_PPS * self.dir * game_framework.frame_time
        if self.x > 1600: self.dir = -1
        elif self.x < 800: self.dir = 1
        self.x = clamp(800, self.x, 1600)

    def draw(self):
        w = int(200 * self.scale)
        h = int(200 * self.scale)
        if self.dir < 0:
            Zombie.images['Walk'][int(self.frame)].composite_draw(0, 'h', self.x, self.y, w, h)
        else:
            Zombie.images['Walk'][int(self.frame)].draw(self.x, self.y, w, h)
        draw_rectangle(*self.get_bb())


    def handle_collision(self, group, other):
        if group == 'zombie:ball':
            # 바닥에서 멈춘 공은 무시
            if getattr(other, 'stopped', False):
                return

            self.hit_count += 1
            if self.hit_count >= 2:
                game_world.remove_object(self)
                return

            # 한 번 맞으면 절반 크기
            self.scale = 0.5

            # 바닥 위에 딱 붙도록 y 재배치 (잔디 top=50)
            GROUND_TOP = 50  # grass.get_bb()의 top 값과 동일. :contentReference[oaicite:3]{index=3}
            half_h = 100 * self.scale
            self.y = GROUND_TOP + half_h

