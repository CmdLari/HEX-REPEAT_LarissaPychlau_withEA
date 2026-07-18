class EnemyGenome:
    def __init__(
        self,
        speed,
        damage,
        lifes,
        fire_rate,
        bullet_speed,
        deviation_rate,
    ):
        self.speed = speed
        self.damage = damage
        self.lifes = lifes
        self.fire_rate = fire_rate
        self.bullet_speed = bullet_speed
        self.deviation_rate = deviation_rate
        self.enemy = None

        self.fitness = 0