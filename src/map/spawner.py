import random
from base.bobject import Bobject
from utils import load_image


class Spawner(Bobject):

    def __init__(self, position, image):
        super().__init__(position, image)

        self.active = False

        self.spawner_active_image = load_image(
            "assets/visualAssets/spawners/spawner_active.png"
        )

        self.spawner_active_imageb = load_image(
            "assets/visualAssets/spawners/spawner_activeb.png"
        )

        self.animation_timer = 0
        self.animation_frame = random.choice([True, False])
    def activate(self):
        self.active = True

    def update(self, dt):

        if not self.active:
            return

        self.animation_timer += dt

        if self.animation_timer >= 0.25:
            self.animation_timer = 0
            self.animation_frame = not self.animation_frame

    def draw(self, surface, camera_x=0, camera_y=0):
        self.blit_image(surface, camera_x, camera_y)

        if self.active:
            overlay = (
                self.spawner_active_image
                if self.animation_frame
                else self.spawner_active_imageb
            )

            surface.blit(
                overlay,
                (
                    self.rect.x - camera_x,
                    self.rect.y - camera_y
                )
            )