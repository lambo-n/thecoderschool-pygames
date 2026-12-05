import pygame

class Bullet:
    def __init__ (self, pos, target, speed):
        self.pos = pos
        self.bounces = 0
        direction = target - pos
        self.speed = speed
        self.rect = pygame.Rect(pos.x - 10, pos.y - 10 , 20, 20)

        if direction.length() > 0:
            self.direction = direction.normalize()
        else:
            self.direction = pygame.Vector2(0, -1)

    def update(self, dt):
        self.pos += self.direction * self.speed * dt
        self.rect = pygame.Rect(self.pos.x - 10, self.pos.y - 10 , 20, 20)
    
    def draw(self, screen, color):
        pygame.draw.circle(screen, color, self.pos, 10)


    def collidepoint(self,point):
        return self.pos.distance_to(point) < 40

