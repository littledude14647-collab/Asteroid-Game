from circleshape import *
from constants import *
from random import uniform
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            rand_angle = uniform(20, 50)
            vec1 = self.velocity.rotate(rand_angle)
            vec2 = self.velocity.rotate(-rand_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            small_1 = Asteroid(self.position.x, self.position.y, new_radius)
            small_2 = Asteroid(self.position.x, self.position.y, new_radius)
            small_1.velocity = vec1 * 1.2
            small_2.velocity = vec2 * 1.2