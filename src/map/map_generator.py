import random

from map.tile import Tile
from map.spawner import Spawner
from utils import load_image, load_sound


class MapGenerator:
    WIDTH = 50
    HEIGHT = 50

    def __init__(self):

        self.pixel_width = self.WIDTH * 150
        self.pixel_height = self.HEIGHT * 150        

        self.tile_images = [
            load_image("assets/visualAssets/tiles/tile1.png"),
            load_image("assets/visualAssets/tiles/tile2.png"),
            load_image("assets/visualAssets/tiles/tile3.png"),
            load_image("assets/visualAssets/tiles/tile4.png"),
            load_image("assets/visualAssets/tiles/tile5.png"),
            load_image("assets/visualAssets/tiles/tile6.png"),
            load_image("assets/visualAssets/tiles/tile7.png"),
            load_image("assets/visualAssets/tiles/tile8.png"),            
            load_image("assets/visualAssets/tiles/tile9.png"),
            load_image("assets/visualAssets/tiles/tile10.png"),
            load_image("assets/visualAssets/tiles/tile11.png"),
            load_image("assets/visualAssets/tiles/tile12.png"),                            
        ]

        self.spawner_images = [
            load_image("assets/visualAssets/spawners/spawner1.png"),
            load_image("assets/visualAssets/spawners/spawner2.png"),
            load_image("assets/visualAssets/spawners/spawner3.png"),
            load_image("assets/visualAssets/spawners/spawner4.png"),
            load_image("assets/visualAssets/spawners/spawner5.png"),
            load_image("assets/visualAssets/spawners/spawner6.png"),
        ]


        self.map = []
        self.active_spawners = []
        self.generate()

    def generate(self):
        self.map = []

        for y in range(self.HEIGHT):
            row = []

            for x in range(self.WIDTH):

                tile = Tile(
                    (x * 150, y * 150),
                    random.choice(self.tile_images)
                )

                if (
                    ((x % 2 == 0) or ((x - 1) % 4 == 0))
                    and
                    ((y % 6 < 4) and (y % 2 == 0))
                ):
                    if random.random() < 0.90:
                        tile.spawner = Spawner(tile.position, random.choice(self.spawner_images))
                
                if tile.spawner and random.random() < 0.2:
                    tile.spawner.activate()
                    self.active_spawners.append(tile.spawner)

                row.append(tile)

            self.map.append(row)

        return self.map
    
    def update(self, dt):
        for row in self.map:
            for tile in row:
                if tile.spawner:
                    tile.spawner.update(dt)

    def draw(self, surface, camera_x, camera_y):
        for row in self.map:
            for tile in row:
                tile.blit_image(surface, camera_x, camera_y)

                if tile.spawner:
                    tile.spawner.draw(surface, camera_x, camera_y)    

    def collides_with_spawner(self, rect):

        for row in self.map:
            for tile in row:

                if tile.spawner and rect.colliderect(tile.spawner.rect):
                    return True

        return False