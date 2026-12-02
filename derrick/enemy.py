import pygame

class Enemy:

    def __init__(self, posx, posy, width, height, direction, projectile_speed, firerate, offset, color="white"):

        self.x = posx
        self.y = posy
        self.w = width
        self.h = height
        self.d = direction
        self.ps = projectile_speed
        self.f = firerate # Measured in frames
        self.ofs = offset # Measured in frames
        self.color = color
        self.timer = -offset
        self.rect = pygame.Rect(posx, posy, width, height)
        self.image = pygame.image.load("assets/CannonFrame0.png")
        self.image = pygame.transform.scale(self.image, (width, height))
        self.image = pygame.transform.rotate(self.image, direction)
    def draw(self, screen):

        screen.blit(self.image, self.rect)

    def update(self):

        if self.timer >= self.f:
            self.timer = 0
            return "shoot"
        else: self.timer += 1

