import random

from ea.enemy_genome import EnemyGenome

SURVIVAL_WEIGHT = 1.0
HIT_WEIGHT = 5.0
DAMAGE_WEIGHT = 3.0
PENALTY_WEIGHT = 1.0

MAX_SPEED = 4500
MAX_DAMAGE = 15
MAX_LIFES = 20
MIN_FIRE_RATE = 0.1
MAX_FIRE_RATE = 3.0
MAX_BULLET_SPEED = 7500
MIN_DEVIATION_RATE = 0

TARGET_HEALTH = 10

class EvolutionManager:
    def __init__(self, population_size):
        self.population = []
        self.generation = 0
        self.population_size = population_size

    def create_initial_population(self, 
                                  speed_min, speed_max, 
                                  damage_min, damage_max, 
                                  lifes_min, lifes_max,
                                  fire_rate_min, fire_rate_max,
                                  bullet_speed_min, bullet_speed_max,
                                  deviation_rate_min, deviation_rate_max):
        
        self.population.clear()

        for _ in range(self.population_size):
            genome = EnemyGenome(
                random.uniform(speed_min, speed_max),
                random.uniform(damage_min, damage_max),
                random.uniform(lifes_min, lifes_max),
                random.uniform(fire_rate_min, fire_rate_max),
                random.uniform(bullet_speed_min, bullet_speed_max),
                random.uniform(deviation_rate_min, deviation_rate_max)
            )
            self.population.append(genome)

    def evolve(self, player):

        self.evaluate_population()

        survivors = self.select_survivors()

        new_population = []

        while len(new_population) < self.population_size:

            parent1 = random.choice(survivors)
            parent2 = random.choice(survivors)

            child = self.crossover(
                parent1,
                parent2
            )

            self.mutate(
                child,
                player
            )

            new_population.append(child)

        self.population = new_population
        self.generation += 1


    def evaluate_population(self):
        for genome in self.population:
            self.evaluate_fitness(genome)
    
    def crossover(self, parent1, parent2):

        return EnemyGenome(
            speed=random.choice([
                parent1.speed,
                parent2.speed
            ]),
            damage=random.choice([
                parent1.damage,
                parent2.damage
            ]),
            lifes=random.choice([
                parent1.lifes,
                parent2.lifes
            ]),
            fire_rate=random.choice([
                parent1.fire_rate,
                parent2.fire_rate
            ]),
            bullet_speed=random.choice([
                parent1.bullet_speed,
                parent2.bullet_speed
            ]),
            deviation_rate=random.choice([
                parent1.deviation_rate,
                parent2.deviation_rate
            ])
        )
    
    def mutate(self, genome, player):

        mutation_rate = min(
            0.6,
            0.3 + player.level * 0.02
        )

        health_ratio = player.lifes / TARGET_HEALTH

        health_ratio = max(
            0.75,
            min(health_ratio, 1.25)
        )

        time_factor = 1.0

        if (
            player.level > 1
            and player.time_in_old_level > 0
        ):

            time_ratio = (
                player.time_in_level /
                player.time_in_old_level
            )

            time_factor = 1.0 / time_ratio

            time_factor = max(
                0.75,
                min(time_factor, 1.25)
            )

        difficulty_factor = (
            health_ratio +
            time_factor
        ) / 2.0

        difficulty_factor *= (
            1.0 + player.level * 0.03
        )

        if random.random() < mutation_rate:
            genome.speed *= random.uniform(
                0.85,
                1.10 * difficulty_factor
            )

            genome.speed = min(
                genome.speed,
                MAX_SPEED
            )

        if random.random() < mutation_rate:
            genome.damage *= random.uniform(
                0.90,
                1.15 * difficulty_factor
            )

            genome.damage = min(
                genome.damage,
                MAX_DAMAGE
            )

        if random.random() < mutation_rate:
            genome.lifes *= random.uniform(
                0.85,
                1.10 * difficulty_factor
            )

            genome.lifes = min(
                genome.lifes,
                MAX_LIFES
            )

        if random.random() < mutation_rate:
            genome.fire_rate *= random.uniform(
                0.85,
                1.15 * difficulty_factor
            )

            genome.fire_rate = max(
                MIN_FIRE_RATE,
                min(genome.fire_rate, MAX_FIRE_RATE)
            )

        if random.random() < mutation_rate:
            genome.bullet_speed *= random.uniform(
                0.90,
                1.15 * difficulty_factor
            )

            genome.bullet_speed = min(
                genome.bullet_speed,
                MAX_BULLET_SPEED
            )

        if random.random() < mutation_rate:
            genome.deviation_rate *= random.uniform(
                0.85,
                1.15 * difficulty_factor
            )

            genome.deviation_rate = max(
                genome.deviation_rate,
                MIN_DEVIATION_RATE
            )
    
    def get_best_genome(self):
        return max(
            self.population,
            key=lambda genome: genome.fitness
        )
    
    def evaluate_fitness(self, genome):
        genome.fitness = (
            genome.enemy.time_alive * SURVIVAL_WEIGHT
            + genome.enemy.hit_player * HIT_WEIGHT
            + genome.enemy.damage_dealt * DAMAGE_WEIGHT
            - genome.enemy.hit_by_player * PENALTY_WEIGHT
        )

    def select_survivors(self):

        sorted_population = sorted(
            self.population,
            key=lambda genome: genome.fitness,
            reverse=True
        )

        return sorted_population[
            :self.population_size // 2
        ]