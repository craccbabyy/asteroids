import pygame, random
from constants import *
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
    def draw(self, screen: pygame.Surface):
        
        pygame.draw.circle(screen, color="white",center=(self.position), radius=self.radius, width=LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            new_1 = self.velocity.rotate(angle)
            new_2 = self.velocity.rotate(0 - angle)
            
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            new_ast1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_ast2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_ast1.velocity = new_1 * 1.2
            new_ast2.velocity = new_2 * 1.2
            
    
