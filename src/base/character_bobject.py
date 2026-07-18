from .moving_bobject import MovingBobject

class CharacterBobject(MovingBobject):
    def __init__(
            self, position, 
            image, speed=1, 
            is_alive=True, 
            damage=1, 
            animation=None, 
            impact_animation=None, 
            lifes=1):
        super().__init__(position, image, speed, is_alive, damage, animation, impact_animation, lifes)

    def shoot(self):
        pass