import pygame


def level1():
    return[
        Skeleton((400,500),   30, (400,300)),
        Turret((100,100),10)
    ]

def level2():
    return[
        Skeleton((475,480),   30, (500,300)),
        Skeleton((780,480),   30, (780, 300)),
        Turret((415,46),10),
        Turret((245,343),10)
    ]

def level3():
    return[
        Skeleton((400,500),   30, (400, 300)),
        Skeleton((500,700),   30, (500, 400)),
        Skeleton((1012,400),   30, (880,400)),
        Turret((1029,229),10),
        Turret((120,149),10),
        Turret((612,665),10)


    ]

def level4():
    return[
        Skeleton((400,500),   30, (400, 300)),
        Skeleton((650,400),   30, (500, 400)),
        Skeleton((100,300),   30, (100,100)),
        Turret((1094,611),10),       
        Turret((718,20),10)


    ]

def BossRoom():

    return []



enemies = [level1, level2, level3, level4, BossRoom]

class Enemy:
    def __init__(self, pos, health):
        self.pos = pygame.Vector2(pos)
       
        self.image = None
        self.health = health
        
        self.rect = pygame.Rect(self.pos.x, self.pos.y, 80, 80)


    def update(self, dt):
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        
    def draw(self, screen):
        screen.blit( self.image, self.rect)



class Skeleton(Enemy):
    def __init__(self, pos, health, target):
        super().__init__(pos, health)

        self.image = pygame.image.load("assets/Skeleton.png")
        self.image = pygame.transform.scale(self.image, (80,80))

        self.start_pos =  pygame.Vector2(pos)
        self.target =  pygame.Vector2(target)
        self.speed = 200
        self.moving_to_target = True

    def update(self, dt):
        destination = self.target if self.moving_to_target else self.start_pos

        direction = destination - self.pos
        distance = direction.length()

        step = self.speed *dt

        if distance <= step:
            self.pos = pygame.Vector2(destination)
            self.moving_to_target = not self.moving_to_target

        else:
            self.pos += direction.normalize() * step

        self.rect.center = (round(self.pos.x), round(self.pos.y))



class Turret(Enemy):
    def __init__(self, pos, health):
        super().__init__(pos, health)
        
        image = pygame.image.load("assets/turret.png")

        self.image = pygame.transform.scale(image, (60,60))
       
        self.bulletspeed = 500
        self.fire_rate = 20
        self.fire_timer = 0
        # self.direction = direction    
        # self.target =  pygame.Vector2(target)
    
    def update(self, dt):
        self.fire_timer += 1

        if self.fire_timer >= self.fire_rate:
            
            self.fire_timer = 0

            return "shoot"
  

        # if titme to shoot bullet:
            #return "shoot"
        

class Boss(Enemy):
    def __init__(self,pos,health,target):
        super().__init__(pos, health)
