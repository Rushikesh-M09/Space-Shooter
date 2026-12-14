import math
import random
import sys

import pygame
from pygame import mixer

# Before we can do anything with pygame we first need to initialize it with pygame.init()
# Initialise the pygame
pygame.init()

# Creating a screen of (w, h)
screen = pygame.display.set_mode((800, 600))

# Background
background = pygame.image.load("background.png")

# Background sound
mixer.music.load("background_sound.mp3")
mixer.music.play(-1)

# Title and Icon
title = "Space Invader"
icon = pygame.image.load("ufo.png")
pygame.display.set_caption(title)
pygame.display.set_icon(icon)

# Player---------------------------------------------
playerImg = pygame.image.load("player.png")
playerX = 370
playerY = 480
playerSpeed = 5
playerX_change = 0

# Enemy----------------------------------------------
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
enemySpeed = 3
num_enemies = 5

for i in range(num_enemies):
    enemyImg.append(pygame.image.load("enemy.png"))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(10, 100))
    enemyX_change.append(enemySpeed)
    enemyY_change.append(30)

# Bullet---------------------------------------------
bulletImg = pygame.image.load("bullet.png")
bulletX = 0
bulletY = 480
bulletX_change = 0
bulletY_change = 10
bullet_state = "ready"

# Score-----------------------------------------------
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
fontX = 10
fontY = 10

# Over Text--------------------------------------------
over_font = pygame.font.Font("freesansbold.ttf", 64)


def show_font(x, y):
    score = font.render("Score :" + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))


def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 0, 0))
    screen.blit(over_text, (200, 250))


def player(x, y):
    screen.blit(playerImg, (x, y))


def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x, y - 50))


def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(
        (math.pow(enemyX - bulletX, 2)) + (math.pow(enemyY - bulletY, 2))
    )
    if distance < 30:
        return distance


running = True

# pygame runs in a continuous game loop running
while running:
    # Fill the screen with specified RGB color
    screen.fill((20, 0, 30))
    screen.blit(background, (0, 0))

    # Poll for events, Checks for every event in pygame
    for event in pygame.event.get():
        # pygame.QUIT event means the user clicked X to close your window
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                # Moves Left
                playerX_change = -playerSpeed

            if event.key == pygame.K_RIGHT:
                # Moves Right
                playerX_change = playerSpeed
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletX = playerX
                fire_bullet(bulletX, bulletY)
                bullet_sound = mixer.Sound("bullet_fire.mp3")
                bullet_sound.play()
                break

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    for i in range(num_enemies):
        # Enemy possition change-------------------------------
        enemyX[i] += enemyX_change[i]

        if enemyX[i] <= 0:
            enemyX_change[i] += enemySpeed
            enemyY[i] += enemyY_change[i]
        if enemyX[i] >= 736:
            enemyX_change[i] -= enemySpeed
            enemyY[i] += enemyY_change[i]

        # Collision Detection-----------------------------------
        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            bulletY = 450
            bullet_state = "ready"
            enemyX[i] = random.randint(0, 735)
            enemyY[i] = random.randint(10, 100)
            blast_sound = mixer.Sound("blast.mp3")
            blast_sound.play()
            score_value += 1

        enemy(enemyX[i], enemyY[i], i)

        # Terminating the Game
        if enemyY[i] >= 440:
            for j in range(num_enemies):
                enemyY[j] = 2000
            game_over_text()
            break

    # Adjusting possition so the player do not go pass the bounderies
    playerX += playerX_change
    playerX = max(0, playerX)
    playerX = min(736, playerX)

    # Bullet Movements--------------------------------------
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change
    if bulletY <= 0:
        bulletY = 480
        bullet_state = "ready"

    # Rendering the Player and Enemy
    player(playerX, playerY)
    show_font(fontX, fontY)
    pygame.display.update()

pygame.quit()
sys.exit()
