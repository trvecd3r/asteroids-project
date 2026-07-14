from circleshape import *
from constants import *
from player import *
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        self.x=x
        self.y=y
        self.radius=radius
        super().__init__(x, y, radius)
    def draw(self, screen: pygame.Surface):
        surface=screen
        color="white"
        pygame.draw.circle(surface,color,self.position,self.radius,LINE_WIDTH)
    def update(self, dt):
        self.position+=self.velocity*dt
    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            ran=random.uniform(20,50)
            
            first=pygame.math.Vector2(ran)
            second=pygame.math.Vector2(-ran)
            diffrad=self.radius-ASTEROID_MIN_RADIUS
            ast1=Asteroid(self.position.x,self.position.y,diffrad)
            ast2=Asteroid(self.position.x,self.position.y,diffrad)
            ast1.velocity=first*1.2
            ast2.velocity=second*1.2
        

