import random
import pygame

pygame.init()


class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(pygame.Color('dodgerblue'))
        pygame.draw.rect(self.image, color, pygame.Rect(0, 0, width, height))
        self.rect = self.image.get_rect()


background = pygame.image.load('background.png')
screen_width, screen_height = 800, 800
screen = pygame.display.set_mode((screen_width, screen_height))

all_sprites = pygame.sprite.Group()
enemy_sprites = pygame.sprite.Group()

# Player sprite
sprite1 = Sprite(pygame.Color('black'), 20, 30)
sprite1.rect.x = random.randint(0, screen_width - sprite1.rect.width)
sprite1.rect.y = random.randint(0, screen_height - sprite1.rect.height)
all_sprites.add(sprite1)

# 7 Enemy sprites positioned randomly
for i in range(7):
    enemy = Sprite(pygame.Color('red'), 20, 30)
    enemy.rect.x = random.randint(0, screen_width - enemy.rect.width)
    enemy.rect.y = random.randint(0, screen_height - enemy.rect.height)
    all_sprites.add(enemy)
    enemy_sprites.add(enemy)

score = 0
font = pygame.font.Font(None, 36)

running = False
while not running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = True

    # Move sprite1 with arrow keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        sprite1.rect.x -= 5
    if keys[pygame.K_RIGHT]:
        sprite1.rect.x += 5
    if keys[pygame.K_UP]:
        sprite1.rect.y -= 5
    if keys[pygame.K_DOWN]:
        sprite1.rect.y += 5

    # Check collision and increase score by 1
    collided = pygame.sprite.spritecollide(sprite1, enemy_sprites, True)
    if collided:
        score += len(collided)

    all_sprites.draw(screen)
    score_text = font.render('Score: ' + str(score), True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()