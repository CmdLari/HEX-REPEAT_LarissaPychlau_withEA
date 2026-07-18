import pygame

from base.bobject import Bobject
from utils import load_image, load_sound


class Potion(Bobject):

    def __init__(self, position):
        super().__init__(
            position,
            load_image(
                "assets/visualAssets/potion.png"
            )
        )

        self.life_amount = 1.0
        self.is_collected = False
        self.impact_sound = load_sound("assets/soundeffects/bling.mp3", 0.1)

    def collect(self, player):
        if self.is_collected:
            return

        self.impact_sound.play()
        player.lifes += self.life_amount
        self.is_collected = True