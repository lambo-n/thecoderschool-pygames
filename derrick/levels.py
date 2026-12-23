from customPlatform import CustomPlatform, DeathBlock, EndPortal
from enemy import Enemy
import pygame

PLATFORM_COLOR = pygame.Color("#101010")
PLATFORM_RED_COLOR = pygame.Color("#FF2B1B")

BOTTOM_LEFT_CORNER_START = pygame.Vector2(135, 615)
TOP_LEFT_CORNER_START = pygame.Vector2(135, 175)
BOTTOM_RIGHT_CORNER_START = pygame.Vector2(1145, 615)
TOP_RIGHT_CORNER_START = pygame.Vector2(1145, 175)

def level1():
    return [
        [
            CustomPlatform(0, 650, 1280, 70, PLATFORM_COLOR),
            CustomPlatform(0, 0, 70, 720, PLATFORM_COLOR),
            CustomPlatform(1210, 0, 70, 720, PLATFORM_COLOR),
            CustomPlatform(0, 0, 1280, 70, PLATFORM_COLOR),
            CustomPlatform(220, 500, 300, 150, PLATFORM_COLOR),
            CustomPlatform(70, 220, 150, 150, PLATFORM_COLOR),
            CustomPlatform(820, 220, 200, 40, PLATFORM_COLOR),
            CustomPlatform(820, 460, 200, 40, PLATFORM_COLOR),
            CustomPlatform(1020, 340, 200, 40, PLATFORM_COLOR),
            CustomPlatform(370, 220, 450, 150, PLATFORM_COLOR),
            CustomPlatform(220, 220, 150, 40, PLATFORM_COLOR),
            CustomPlatform(670, 350, 150, 150, PLATFORM_COLOR),
            DeathBlock(775, 650, 125, 20),
            DeathBlock(370, 220, 450, 20),
            CustomPlatform(500, 170, 200, 20, PLATFORM_COLOR),
            EndPortal(170, 125, 20, 20, TOP_LEFT_CORNER_START), 
        ],
        [

        ]
    ]

def level2():
    return [
        [
            CustomPlatform(0, 650, 1280, 70, PLATFORM_COLOR),
            CustomPlatform(0, 0, 70, 720, PLATFORM_COLOR),
            CustomPlatform(1210, 0, 70, 720, PLATFORM_COLOR),
            CustomPlatform(0, 0, 1280, 70, PLATFORM_COLOR),
            CustomPlatform(220, 200, 850, 100, PLATFORM_COLOR),
            CustomPlatform(220, 425, 1000, 100, PLATFORM_COLOR),
            DeathBlock(250, 200, 350, 20),
            DeathBlock(250, 50, 200, 20),
            CustomPlatform(600, 100, 150, 100),
            CustomPlatform(220, 300, 40, 40),
            CustomPlatform(220, 385, 40, 40),
            CustomPlatform(70, 200, 150, 40, PLATFORM_COLOR),
            CustomPlatform(140, 385, 100, 20, PLATFORM_COLOR),
            DeathBlock(140, 295, 20, 90),
            EndPortal(1100, 575, 20, 20, TOP_LEFT_CORNER_START),
        ],
        [
            Enemy(220, 510, 20, 20, 270, 750, 100, 0),
            Enemy(250, 510, 20, 20, 270, 750, 100, 2),
            Enemy(280, 510, 20, 20, 270, 750, 100, 4),
            Enemy(310, 510, 20, 20, 270, 750, 100, 6),
            Enemy(340, 510, 20, 20, 270, 750, 100, 8),
            Enemy(370, 510, 20, 20, 270, 750, 100, 10),
            Enemy(400, 510, 20, 20, 270, 750, 100, 12),
            Enemy(430, 510, 20, 20, 270, 750, 100, 14),
            Enemy(460, 510, 20, 20, 270, 750, 100, 16),
            Enemy(490, 510, 20, 20, 270, 750, 100, 18),
            Enemy(520, 510, 20, 20, 270, 750, 100, 20),
            Enemy(550, 510, 20, 20, 270, 750, 100, 22),
            Enemy(580, 510, 20, 20, 270, 750, 100, 24),
            Enemy(610, 510, 20, 20, 270, 750, 100, 26),
            Enemy(640, 510, 20, 20, 270, 750, 100, 28),
            Enemy(670, 510, 20, 20, 270, 750, 100, 30),
            Enemy(700, 510, 20, 20, 270, 750, 100, 32),
            Enemy(730, 510, 20, 20, 270, 750, 100, 34),
            Enemy(760, 510, 20, 20, 270, 750, 100, 36),
            Enemy(790, 510, 20, 20, 270, 750, 100, 38),
            Enemy(820, 510, 20, 20, 270, 750, 100, 40),
            Enemy(850, 510, 20, 20, 270, 750, 100, 42),
            Enemy(880, 510, 20, 20, 270, 750, 100, 44),
            Enemy(910, 510, 20, 20, 270, 750, 100, 46),
            Enemy(940, 510, 20, 20, 270, 750, 100, 48),
            Enemy(970, 510, 20, 20, 270, 750, 100, 50),
            Enemy(1000, 510, 20, 20, 270, 750, 100, 52),
            Enemy(1030, 510, 20, 20, 270, 750, 100, 54),
            Enemy(1060, 510, 20, 20, 270, 750, 100, 56),
            Enemy(1090, 510, 20, 20, 270, 750, 100, 58),
            Enemy(1120, 510, 20, 20, 270, 750, 100, 60),
            Enemy(1150, 510, 20, 20, 270, 750, 100, 62),
            Enemy(1180, 510, 20, 20, 270, 750, 100, 64),
            Enemy(245, 300, 20, 20, 0, 400, 90, 0),
            Enemy(245, 405, 20, 20, 0, 400, 90, 0),
            # Enemy(1205, 525, 20, 20, 180, 350, 90, 0),
            # Enemy(1205, 545, 20, 20, 180, 350, 90, 12),
            # Enemy(1205, 565, 20, 20, 180, 350, 90, 24),
            # Enemy(1205, 585, 20, 20, 180, 350, 90, 69),
            # Enemy(1205, 605, 20, 20, 180, 350, 90, 57),
            # Enemy(1205, 625, 20, 20, 180, 350, 90, 45),

        ]
    ]

def level3():
    return [
        [
            CustomPlatform(0, 650, 1280, 70, PLATFORM_COLOR),
            CustomPlatform(0, 0, 70, 720, PLATFORM_COLOR),
            CustomPlatform(1210, 0, 70, 720, PLATFORM_COLOR),
            CustomPlatform(0, 0, 1280, 70, PLATFORM_COLOR),
            CustomPlatform(640, 180, 270, 20, PLATFORM_COLOR),
            CustomPlatform(1050, 180, 160, 20, PLATFORM_COLOR),
            CustomPlatform(180, 200, 30, 150, PLATFORM_COLOR),
        ],
        [
            Enemy(1205, 260, 20, 20, 180, 500, 10, 0),
            Enemy(1205, 280, 20, 20, 180, 500, 10, 5),
            Enemy(1205, 300, 20, 20, 180, 500, 10, 0)
        ]
        
    ]

# def level():
#     return [
#         [
#             CustomPlatform(0, 650, 1280, 70, PLATFORM_COLOR),
#             CustomPlatform(0, 0, 70, 720, PLATFORM_COLOR),
#             CustomPlatform(1210, 0, 70, 720, PLATFORM_COLOR),
#             CustomPlatform(0, 0, 1280, 70, PLATFORM_COLOR),
#         ],
#         [
            
#         ]
        
#     ]

levels = [level1, level2, level3]
# enemies = [level1[1], level2[1], level3[1]]

startPositions = [BOTTOM_LEFT_CORNER_START, TOP_LEFT_CORNER_START, TOP_RIGHT_CORNER_START]