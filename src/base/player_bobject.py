from .character_bobject import CharacterBobject

class PlayerBobject(CharacterBobject):
    def __init__(self, position, image, speed=1, is_alive=True, damage=1, animation=None, impact_animation=None, lifes=1, hits_over_time=0, dmg_taken_over_time=0, level=1):
        super().__init__(position, image, speed, is_alive, damage, animation, impact_animation, lifes)

        self.hits_over_time = hits_over_time
        self.dmg_taken_over_time = dmg_taken_over_time
        self.level = level


        def level_up(self):
            pass