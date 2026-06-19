import pygame
from constants import PLAYER_RADIUS as radius, PLAYER_TURN_SPEED as speed
from constants import LINE_WIDTH as width 
from circleshape import CircleShape

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, radius)
        
        self.rotation = 0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]        
    
    def draw(self, screen: pygame.Surface): 
        pygame.draw.polygon(screen, color="white", points=self.triangle(), width=width)

    def rotate(self, dt):
        self.rotation += (speed * dt)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt=(0 - dt))
        if keys[pygame.K_d]:
            self.rotate(dt)    