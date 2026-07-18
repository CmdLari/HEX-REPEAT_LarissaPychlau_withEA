import pygame

from screens.title_screen import TitleScreen
from screens.game_screen import GameScreen
from utils import TITLE, INGAME, ABOUT, QUIT, resource_path, load_image#

pygame.init()
pygame.mixer.init()
pygame.mouse.set_visible(False)

screen = pygame.display.set_mode(
    (0, 0),
    pygame.FULLSCREEN
)

pygame.display.set_caption("Hex//Repeat")

icon = pygame.image.load(
    resource_path("assets/visualAssets/favicon.png")
).convert_alpha()

pygame.display.set_icon(icon)

clock = pygame.time.Clock()

title_screen = TitleScreen(screen)
game_screen = GameScreen(screen)

cursor_image = load_image(
    "assets/visualAssets/gui/cursor.png"
)

state = TITLE
running = True

clock = pygame.time.Clock()

current_music = None

title_music = resource_path(
    "assets/soundeffects/geoffharvey-the-sorcerer-242079.mp3"
)

game_music = resource_path(
    "assets/soundeffects/nakaradaalexander-wanderer-139005.mp3"
)


while running:

    if state == INGAME:

        if current_music != INGAME:
            pygame.mixer.music.load(game_music)
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)
            current_music = INGAME

    else:

        if current_music != TITLE:
            pygame.mixer.music.load(title_music)
            pygame.mixer.music.set_volume(0.2)
            pygame.mixer.music.play(-1)
            current_music = TITLE

    dt = clock.tick(60) / 1000.0  # seconds

    events = pygame.event.get()

    if state == TITLE:

        result = title_screen.update(events)

        if result == INGAME:
            state = INGAME

        elif result == ABOUT:
            state = ABOUT

        elif result == QUIT:
            running = False

        title_screen.draw()

    elif state == INGAME:
        result = game_screen.update(dt, events)

        if result == TITLE:
            game_screen = GameScreen(screen)
            state = TITLE

        game_screen.draw()

    elif state == ABOUT:

        screen.fill((0, 0, 100))

    mouse_x, mouse_y = pygame.mouse.get_pos()

    screen.blit(
        cursor_image,
        (
            mouse_x - cursor_image.get_width() // 2,
            mouse_y - cursor_image.get_height() // 2
        )
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()