# Example platformer.
#   platformTemplate.py     -- CustomPlatform, the solid boxes
#   physicsBodyTemplate.py  -- PhysicsBody, all of the collision maths
import pygame
from customPlatform import CustomPlatform, DeathBlock, EndPortal
from physicsBody import PhysicsBody
from levels import *
from projectile import Projectile, StandardBullet
from enemy import *


# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.FULLSCREEN)
clock = pygame.time.Clock()
running = True
dt = 0

gameState = "levelSelect"
currentLevel = 0
deathCount = 0
isPaused = False
iFrames = 10

BACKGROUND_COLOR = pygame.Color("#202020")
PANEL_COLOR = pygame.Color("#666768B0")  # #666768B0 # last two digits are alpha: 80 hex = 128 = 50%
PLATFORM_COLOR = pygame.Color("#101010")
PLATFORM_RED_COLOR = pygame.Color("#FF2B1B")
PLAYER_COLOR = pygame.Color("#FFB44B")
TEXT_COLOR = pygame.Color("#EFEFEF")

SCREEN_HEIGHT = screen.get_height()
SCREEN_WIDTH = screen.get_width()
SCREEN_AVERAGE_LENGTH = (SCREEN_HEIGHT + SCREEN_WIDTH) / 2

WALK_SPEED = 400 # 300
JUMP_SPEED = 400
WALL_JUMP_SPEED = 350
WALL_KICK = 250
KICK_TIME = 0.05

fontSize = int(SCREEN_AVERAGE_LENGTH / (1080 / 135))
font = pygame.font.SysFont("Cascadia Code", fontSize)

playerStartingPos = pygame.Vector2(135, 615)
player = PhysicsBody(playerStartingPos.x, playerStartingPos.y, 20, 20, PLAYER_COLOR)
jumpCount = 2
kick_timer = 0.0
jump_held = False

enemy_list = []

bullet_list = []

left_click_pressed = False
right_click_pressed = False

# new_bullet = StandardBullet(500, 400, 10, 10, 180, 200)
# bullet_list.append(new_bullet)

def resetPlayer():
    global platformList, jumpCount, enemy_list
    platformList, enemy_list = levels[currentLevel]()
    playerStartingPos.x = startPositions[currentLevel][0]
    playerStartingPos.y = startPositions[currentLevel][1]
    player.x = playerStartingPos.x
    player.y = playerStartingPos.y
    player.vel_x = 0
    player.vel_y = 0
    jumpCount = 0
    player.on_ground = False
    player.hit_head = False
    player.hit_wall_left = False
    player.hit_wall_right = False



def transRect(x, y, length, height, color="#666768B0"):
    
    transparentRect = pygame.Rect(x, y, length, height)

    transparentRectSurface = pygame.Surface(transparentRect.size, pygame.SRCALPHA)
    transparentRectSurface.fill(color)
    return transparentRectSurface, transparentRect

# pygame.draw.rect ignores alpha, so draw the panel onto its own surface that
# supports transparency (SRCALPHA) and blit that onto the screen instead.
startButton = pygame.Rect(440, 285, 400, 150)
levelPanel = pygame.Rect(90, 200, 1100, 452)
levelPanelSurface = pygame.Surface(levelPanel.size, pygame.SRCALPHA)
levelPanelSurface.fill(PANEL_COLOR)

levelSelectTextPanelSurface, levelSelectTextPanel = transRect(340, 37, 600, 100)

level1Panel = pygame.Rect(110, 220, 196, 196)
level2Panel = pygame.Rect(326, 220, 196, 196)
level3Panel = pygame.Rect(542, 220, 196, 196)
level4Panel = pygame.Rect(758, 220, 196, 196)
level5Panel = pygame.Rect(974, 220, 196, 196)
level6Panel = pygame.Rect(110, 436, 196, 196)
level7Panel = pygame.Rect(326, 436, 196, 196)
level8Panel = pygame.Rect(542, 436, 196, 196)
level9Panel = pygame.Rect(758, 436, 196, 196)
level10Panel = pygame.Rect(974, 436, 196, 196)

platformList, enemy_list = levels[currentLevel]()
levelLength = len(levels)

# xpos, ypos, xwidth, yheight -- the top-left corner, same as a platform.
# Any size works; try 12 x 12 or 80 x 140.






# game loop
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            left_click_pressed = True
            if gameState == "startScreen":
                if startButton.collidepoint(event.pos):
                    gameState = "levelSelect"
            if gameState == "levelSelect":
                if level1Panel.collidepoint(event.pos):
                    currentLevel = 0
                    resetPlayer()
                    gameState = "playing"
                    break
                if level2Panel.collidepoint(event.pos):
                    currentLevel = 1
                    resetPlayer()
                    gameState = "playing"
                    break
                    
                if level3Panel.collidepoint(event.pos):
                    currentLevel = 2
                    resetPlayer()
                    gameState = "playing"
                    break
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            left_click_pressed = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            right_click_pressed = True
            if gameState == "playing":
                mouse_x1, mouse_y1 = pygame.mouse.get_pos()
                # if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                #     mouse_x2, mouse_y2 = pygame.mouse.get_pos()
                #     print("CustomPlatform(" + str(mouse_x1) + ", " + str(mouse_y1) + ", " + str(abs(mouse_x2 - mouse_x1)) + ", " + str(abs(mouse_y2 - mouse_y1)) + ", PLATFORM_COLOR")
                #     #print("(" + str(mouse_x1) + ", " + str(mouse_y1) + ")")
        if event.type == pygame.MOUSEBUTTONUP and event.button == 3:
            right_click_pressed = False
            if gameState == "playing":
                mouse_x2, mouse_y2 = pygame.mouse.get_pos()
                print("CustomPlatform(" + 
                      str(round(mouse_x1, -1)) + 
                      ", " + str(round(mouse_y1, -1)) + 
                      ", " + str(round(abs(mouse_x2 - mouse_x1), -1)) + 
                      ", " + str(round(abs(mouse_y2 - mouse_y1), -1)) + 
                      ", PLATFORM_COLOR),")
                # temporary_rect = CustomPlatform(140, 160, 260, 190, PLATFORM_COLOR),
                # platformList.append(temporary_rect)
                # print("(" + str(mouse_x1) + ", " + str(mouse_y1) + ")")


    if gameState == "startScreen":
        screen.fill(BACKGROUND_COLOR)
        pygame.draw.rect(screen, TEXT_COLOR, startButton)

    elif gameState == "levelSelect":
        screen.fill(BACKGROUND_COLOR)
        
        screen.blit(levelSelectTextPanelSurface, levelSelectTextPanel.topleft)
        
        text_surface = font.render("Level Select", True, pygame.Color("#EFEFEF"))
        screen.blit(text_surface, (SCREEN_WIDTH / 2 - text_surface.get_width()// 2, 50)
                    )
        screen.blit(levelPanelSurface, levelPanel.topleft)

        pygame.draw.rect(screen, PLATFORM_COLOR, level1Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level2Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level3Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level4Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level5Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level6Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level7Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level8Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level9Panel)
        pygame.draw.rect(screen, PLATFORM_COLOR, level10Panel)


    elif gameState == "playing":
        keys = pygame.key.get_pressed()
        jump_down = keys[pygame.K_UP] or keys[pygame.K_w]
        jump_now = jump_down and not jump_held
        jump_held = jump_down
        pause_key = keys[pygame.K_ESCAPE]
        # Set a velocity; the engine does the moving.  Never move the player
        # directly, or you will move it inside a platform.
        if kick_timer > 0:
            kick_timer -= dt
        else:
            player.vel_x = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                player.vel_x = -WALK_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                player.vel_x = WALK_SPEED
        if player.on_ground:
            jumpCount = 1
        if jump_down and player.on_ground:
            player.jump(JUMP_SPEED)
            jumpCount = 1
        elif jump_now:
            if player.on_ground:
                player.jump(JUMP_SPEED)
            if player.hit_wall_left:
                player.vel_x = WALL_KICK
                player.jump(WALL_JUMP_SPEED)
                kick_timer = KICK_TIME
                jumpCount = 1
            if player.hit_wall_right:
                kick_timer = KICK_TIME
                player.vel_x = -WALL_KICK
                player.jump(WALL_JUMP_SPEED)
                jumpCount = 1
            if jumpCount == 1 and not player.on_ground and not player.hit_wall_right and not player.hit_wall_left:
                player.jump(JUMP_SPEED - 25)
                jumpCount -= 1






        # Gravity, movement, substepping and every collision, in one call.  The
        # screen rect is passed as bounds, so its edges are solid too.
        player.move_and_collide(platformList, dt, bounds=screen.get_rect())


        # PRINT HERE
        screen.fill(BACKGROUND_COLOR)

        for bullet in bullet_list[:]:
            bullet.update(dt)
            bullet.draw(screen)
            if bullet.rect.colliderect(player.rect.inflate(4,4)):
                resetPlayer()
                deathCount += 1
                iFrames = 10
            for platform in platformList:
                if platform.rect.collidepoint((bullet.x, bullet.y)) and not type(platform).__name__ == "EndPortal" and bullet.i <= 0:
                    #print()
                    bullet_list.remove(bullet)
                    break

        for platform in platformList:
            if isinstance(platform, DeathBlock):
                outcome = platform.update(screen, player.rect)

                if outcome == "death" and iFrames <= 0:
                    resetPlayer()
                    deathCount += 1
                    iFrames = 10
                    #print(iFrames)
                    #print(deathCount)
            elif isinstance(platform, EndPortal):
                outcome = platform.update(screen, player.rect)

                if outcome == "exit":
                    currentLevel += 1
                    bullet_list.clear()
                    enemy_list.clear()
                    platformList, enemy_list = levels[currentLevel]()
                    playerStartingPos.x = platform.playerStartPosX
                    playerStartingPos.y = platform.playerStartPosY
                    resetPlayer()
                    iFrames = 10

                    #print(deathCount)
            else:
                platform.update(screen)

        for enemy in enemy_list:
            enemy.draw(screen)
            outcome = enemy.update()
            if outcome == "shoot":
                new_bullet = StandardBullet(enemy.x, enemy.y, 10, 10, enemy.d, enemy.ps)
                bullet_list.append(new_bullet)

        player.draw(screen)

        
        fontSize = 40
        font = pygame.font.SysFont("Cascadia Code", fontSize)
        text_surface = font.render("Deaths - " + str(deathCount), True, pygame.Color("#EFEFEF"))
        screen.blit(text_surface, (70, 35))

        iFrames -= 1
        #print(iFrames)

    # Live read-out of what the engine decided this frame.
    # state = "on_ground %s   hit_head %s   walls %s%s   squeezed %s   vel_y %6.1f" % (
    #     player.on_ground,
    #     player.hit_head,
    #     "<" if player.hit_wall_left else "-",
    #     ">" if player.hit_wall_right else "-",
    #     player.squeezed,
    #     player.vel_y,
    # )
    # screen.blit(font.render(state, True, "gray"), (10, 10))

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000
    


pygame.quit()
