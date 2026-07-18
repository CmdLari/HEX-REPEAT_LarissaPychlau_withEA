import pygame
import random

from base.player_bobject import PlayerBobject
from actors.bullet import Bullet
from utils import load_image, load_sound


class Player(PlayerBobject):
    def __init__(
        self,
        position,
        image,
        screen_size,
        speed=1,
        is_alive=True,
        damage=1.0,
        animation=None,
        impact_animation=None,
        lifes=1.0,
        bullet_speed = 800,
        hits_over_time=0,
        dmg_taken_over_time=0,
        level=1
    ):
        super().__init__(
            position,
            image,
            speed,
            is_alive,
            damage,
            animation,
            impact_animation,
            lifes
        )

        self.bullet_speed = bullet_speed
        self.time_in_level = 0
        self.time_in_old_level = 0

        self.base_speed = speed

        self.is_dashing = False

        self.dash_duration = 0.1
        self.dash_timer = 0

        self.dash_cooldown = 1.0
        self.dash_cooldown_timer = 0

        self.fire_rate = 0.05
        self.fire_timer = 0

        self.position = pygame.Vector2(position)

        self.step_sounds = [
            load_sound("assets/soundeffects/footsteps/step1.mp3", 0.5),
            load_sound("assets/soundeffects/footsteps/step2.mp3", 0.5),
            load_sound("assets/soundeffects/footsteps/step3.mp3", 0.5),
        ]

        self.dash_sound = load_sound("assets/soundeffects/dash.mp3", 0.3)

        self.was_colliding = False

        self.step_sound_played = False

        self.images = [
            load_image("assets/visualAssets/player/player_back_a.png"),
            load_image("assets/visualAssets/player/player_back_b.png"),
            load_image("assets/visualAssets/player/player_front_a.png"),
            load_image("assets/visualAssets/player/player_front_b.png"),
            load_image("assets/visualAssets/player/player_left_a.png"),
            load_image("assets/visualAssets/player/player_left_b.png"),
            load_image("assets/visualAssets/player/player_right_a.png"),
            load_image("assets/visualAssets/player/player_right_b.png"),
        ]

        fov_image = load_image("assets/visualAssets/gui/shader.png")

        self.fov = pygame.transform.scale(
            fov_image,
            (screen_size[0] * 2, screen_size[1] * 2)
        )

        self.direction = "front"

        self.animation_timer = 0
        self.animation_frame = False

    def draw(self, surface, camera_x, camera_y):
        surface.blit(
            self.image,
            (
                self.rect.x - camera_x,
                self.rect.y - camera_y
            )
        )

        player_screen_x = self.rect.centerx - camera_x
        player_screen_y = self.rect.centery - camera_y

        fov_rect = self.fov.get_rect(
            center=(
                player_screen_x,
                player_screen_y
            )
        )

        surface.blit(self.fov, fov_rect)

    def get_collision_rect(self):
        collision_width = self.rect.width // 3
        collision_height = self.rect.height // 4

        return pygame.Rect(
            self.rect.centerx - collision_width // 2,
            self.rect.bottom - collision_height,
            collision_width,
            collision_height
        )
    
    def get_rect(self):
        return pygame.Rect(
            self.rect.centerx - self.rect.width // 2,
            self.rect.bottom - self.rect.height,
            self.rect.width,
            self.rect.height
        )


    def move(self, dt, world_width, world_height, map_generator):
        self.time_in_level += dt

        keys = pygame.key.get_pressed()

        collision_occurred = False

        if self.fire_timer > 0:
            self.fire_timer -= dt

        if self.dash_cooldown_timer > 0:
            self.dash_cooldown_timer -= dt

        if self.is_dashing:
            self.dash_timer -= dt

            if self.dash_timer <= 0:
                self.is_dashing = False

        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1

        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1

        movement = pygame.Vector2(dx, dy)

        moving = movement.length() > 0

        if moving:

            current_speed = self.base_speed

            if self.is_dashing:
                current_speed *= 4

            movement = movement.normalize() * current_speed
            
            if dx < 0:
                self.direction = "left"

            elif dx > 0:
                self.direction = "right"

            elif dy < 0:
                self.direction = "back"

            elif dy > 0:
                self.direction = "front"            

        if moving:
            self.animation_timer += dt

            if self.animation_timer >= 0.1:
                self.animation_timer = 0
                self.animation_frame = not self.animation_frame

                random.choice(self.step_sounds).play()

        else:
            self.animation_frame = False
            self.animation_timer = 0                

        old_x = self.position.x

        self.position.x += movement.x

        self.position.x = max(
            0,
            min(
                self.position.x,
                world_width - self.rect.width
            )
        )

        self.rect.x = int(self.position.x)

        if map_generator.collides_with_spawner(self.get_collision_rect()):
            self.position.x = old_x
            self.rect.x = int(self.position.x)
            collision_occurred = True

        old_y = self.position.y

        self.position.y += movement.y

        self.position.y = max(
            0,
            min(
                self.position.y,
                world_height - self.rect.height
            )
        )

        self.rect.y = int(self.position.y)

        if map_generator.collides_with_spawner(self.get_collision_rect()):
            self.position.y = old_y
            self.rect.y = int(self.position.y)
            collision_occurred = True

        self.was_colliding = collision_occurred
            
        self.update_sprite()

    def update_sprite(self):

        if self.direction == "front":
            self.image = self.images[3] if self.animation_frame else self.images[2]

        elif self.direction == "back":
            self.image = self.images[1] if self.animation_frame else self.images[0]

        elif self.direction == "left":
            self.image = self.images[5] if self.animation_frame else self.images[4]

        elif self.direction == "right":
            self.image = self.images[7] if self.animation_frame else self.images[6]

        if self.is_dashing:
            self.image.set_alpha(180)
        else:
            self.image.set_alpha(255)

    def dash(self):

        if self.is_dashing:
            return

        if self.dash_cooldown_timer > 0:
            return

        self.is_dashing = True
        self.dash_sound.play()
        self.dash_timer = self.dash_duration
        self.dash_cooldown_timer = self.dash_cooldown

    def shoot(self, bullets, camera_x, camera_y):

        if self.fire_timer > 0:
            return

        self.fire_timer = self.fire_rate

        mouse_x, mouse_y = pygame.mouse.get_pos()

        world_mouse_x = mouse_x + camera_x
        world_mouse_y = mouse_y + camera_y

        direction = pygame.Vector2(
            world_mouse_x - self.rect.centerx,
            world_mouse_y - self.rect.centery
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
            image=load_image("assets/visualAssets/bullet/bullet_player_a.png"),
            direction=direction,
            speed=self.bullet_speed,
            damage=self.damage,
            is_player_bullet=True
        )

        bullets.append(bullet)

    def take_damage(self, damage):

        self.lifes -= damage

        if self.lifes <= 0:
            self.is_alive = False
