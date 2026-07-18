import pygame
import math

from utils import load_image, font, headline_size, headline_color, copy_color, button_bg_color, button_color, background_color


class GUI:
    def __init__(self, screen_size, player):
        self.screen_width, self.screen_height = screen_size
        self.player = player

        self.hurt1_image = load_image(
            "assets/visualAssets/gui/hurt1.png"
        )

        self.hurt2_image = load_image(
            "assets/visualAssets/gui/hurt2.png"
        )

        self.hurt1_image = pygame.transform.scale(
            self.hurt1_image,
            (self.screen_width, self.screen_height)
        )

        self.hurt2_image = pygame.transform.scale(
            self.hurt2_image,
            (self.screen_width, self.screen_height)
        )        

        self.quit_icon = load_image(
            "assets/visualAssets/gui/icon_quit.png"
        )

        self.quit_rect = self.quit_icon.get_rect(
            topright=(
                self.screen_width - 30,
                10
            )
        )

        self.frame_image = load_image(
            "assets/visualAssets/gui/gui_frame.png"
        )

        self.frame_image = pygame.transform.scale(
            self.frame_image,
            (self.screen_width, self.screen_height)
        )

        self.heart_image = load_image(
            "assets/visualAssets/gui/heart.png"
        )

        self.heart_spacing = 10
        self.heart_margin = 20

        self.font = pygame.font.Font(font, headline_size)

        self.dash_up_image = load_image(
            "assets/visualAssets/gui/dash_up.png"
        )

        self.dash_down_image = load_image(
            "assets/visualAssets/gui/dash_down.png"
        )        

    def draw(
        self,
        surface,
        remaining_enemies,
        max_enemies,
        player_level,
        points
    ):
        self.draw_enemy_counter(
            surface,
            remaining_enemies,
            max_enemies,
            player_level
        )

        self.draw_hearts(surface)

        self.draw_points(
            surface,
            points
        )     

        self.draw_dash_status(surface)

        surface.blit(
            self.quit_icon,
            self.quit_rect
        )   

        if self.player.lifes <= 2:
            surface.blit(
                self.hurt2_image,
                (0, 0)
            )

        elif self.player.lifes <= 4:
            surface.blit(
                self.hurt1_image,
                (0, 0)
            )        

        surface.blit(self.frame_image, (0, 0))

    def draw_hearts(self, surface):

        display_lifes = math.ceil(self.player.lifes)

        text_surface = self.font.render(
            "LIFES:",
            True,
            headline_color
        )

        heart_y = self.heart_margin

        count_surface = self.font.render(
            f"x {display_lifes}",
            True,
            headline_color
        )

        total_width = (
            text_surface.get_width()
            + 10
            + self.heart_image.get_width()
            + 10
            + count_surface.get_width()
        )

        total_width = (
            text_surface.get_width()
            + 10
            + self.heart_image.get_width()
            + 10
            + count_surface.get_width()
        )

        spacing = 50

        start_x = (
            self.quit_rect.left
            - spacing
            - total_width
        )

        surface.blit(
            text_surface,
            (start_x, heart_y)
        )

        heart_x = start_x + text_surface.get_width() + 10

        surface.blit(
            self.heart_image,
            (heart_x, heart_y + 10)
        )

        count_x = heart_x + self.heart_image.get_width() + 10

        surface.blit(
            count_surface,
            (count_x, heart_y)
        )

    def draw_enemy_counter(
        self,
        surface,
        remaining_enemies,
        max_enemies,
        player_level
    ):
        text = (
            f"Level: {player_level}  |||   "
            f"Enemies Left: {remaining_enemies-15}"
        )

        text_surface = self.font.render(
            text,
            True,
            headline_color
        )

        x = 40
        y = 20

        surface.blit(
            text_surface,
            (x, y)
        )

        bar_width = 250
        bar_height = 8

        bar_x = x
        bar_y = y + text_surface.get_height() + 5

        progress = 0

        effective_remaining = max(
            0,
            remaining_enemies - 10
        )

        progress = 1 - (
            effective_remaining /
            (max_enemies - 10)
        )

        pygame.draw.rect(
            surface,
            headline_color,
            (bar_x, bar_y, bar_width, bar_height),
            2
        )

        pygame.draw.rect(
            surface,
            headline_color,
            (
                bar_x,
                bar_y,
                int(bar_width * progress),
                bar_height
            )
        )     

    def draw_points(
        self,
        surface,
        points
    ):
        text_surface = self.font.render(
            f"POINTS: {points}",
            True,
            headline_color
        )

        padding_x = 15
        padding_y = 10

        box_width = (
            text_surface.get_width()
            + padding_x * 2
        )

        box_height = (
            text_surface.get_height()
            + padding_y * 2
        )

        box_x = (
            self.screen_width // 2
            - box_width // 2
        )

        box_y = 10

        pygame.draw.rect(
            surface,
            button_bg_color,
            (box_x, box_y, box_width, box_height)
        )

        pygame.draw.rect(
            surface,
            button_color,
            (box_x, box_y, box_width, box_height),
            2
        )

        surface.blit(
            text_surface,
            (
                box_x + padding_x,
                box_y + padding_y
            )
        )

    def draw_dash_status(self, surface):

        margin = 40

        display_lifes = math.ceil(self.player.lifes)

        text_surface = self.font.render(
            "LIFES:",
            True,
            headline_color
        )

        count_surface = self.font.render(
            f"x {display_lifes}",
            True,
            headline_color
        )

        total_life_width = (
            text_surface.get_width()
            + 10
            + self.heart_image.get_width()
            + 10
            + count_surface.get_width()
        )

        life_start_x = (
            self.quit_rect.left
            - 50
            - total_life_width
        )

        if self.player.dash_cooldown_timer <= 0:
            icon = self.dash_up_image
        else:
            icon = self.dash_down_image

        x = (
            life_start_x
            - margin
            - icon.get_width()
        )

        y = 27

        surface.blit(
            icon,
            (x, y)
        )

        if self.player.dash_cooldown_timer > 0:

            timer_surface = self.font.render(
                f"{self.player.dash_cooldown_timer:.1f}",
                True,
                headline_color
            )

            surface.blit(
                timer_surface,
                (
                    x - timer_surface.get_width() - 10,
                    y + icon.get_height() // 2 -3
                    - timer_surface.get_height() // 2
                )
            )