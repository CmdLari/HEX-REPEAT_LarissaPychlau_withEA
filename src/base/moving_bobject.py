from .bobject import Bobject

class MovingBobject(Bobject):
    def __init__(self, position, image, speed=1, is_alive=True, damage=1, animation=None, impact_animation=None, lifes=1):
        super().__init__(position, image)
        self.speed = speed
        self.is_alive = is_alive
        self.damage = damage
        self.animation = animation
        self.impact_animation = impact_animation
        self.lifes = lifes

    def move(self):
        pass

    def is_impacting(self):
        pass

    def impact(self):
        pass

    def animate(self):
        pass