from base.bobject import Bobject


class Tile(Bobject):

    def __init__(self, position, image, spawner=None):
        super().__init__(position, image)

        self.spawner = spawner