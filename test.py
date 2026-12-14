import math
import random

import pygame
from pygame import mixer

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SPRITE_WIDTH = 64  # sprites are 64x64
FPS = 60

PLAYER_START_X = 370
PLAYER_Y = 490
PLAYER_SPEED = 5

NUM_ENEMIES = 5
ENEMY_SPEED = 4
ENEMY_DROP = 30
ENEMY_DEATH_Y = 440  # enemies reaching this height end the game

BULLET_SPEED = 15
COLLISION_DISTANCE = 30


# ---------------------------------------------------------------------------
# Game objects
# ---------------------------------------------------------------------------
class Player:
    def __init__(self):
        self.image = pygame.image.load("player.png")
        self.x = PLAYER_START_X
        self.y = PLAYER_Y
        self.speed = PLAYER_SPEED
        self.x_change = 0

    def move_left(self):
        self.x_change = -self.speed

    def move_right(self):
        self.x_change = self.speed

    def stop(self):
        self.x_change = 0

    def update(self):
        self.x += self.x_change
        # Keep the player inside the screen
        self.x = max(0, min(SCREEN_WIDTH - SPRITE_WIDTH, self.x))

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Enemy:
    # Load the image once and share it between all enemies
    image = None

    def __init__(self):
        if Enemy.image is None:
            Enemy.image = pygame.image.load("enemy.png")
        self.direction = 1
        self.respawn()

    def respawn(self):
        self.x = random.randint(0, SCREEN_WIDTH - SPRITE_WIDTH)
        self.y = random.randint(10, 100)

    def update(self):
        self.x += ENEMY_SPEED * self.direction

        # Bounce off the walls and drop down a row
        if self.x <= 0:
            self.x = 0
            self.direction = 1
            self.y += ENEMY_DROP
        elif self.x >= SCREEN_WIDTH - SPRITE_WIDTH:
            self.x = SCREEN_WIDTH - SPRITE_WIDTH
            self.direction = -1
            self.y += ENEMY_DROP

    def reached_bottom(self):
        return self.y >= ENEMY_DEATH_Y

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))


class Bullet:
    def __init__(self):
        self.image = pygame.image.load("bullet.png")
        self.fire_sound = mixer.Sound("bullet_fire.mp3")
        self.x = 0
        self.y = PLAYER_Y
        self.speed = BULLET_SPEED
        self.state = "ready"  # "ready" or "fire"

    @property
    def is_ready(self):
        return self.state == "ready"

    def fire(self, x):
        if self.is_ready:
            self.x = x
            self.y = PLAYER_Y
            self.state = "fire"
            self.fire_sound.play()

    def reset(self):
        self.y = PLAYER_Y
        self.state = "ready"

    def update(self):
        if self.state == "fire":
            self.y -= self.speed
            if self.y <= 0:
                self.reset()

    def hits(self, enemy):
        if self.is_ready:
            return False
        distance = math.hypot(enemy.x - self.x, enemy.y - self.y)
        return distance < COLLISION_DISTANCE

    def draw(self, screen):
        if self.state == "fire":
            screen.blit(self.image, (self.x, self.y))


class ScoreBoard:
    def __init__(self, x=10, y=10):
        self.font = pygame.font.Font("freesansbold.ttf", 32)
        self.x = x
        self.y = y
        self.value = 0

    def add(self, points=1):
        self.value += points

    def draw(self, screen):
        text = self.font.render(f"Score : {self.value}", True, (255, 255, 255))
        screen.blit(text, (self.x, self.y))


# ---------------------------------------------------------------------------
# Game
# ---------------------------------------------------------------------------
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        pygame.display.set_caption("Space Invader")
        pygame.display.set_icon(pygame.image.load("ufo.png"))

        self.background = pygame.image.load("background.png")

        mixer.music.load("background_sound.mp3")
        mixer.music.play(-1)
        self.blast_sound = mixer.Sound("blast.mp3")

        self.over_font = pygame.font.Font("freesansbold.ttf", 64)

        self.player = Player()
        self.bullet = Bullet()
        self.enemies = [Enemy() for _ in range(NUM_ENEMIES)]
        self.score = ScoreBoard()

        self.running = True
        self.game_over = False

    # -- input --------------------------------------------------------------
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.player.move_left()
                elif event.key == pygame.K_RIGHT:
                    self.player.move_right()
                elif event.key == pygame.K_SPACE and not self.game_over:
                    self.bullet.fire(self.player.x)

            elif event.type == pygame.KEYUP:
                if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                    self.player.stop()

    # -- logic --------------------------------------------------------------
    def update(self):
        if self.game_over:
            return

        self.player.update()
        self.bullet.update()

        for enemy in self.enemies:
            enemy.update()

            if self.bullet.hits(enemy):
                self.bullet.reset()
                enemy.respawn()
                self.blast_sound.play()
                self.score.add()

            if enemy.reached_bottom():
                self.game_over = True
                break

    # -- drawing ------------------------------------------------------------
    def draw_game_over(self):
        text = self.over_font.render("GAME OVER", True, (255, 0, 0))
        self.screen.blit(text, (200, 250))

    def draw(self):
        self.screen.fill((20, 0, 30))
        self.screen.blit(self.background, (0, 0))

        if not self.game_over:
            for enemy in self.enemies:
                enemy.draw(self.screen)
            self.bullet.draw(self.screen)
            self.player.draw(self.screen)
        else:
            self.draw_game_over()

        self.score.draw(self.screen)
        pygame.display.update()

    # -- main loop ----------------------------------------------------------
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    Game().run()
