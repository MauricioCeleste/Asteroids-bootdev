from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame, random
from circleshape import CircleShape
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += self.velocity*dt
        
    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            x, y = self.position
            log_event("asteroid_split")
            angle=random.uniform(20, 50)
            new_movement = self.velocity.rotate(angle)
            new2_movement = self.velocity.rotate(angle*-1)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            new2=Asteroid(x, y, new_radius)
            new=Asteroid(x,y, new_radius)
            new.velocity=new_movement * 1.2
            new2.velocity= new2_movement * 1.2