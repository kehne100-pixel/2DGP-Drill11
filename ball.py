from pico2d import *
import game_world
import game_framework
import math  # <-- 필요합니다

PIXEL_PER_METER = (1.0 / 0.03)  # 1pixel = 3cm, 1m = 33.33 pixel
GRAVITY = 9.8  # 중력 가속도 (m/s²)

class Ball:
    image = None

    def __init__(self, x=400, y=300, throwin_speed=15, throwin_angle=45):
        if Ball.image is None:
            Ball.image = load_image('ball21x21.png')
        self.x, self.y = x, y
        # 좌/우 발사 모두 되도록 speed 부호는 그대로 두고, 각도는 degree로 처리
        self.xv = throwin_speed * math.cos(math.radians(throwin_angle))  # m/s
        self.yv = abs(throwin_speed * math.sin(math.radians(throwin_angle)))  # m/s
        self.stopped = True if throwin_speed == 0.0 else False

    def draw(self):
        self.image.draw(self.x, self.y)
        draw_rectangle(*self.get_bb())

    def update(self):
        if self.stopped:
            return
        # 위치 업데이트
        self.x += self.xv * game_framework.frame_time * PIXEL_PER_METER
        self.y += self.yv * game_framework.frame_time * PIXEL_PER_METER
        # 중력
        self.yv -= GRAVITY * game_framework.frame_time  # m/s

    def get_bb(self):
        return self.x - 10, self.y - 10, self.x + 10, self.y + 10

    def handle_collision(self, group, other):
        # 바닥과 부딪히면 멈춘다
        if group == 'grass:ball':
            self.stopped = True
            # 바닥 위에 살짝 올려두기(파고들지 않게)
            l, b, r, t = other.get_bb()
            self.y = t + 10
        # 소년이 주운 공은 사라짐(소년이 개수 +1은 boy에서 처리)
        elif group == 'boy:ball':
            game_world.remove_object(self)
        # 좀비를 맞추면 공은 사라짐(좀비는 좀비쪽에서 축소/제거 처리)
        elif group == 'zombie:ball':
            game_world.remove_object(self)
