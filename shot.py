import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS as sr, PLAYER_SHOOT_SPEED as ps

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, sr)
        
    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, color="white",center=(self.position), radius=self.radius, width=LINE_WIDTH)
    def update(self, dt):
        self.position += (self.velocity * dt)
    