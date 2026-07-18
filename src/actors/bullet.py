import pygame

from utils import load_image, load_sound
from base.moving_bobject import MovingBobject


class Bullet(MovingBobject):

    def __init__(
            self,
            position,
            image,
            direction,
            speed=800,
            damage=1,
            lifes=1.0,
            is_player_bullet=False,
            owner = None):

        super().__init__(
            position=position,
            image=image,
            speed=speed,
            damage=damage,
            lifes=lifes
        )

        self.owner = owner

        self.impact_sound = load_sound("assets/soundeffects/hurt.mp3", 0.1)

        if is_player_bullet:
            self.impact_sound = load_sound("assets/soundeffects/thump.mp3", 0.1)

        self.flight_images = [
            load_image("assets/visualAssets/bullet/bullet_enemy_a.png"),
            load_image("assets/visualAssets/bullet/bullet_enemy_b.png"),
        ]

        if is_player_bullet:
            self.flight_images = [
                load_image("assets/visualAssets/bullet/bullet_player_a.png"),
                load_image("assets/visualAssets/bullet/bullet_player_b.png"),
            ]

        self.impact_images = [
            load_image("assets/visualAssets/bullet/dmg_1.png"),
            load_image("assets/visualAssets/bullet/dmg_2.png"),
        ]

        self.images = self.flight_images

        self.direction = pygame.Vector2(direction)

        if self.direction.length() > 0:
            self.direction = self.direction.normalize()

        self.animation_timer = 0
        self.animation_frame = False

        self.has_impacted = False
        self.death_timer = 0.2

    def move(self, dt, map_generator):

        self.position += self.direction * self.speed * dt

        self.rect.center = (
            int(self.position.x),
            int(self.position.y)
        )

        self.animate(dt)

        self.check_bounds(map_generator)
        self.check_spawner_collision(map_generator)

        if self.has_impacted:
            self.death_timer -= dt

            if self.death_timer <= 0:
                self.is_alive = False

    def check_bounds(self, map_generator):

        if (
            self.rect.right < 0
            or self.rect.left > map_generator.pixel_width
            or self.rect.bottom < 0
            or self.rect.top > map_generator.pixel_height
        ):
            self.is_alive = False

    def check_spawner_collision(self, map_generator):

        if self.has_impacted:
            return

        if map_generator.collides_with_spawner(self.rect):
            self.speed = 0
            self.has_impacted = True
            self.impact()

    def impact(self, enemy=None):
        self.images = self.impact_images

        if enemy is not None:
            self.impact_sound.play()

        elif self.owner is not None:
            self.owner.hit_player += 1
            self.owner.damage_dealt += self.damage

    def animate(self, dt):
        self.animation_timer += dt

        if self.animation_timer >= 0.1:
            self.animation_timer = 0
            self.animation_frame = not self.animation_frame

        self.image = (
            self.images[1]
            if self.animation_frame
            else self.images[0]
        )
