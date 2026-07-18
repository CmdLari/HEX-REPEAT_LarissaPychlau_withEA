import pygame
import sys
import os
import json

TITLE = "TITLE"
INGAME = "INGAME"
ABOUT = "ABOUT"
QUIT = "QUIT"

_IMAGE_CACHE: dict[str, pygame.Surface] = {}

HIGHSCORE_FILE = "highscore.json"

###############
###############

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

###############
###############

font = resource_path("assets/fonts/Grenze-Regular.ttf")

copy_size = 16
headline_size = 24
button_size = 32

copy_color = (242, 228, 199)
headline_color = (217, 230, 140)
button_color = (129, 108, 175)
button_bg_color = (34, 24, 32)
background_color = (26, 0, 1)

###############
###############

def load_image(path: str) -> pygame.Surface:
    full_path = resource_path(path)

    if full_path in _IMAGE_CACHE:
        return _IMAGE_CACHE[full_path]

    img = pygame.image.load(full_path).convert_alpha()
    _IMAGE_CACHE[full_path] = img
    return img

def scale2x(surface: pygame.Surface) -> pygame.Surface:
    w, h = surface.get_size()
    return pygame.transform.scale(surface, (w * 2, h * 2))

def scale1_5x(surface: pygame.Surface) -> pygame.Surface:
    w, h = surface.get_size()
    return pygame.transform.scale(
        surface,
        (int(w * 1.5), int(h * 1.5)))

def scale_to_max(img: pygame.Surface, max_size: int = 64) -> pygame.Surface:
    w, h = img.get_size()
    scale = max_size / max(w, h)

    new_w = int(w * scale)
    new_h = int(h * scale)

    return pygame.transform.smoothscale(img, (new_w, new_h))

###############
###############

_SOUND_CACHE = {}

def load_sound(path, volume=1.0):
    full_path = resource_path(path)

    if full_path in _SOUND_CACHE:
        return _SOUND_CACHE[full_path]

    sound = pygame.mixer.Sound(full_path)
    sound.set_volume(volume)

    _SOUND_CACHE[full_path] = sound

    return sound


###############
###############

font = resource_path("assets/fonts/Grenze-Regular.ttf")

copy_size = 16
headline_size = 24
button_size = 32

copy_color = (242, 228, 199)
headline_color = (217, 230, 140)
button_color = (129, 108, 175)
button_bg_color = (34, 24, 32)
background_color = (26, 0, 1)


class Button:
    def __init__(
        self,
        position,
        text=None,
        image=None,
        clicked_image=None,
        font_size=button_size,
        text_color=button_color,
        sound=None,
        enabled=True
    ):
        self.sound = sound
        self.enabled = enabled

        if text is not None:
            button_font = pygame.font.Font(font, font_size)

            text_surface = button_font.render(
                text,
                True,
                text_color
            )

            padding_x = 40
            padding_y = 15

            width = text_surface.get_width() + (padding_x * 2)
            height = text_surface.get_height() + (padding_y * 2)

            self.image = pygame.Surface(
                (width, height),
                pygame.SRCALPHA
            )

            self.image.fill(button_bg_color)

            pygame.draw.rect(
                self.image,
                text_color,
                self.image.get_rect(),
                2
            )

            self.image.blit(
                text_surface,
                (
                    (width - text_surface.get_width()) // 2,
                    (height - text_surface.get_height()) // 2
                )
            )

            clicked_text_surface = button_font.render(
                text,
                True,
                background_color
            )

            self.clicked_image = pygame.Surface(
                (width, height),
                pygame.SRCALPHA
            )

            self.clicked_image.fill(text_color)

            pygame.draw.rect(
                self.clicked_image,
                text_color,
                self.clicked_image.get_rect(),
                2
            )

            self.clicked_image.blit(
                clicked_text_surface,
                (
                    (width - clicked_text_surface.get_width()) // 2,
                    (height - clicked_text_surface.get_height()) // 2
                )
            )

        else:
            self.image = image
            self.clicked_image = clicked_image

        self.rect = self.image.get_rect(center=position)
        self.clicked = False

    def update(self, events):
        if not self.enabled:
            return False

        self.clicked = False

        for event in events:
            if (
                event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
                and self.rect.collidepoint(event.pos)
            ):
                self.clicked = True

                if self.sound:
                    self.sound.play()

                return True

        return False

    def draw(self, screen):
        if self.clicked and self.clicked_image:
            screen.blit(self.clicked_image, self.rect)
        else:
            screen.blit(self.image, self.rect)

    def enable(self):
        self.enabled = True

    def disable(self):
        self.enabled = False

    def set_position(self, position):
        self.rect.center = position


def load_highscore():

    try:
        with open(
            resource_path(HIGHSCORE_FILE),
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

            return data.get(
                "highscore",
                0
            )

    except (
        FileNotFoundError,
        json.JSONDecodeError
    ):
        return 0

def save_highscore(points):

    current_highscore = load_highscore()

    if points <= current_highscore:
        return current_highscore

    with open(
        resource_path(HIGHSCORE_FILE),
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            {
                "highscore": points
            },
            file,
            indent=4
        )

    return points