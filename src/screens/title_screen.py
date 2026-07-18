import pygame

from utils import (
    Button,
    background_color,
    load_sound,
    load_highscore,
    TITLE,
    INGAME,
    ABOUT,
    QUIT,
    font,
    copy_color,
    copy_size,
    headline_color,
    headline_size,
    button_bg_color,
    button_color,
    load_image
)

class TitleScreen:
    def __init__(self, screen):
        self.screen = screen

        center_x = screen.get_width() // 2
        center_y = screen.get_height() // 2

        button_sound = load_sound(
            "assets/soundeffects/button.mp3"
        )

        self.new_game_button = Button(
            text="NEW GAME",
            position=(center_x, center_y + 150),
            sound=button_sound
        )

        self.about_button = Button(
            text="ABOUT",
            position=(center_x, center_y + 50),
            sound=button_sound
        )

        self.quit_button = Button(
            text="QUIT",
            position=(center_x, center_y + 250),
            sound=button_sound
        )

        self.instructions = [
            "HOW TO PLAY",
            "",
            "WASD / ARROWS - Move",
            "SHIFT - Dash",
            "",
            "Your character shoots automatically", 
            "at the mouse cursor.",
            "",
            "Defeat enemy waves to gain levels.",
            "",
            "Choose one upgrade after each wave.",
            "",
            "Collect potions to restore health.",
            "",
            "Survive as long as possible", 
            "and beat the highscore!"
        ]

        self.background_frame = load_image(
            "assets/visualAssets/gui/gui_bg.png"
        )

        self.background_frame = pygame.transform.scale(
            self.background_frame,
            screen.get_size()
        )

        self.foreground_frame = load_image(
            "assets/visualAssets/gui/gui_frame.png"
        )

        self.foreground_frame = pygame.transform.scale(
            self.foreground_frame,
            screen.get_size()
        )

        self.show_about = False

        self.back_button = Button(
            text="BACK",
            position=(
                center_x,
                center_y + 500
            ),
            sound=button_sound
        )

        self.logo = load_image(
            "assets/visualAssets/logo.png"
        )

        self.logo = pygame.transform.scale(
            self.logo,
            (
                self.logo.get_width() * 2,
                self.logo.get_height() * 2
            )
        )        

    def update(self, events):

        for event in events:
            if event.type == pygame.QUIT:
                return QUIT

        if self.new_game_button.update(events):
            return INGAME

        if self.about_button.update(events):
            self.show_about = True

        if self.quit_button.update(events):
            return QUIT

        if self.show_about:

            if self.back_button.update(events):
                self.show_about = False

        return TITLE

    def draw(self):

        self.screen.fill(background_color)

        self.screen.blit(
            self.background_frame,
            (0, 0)
        )

        highscore = load_highscore()

        font_small = pygame.font.Font(
            font,
            headline_size
        )


        text_font = pygame.font.Font(
            font,
            headline_size
        )        

        title_font = pygame.font.Font(
            font,
            48
        )

        if not self.show_about:

            # Draw logo
            logo_x = (
                self.screen.get_width() // 2
                - self.logo.get_width() // 2
            )

            logo_y = (
                self.screen.get_height() // 2
                - 700
            )

            self.screen.blit(
                self.logo,
                (logo_x, logo_y)
            )

            self.about_button.draw(self.screen)
            self.new_game_button.draw(self.screen)
            self.quit_button.draw(self.screen)        

        #
        # Main Menu
        #
        if not self.show_about:

            self.about_button.draw(self.screen)
            self.new_game_button.draw(self.screen)
            self.quit_button.draw(self.screen)

            highscore_title = text_font.render(
                "HIGHSCORE",
                True,
                headline_color
            )

            highscore_text = title_font.render(
                str(highscore),
                True,
                copy_color
            )

            self.screen.blit(
                highscore_title,
                (
                    self.screen.get_width() // 2
                    - highscore_title.get_width() // 2,
                    self.screen.get_height() // 2 + 350
                )
            )

            self.screen.blit(
                highscore_text,
                (
                    self.screen.get_width() // 2
                    - highscore_text.get_width() // 2,
                    self.screen.get_height() // 2 + 390
                )
            )

        #
        # About Overlay
        #
        if self.show_about:
            self.draw_about_overlay()

        self.screen.blit(
            self.foreground_frame,
            (0, 0)
        )

    def draw_about_overlay(self):

        overlay = pygame.Surface(
            self.screen.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 220))

        self.screen.blit(overlay, (0, 0))

        title_font = pygame.font.Font(
            font,
            48
        )

        text_font = pygame.font.Font(
            font,
            headline_size
        )

        title_surface = title_font.render(
            "ABOUT",
            True,
            headline_color
        )

        self.screen.blit(
            title_surface,
            (
                self.screen.get_width() // 2
                - title_surface.get_width() // 2,
                60
            )
        )

        #
        # LEFT COLUMN - CREDITS
        #

        left_x = 700
        left_y = 180

        credits_lines = [
            "CREDITS",
            "",
            "Illustration, graphics, programming",
            "and game design:",
            "",
            "Larissa Pychlau",
            "",
            "Technology",
            "",
            "Developed using Pygame",
            "Licensed under the LGPL",
            "",
            "Audio",
            "",
            "Music provided via Pixabay",
            "",
            "Included tracks:",
            "",
            "Geoff Harvey - The Sorcerer",
            "(Title Theme)",
            "",
            "Alexander Nakarada - Wanderer",
            "(Gameplay Theme)"
        ]

        for line in credits_lines:

            color = copy_color

            if line in [
                "CREDITS",
                "Larissa Pychlau",
                "Technology",
                "Audio",
                "Included tracks:"
            ]:
                color = headline_color

            text_surface = text_font.render(
                line,
                True,
                color
            )

            self.screen.blit(
                text_surface,
                (
                    left_x,
                    left_y
                )
            )

            left_y += 30

        #
        # RIGHT COLUMN - HOW TO PLAY
        #

        right_x = self.screen.get_width() // 2 + 300
        right_y = 180

        for i, line in enumerate(self.instructions):

            color = copy_color

            if i == 0:
                color = headline_color

            text_surface = text_font.render(
                line,
                True,
                color
            )

            self.screen.blit(
                text_surface,
                (
                    right_x,
                    right_y
                )
            )

            right_y += 30

        self.back_button.draw(
            self.screen
        )