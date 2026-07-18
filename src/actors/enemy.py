import pygame
import random

from base.character_bobject import CharacterBobject
from actors.bullet import Bullet
from utils import load_image


class Enemy(CharacterBobject):

    def __init__(
            self,
            position,
            speed=200,
            damage=1.0,
            lifes=1.0,
            fire_rate=1.0,
            bullet_speed=400,
            deviation_rate=15.0):

        super().__init__(
            position=position,
            image=load_image(
                "assets/visualAssets/book/book_a.png"
            ),
            speed=speed,
            damage=damage,
            lifes=lifes
        )

        #################
        #################
        #FITNESS FACTORS#
        #################
        #################

        self.time_alive = 0
        self.hit_player = 0
        self.hit_by_player = 0
        self.damage_dealt = 0

        #################
        #################

        self.images = [
            load_image("assets/visualAssets/book/book_a.png"),
            load_image("assets/visualAssets/book/book_b.png"),
        ]

        if self.damage >= 2.0:
            self.images = [
                load_image("assets/visualAssets/book/book1_a.png"),
                load_image("assets/visualAssets/book/book1_b.png"),
            ]

        if self.damage >= 2.5:
            self.images = [
                load_image("assets/visualAssets/book/book2_a.png"),
                load_image("assets/visualAssets/book/book2_b.png"),
            ]

        if self.damage >= 3.0:
            self.images = [
                load_image("assets/visualAssets/book/book3_a.png"),
                load_image("assets/visualAssets/book/book3_b.png"),
            ]

        if self.damage >= 3.5:
            self.images = [
                load_image("assets/visualAssets/book/book4_a.png"),
                load_image("assets/visualAssets/book/book4_b.png"),
            ]

        if self.damage >= 4.0:
            self.images = [
                load_image("assets/visualAssets/book/book5_a.png"),
                load_image("assets/visualAssets/book/book5_b.png"),
            ]

        if self.damage >= 4.5:
            self.images = [
                load_image("assets/visualAssets/book/book6_a.png"),
                load_image("assets/visualAssets/book/book6_b.png"),
            ]                             

        if self.damage >= 5.0:
            self.images = [
                load_image("assets/visualAssets/book/book7_a.png"),
                load_image("assets/visualAssets/book/book7_b.png"),
            ]

        if self.damage >= 5.5:
            self.images = [
                load_image("assets/visualAssets/book/book8_a.png"),
                load_image("assets/visualAssets/book/book8_b.png"),
            ]                 

        self.position = pygame.Vector2(position)
    
        self.animation_timer = 0
        self.animation_frame = False

        self.fire_rate = fire_rate
        self.fire_timer = 0

        self.bullet_speed = bullet_speed

        self.deviation_rate = deviation_rate

        self.current_deviation = 0

        self.target_deviation = random.uniform(
            -self.deviation_rate,
            self.deviation_rate
        )

        self.deviation_timer = 0       

    def move(self, dt, player, map_generator):

        self.deviation_timer += dt

        if self.deviation_timer >= 1.0:
            self.deviation_timer = 0

            self.target_deviation = random.uniform(
                -self.deviation_rate,
                self.deviation_rate
            )


        self.current_deviation += (
            self.target_deviation
            - self.current_deviation
        ) * 3 * dt

        direction = pygame.Vector2(
            player.rect.centerx - self.rect.centerx,
            player.rect.centery - self.rect.centery
        )

        if direction.length() > 0:

            direction = direction.normalize()

            direction = direction.rotate(
                self.current_deviation
            )

            movement = direction * self.speed * dt

            old_x = self.position.x

            self.position.x += movement.x
            self.rect.centerx = int(self.position.x)

            if map_generator.collides_with_spawner(
                self.get_collision_rect()
            ):
                self.position.x = old_x
                self.rect.centerx = int(self.position.x)

            old_y = self.position.y

            self.position.y += movement.y
            self.rect.centery = int(self.position.y)

            if map_generator.collides_with_spawner(
                self.get_collision_rect()
            ):
                self.position.y = old_y
                self.rect.centery = int(self.position.y)

        self.animate(dt)

    def animate(self, dt):

        self.animation_timer += dt

        if self.animation_timer >= 0.15:
            self.animation_timer = 0
            self.animation_frame = not self.animation_frame

        self.image = (
            self.images[1]
            if self.animation_frame
            else self.images[0]
        )

    def get_collision_rect(self):
        collision_width = self.rect.width // 2
        collision_height = self.rect.height // 2

        return pygame.Rect(
            self.rect.centerx - collision_width // 2,
            self.rect.centery - collision_height // 2,
            collision_width,
            collision_height
        )        

    def take_damage(self, damage):

        self.hit_by_player += 1

        self.lifes -= damage

        if self.lifes <= 0:
            self.is_alive = False

    def shoot(self, player, enemy_bullets):

        if self.fire_timer > 0:
            return

        self.fire_timer = self.fire_rate

        direction = pygame.Vector2(
            player.rect.centerx - self.rect.centerx,
            player.rect.centery - self.rect.centery
        )

        if direction.length() == 0:
            return

        direction = direction.normalize()

        spawn_position = pygame.Vector2(
            self.rect.centerx,
            self.rect.centery
        ) + direction * 32

        bullet = Bullet(
            position=spawn_position,
            image=load_image(
                "assets/visualAssets/bullet/bullet_player_a.png"
            ),
            direction=direction,
            speed=self.bullet_speed,
            damage=self.damage,
            owner=self
        )

        enemy_bullets.append(bullet)

    def update(self, dt, player, map_generator, enemy_bullets):

        self.time_alive += dt

        self.move(dt, player, map_generator)

        if self.fire_timer > 0:
            self.fire_timer -= dt

        self.shoot(player, enemy_bullets)