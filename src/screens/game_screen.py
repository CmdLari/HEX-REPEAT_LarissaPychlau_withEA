import pygame
import random

from gui import GUI
from map.map_generator import MapGenerator
from map.potion import Potion
from actors.player import Player
from actors.enemy import Enemy
from utils import (
    load_image,
    Button,
    headline_color,
    font,
    TITLE,
    save_highscore
)

class GameScreen:
    def __init__(self, screen):
        player_image = load_image("assets/visualAssets/player/player_front_a.png")

        self.screen = screen
        self.map_generator = MapGenerator()

        player_x = self.map_generator.pixel_width // 2
        player_y = self.map_generator.pixel_height // 2

        self.player = Player(position=(player_x, player_y), image=player_image, screen_size=screen.get_size(), speed=30, lifes=5.0)

        self.gui = GUI(
            screen.get_size(),
            self.player
        )

        self.elapsed_time = 0
        self.paused = False

        self.continue_button = Button(
            position=(
                screen.get_width() // 2,
                screen.get_height() // 2 + 50
            ),
            text="CONTINUE"
        )

        self.quit_requested = False

        self.quit_button = Button(
            position=(
                screen.get_width() // 2,
                screen.get_height() // 2 + 100
            ),
            text="RETURN TO TITLE"
        )        

        self.points = 0

        self.enemies = []
        self.enemy_spawn_timer = 0

        self.player_bullets = []
        self.enemy_bullets = []
        self.potions = []

        self.MAX_ENEMIES = 30
        self.spawned_enemies = 0
        self.remaining_enemies = self.MAX_ENEMIES
        self.wave_ongoing = True

        #### ENEMY DNA ####
        self.enemy_speed_min = 350
        self.enemy_speed_max = 450

        self.enemy_damage_min = 0.5
        self.enemy_damage_max = 1.5

        self.enemy_lifes_min = 1.0
        self.enemy_lifes_max = 2.0

        self.enemy_fire_rate_min  = 0.5
        self.enemy_fire_rate_max  = 1.5

        self.enemy_bullet_speed_min = 650
        self.enemy_bullet_speed_max = 750    

        self.enemy_deviationrate_min = 5.0
        self.enemy_deviationrate_max = 15.0            

        self.speed_upgrades = 0
        self.damage_upgrades = 0
        self.combi_upgrades = 0

        self.level_up_choice = None    

        self.speed_button = Button(
            position=(
                screen.get_width() // 2 - 300,
                screen.get_height() // 2 + 50
            ),
            image=load_image(
                "assets/visualAssets/speed_plus.png"
            )
        )

        self.damage_button = Button(
            position=(
                screen.get_width() // 2,
                screen.get_height() // 2 + 50
            ),
            image=load_image(
                "assets/visualAssets/damage_plus.png"
            )
        )

        self.weapon_button = Button(
            position=(
                screen.get_width() // 2 + 300,
                screen.get_height() // 2 + 50
            ),
            image=load_image(
                "assets/visualAssets/combi_plus.png"
            )
        )           

    def update(self, dt, events):

        for event in events:

            if (
                event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
            ):
                if self.gui.quit_rect.collidepoint(
                    event.pos
                ):
                                        
                    save_highscore(self.points)                    

                    self.quit_requested = True

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LSHIFT:
                    self.player.dash()
        
        if self.quit_requested:

            if self.quit_button.update(events):
                return TITLE

            return

        if self.paused:

            if self.speed_button.update(events):
                self.pick_speed_upgrade()

            elif self.damage_button.update(events):
                self.pick_damage_upgrade()

            elif self.weapon_button.update(events):
                self.pick_combi_upgrade()

            return     

        self.elapsed_time += dt

        self.enemy_spawn_timer += dt

        if self.enemy_spawn_timer >= 1:
            self.enemy_spawn_timer = 0
            self.spawn_enemies()        

        self.map_generator.update(dt)

        self.player.move(
            dt,
            self.map_generator.pixel_width,
            self.map_generator.pixel_height,
            self.map_generator
        )

        camera_x, camera_y = self.get_camera()

        if self.elapsed_time >= 1:
            self.player.shoot(
                self.player_bullets,
                camera_x,
                camera_y
            )

        for enemy in self.enemies:
            enemy.update(
                dt,
                self.player,
                self.map_generator,
                self.enemy_bullets
            )

        self.enemies = [
            enemy
            for enemy in self.enemies
            if enemy.is_alive
        ]  

        for bullet in self.enemy_bullets:

            bullet.move(dt, self.map_generator)

            if bullet.has_impacted:
                continue

            if bullet.rect.colliderect(
                self.player.get_rect()
            ):
                self.player.take_damage(
                    bullet.damage
                )

                bullet.speed = 0
                bullet.has_impacted = True
                bullet.impact(True)

        self.enemy_bullets = [
            bullet
            for bullet in self.enemy_bullets
            if bullet.is_alive
        ]

        for bullet in self.player_bullets:
            bullet.move(dt, self.map_generator)     
            if bullet.has_impacted:
                continue

            for enemy in self.enemies:

                if not enemy.is_alive:
                    continue

                if bullet.rect.colliderect(enemy.get_collision_rect()):

                    self.points += self.player.level

                    enemy.take_damage(bullet.damage)

                    bullet.speed = 0
                    bullet.has_impacted = True
                    bullet.impact(True)
                    if not enemy.is_alive:
                        if random.random() < 0.20:
                            potion = Potion(enemy.get_collision_rect().center )
                            self.potions.append(potion)
                        self.remaining_enemies -= 1

                    break 

        self.player_bullets = [
            bullet
            for bullet in self.player_bullets
            if bullet.is_alive
        ]       

        for potion in self.potions:

            if potion.is_collected:
                continue

            if potion.rect.colliderect(
                self.player.get_rect()
            ):
                potion.collect(self.player)

        self.potions = [
            potion
            for potion in self.potions
            if not potion.is_collected
        ]

        if not self.player.is_alive:

            save_highscore(self.points)

            self.quit_requested = True        

    def draw(self):

        camera_x, camera_y = self.get_camera()

        world_width = self.map_generator.pixel_width
        world_height = self.map_generator.pixel_height

        camera_x = max(
            0,
            min(camera_x, world_width - self.screen.get_width())
        )

        camera_y = max(
            0,
            min(camera_y, world_height - self.screen.get_height())
        )

        self.map_generator.draw(
            self.screen,
            camera_x,
            camera_y
        )

        for potion in self.potions:
            self.screen.blit(
                potion.image,
                (
                    potion.rect.x - camera_x,
                    potion.rect.y - camera_y
                )                
            )

        for bullet in self.player_bullets:
            self.screen.blit(
                bullet.image,
                (
                    bullet.rect.x - camera_x,
                    bullet.rect.y - camera_y
                )
            )

        for bullet in self.enemy_bullets:
            self.screen.blit(
                bullet.image,
                (
                    bullet.rect.x - camera_x,
                    bullet.rect.y - camera_y
                )
            )

        for enemy in self.enemies:
            self.screen.blit(
                enemy.image,
                (
                    enemy.rect.x - camera_x,
                    enemy.rect.y - camera_y
                )
            )        

        self.player.draw(
            self.screen,
            camera_x,
            camera_y
        )

        self.gui.draw(
            self.screen,
            self.remaining_enemies,
            self.MAX_ENEMIES,
            self.player.level,
            self.points
        )

        if self.paused:
            self.draw_pause_overlay()

        if self.quit_requested:
            self.draw_quit_overlay()            

    def get_camera(self):

        camera_x = self.player.rect.centerx - self.screen.get_width() // 2
        camera_y = self.player.rect.centery - self.screen.get_height() // 2

        world_width = self.map_generator.pixel_width
        world_height = self.map_generator.pixel_height

        camera_x = max(
            0,
            min(camera_x, world_width - self.screen.get_width())
        )

        camera_y = max(
            0,
            min(camera_y, world_height - self.screen.get_height())
        )

        return camera_x, camera_y
    
    def spawn_enemies(self):

        if self.remaining_enemies <= 15:
            self.level_up()
            return

        if self.spawned_enemies >= self.MAX_ENEMIES:
            return

        for spawner in self.map_generator.active_spawners:

            if self.spawned_enemies >= self.MAX_ENEMIES:
                break

            if not spawner.active:
                continue

            if random.random() < 0.20:

                enemy = Enemy(
                    position=(
                        spawner.rect.centerx,
                        spawner.rect.centery + 100
                    ),
                    speed= random.uniform(self.enemy_speed_min, self.enemy_speed_max),
                    damage= random.uniform(self.enemy_damage_min, self.enemy_damage_max),
                    lifes= random.uniform(self.enemy_lifes_min, self.enemy_lifes_max),
                    fire_rate= random.uniform(self.enemy_fire_rate_min, self.enemy_fire_rate_max),
                    bullet_speed= random.uniform(self.enemy_bullet_speed_min, self.enemy_bullet_speed_max),
                    deviation_rate= random.uniform(self.enemy_deviationrate_min, self.enemy_deviationrate_max)
                )

                self.enemies.append(enemy)
                self.spawned_enemies += 1

    def level_up(self):

        self.player.level += 1
        self.player.lifes = max(
            self.player.lifes,
            5.0
        )

        self.enemy_speed_min += 25
        self.enemy_speed_max += 75        

        self.enemy_damage_min += 0.25
        self.enemy_damage_max += 0.75

        self.enemy_fire_rate_min += 0.1
        self.enemy_fire_rate_max += 0.2

        self.enemy_bullet_speed_min += 25
        self.enemy_bullet_speed_max += 75

        self.enemy_lifes_min += 0.25
        self.enemy_lifes_max += 0.75        

        while len(self.enemies) > 15:
            self.enemies.pop()

        self.paused = True

    def start_next_wave(self):

        save_highscore(self.points)

        self.spawned_enemies = 0
        self.remaining_enemies = self.MAX_ENEMIES

        self.paused = False

        print(f"Wave {self.player.level}")

    def draw_pause_overlay(self):

        overlay = pygame.Surface(
            self.screen.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 180))

        self.screen.blit(overlay, (0, 0))

        title_font = pygame.font.Font(
            font,
            48
        )

        title_surface = title_font.render(
            f"WAVE {self.player.level}",
            True,
            headline_color
        )

        self.screen.blit(
            title_surface,
            (
                self.screen.get_width() // 2
                - title_surface.get_width() // 2,
                self.screen.get_height() // 2 - 180
            )
        )

        upgrade_surface = self.gui.font.render(
            "Choose an upgrade",
            True,
            headline_color
        )

        self.screen.blit(
            upgrade_surface,
            (
                self.screen.get_width() // 2
                - upgrade_surface.get_width() // 2,
                self.screen.get_height() // 2 - 100
            )
        )

        self.speed_button.draw(self.screen)
        self.damage_button.draw(self.screen)
        self.weapon_button.draw(self.screen)

        speed_text = self.gui.font.render(
            f"Speed +{self.speed_upgrades}",
            True,
            headline_color
        )

        damage_text = self.gui.font.render(
            f"Damage +{self.damage_upgrades}",
            True,
            headline_color
        )

        combi_text = self.gui.font.render(
            f"Firing Speed +{self.combi_upgrades}",
            True,
            headline_color
        )

        self.screen.blit(
            speed_text,
            (
                self.speed_button.rect.centerx
                - speed_text.get_width() // 2,
                self.speed_button.rect.bottom + 10
            )
        )

        self.screen.blit(
            damage_text,
            (
                self.damage_button.rect.centerx
                - damage_text.get_width() // 2,
                self.damage_button.rect.bottom + 10
            )
        )

        self.screen.blit(
            combi_text,
            (
                self.weapon_button.rect.centerx
                - combi_text.get_width() // 2,
                self.weapon_button.rect.bottom + 10
            )
        )       

    def draw_quit_overlay(self):

        overlay = pygame.Surface(
            self.screen.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 200))

        self.screen.blit(overlay, (0, 0))

        title_font = pygame.font.Font(
            font,
            48
        )

        title_surface = title_font.render(
            "GAME OVER",
            True,
            headline_color
        )

        self.screen.blit(
            title_surface,
            (
                self.screen.get_width() // 2
                - title_surface.get_width() // 2,
                self.screen.get_height() // 2 - 120
            )
        )

        score_surface = self.gui.font.render(
            f"You reached {self.points} points",
            True,
            headline_color
        )

        self.screen.blit(
            score_surface,
            (
                self.screen.get_width() // 2
                - score_surface.get_width() // 2,
                self.screen.get_height() // 2 - 40
            )
        )

        self.quit_button.draw(
            self.screen
        )        

    def pick_speed_upgrade(self):

        self.speed_upgrades += 1

        self.player.base_speed += 5

        self.start_next_wave()


    def pick_damage_upgrade(self):

        self.damage_upgrades += 1

        self.player.damage += 1

        self.start_next_wave()


    def pick_combi_upgrade(self):

        self.combi_upgrades += 1

        self.player.fire_rate *= 0.9
        self.player.bullet_speed += 50

        self.start_next_wave()        