import pygame
from pygame.locals import *
import random
import os

pygame.init()

display_surface = pygame.display.set_mode((775,625))

background = pygame.image.load("bullet_hell/Garmillas_2199.webp")

enemy = pygame.image.load("bullet_hell/star_wars_executor-removebg-preview (1).png")
enemy_hitbox = enemy.get_rect()

player = pygame.image.load("bullet_hell/yamato-removebg-preview (1).png")
player_hitbox = player.get_rect()

keys = [False, False, False,False]

player_x = 50
player_y = 300

while True:
    display_surface.blit(background, (0,0))
    display_surface.blit(enemy,(325,-265))
    display_surface.blit(player,(player_x, player_y))
    pygame.display.update()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        
        if event.type == pygame.KEYDOWN:

            if event.key == K_UP:
                keys[0] = True
            
            elif event.key == K_LEFT:
                keys[1] = True

            elif event.key == K_DOWN:
                keys[2] = True
            
            elif event.key == K_RIGHT:
                keys[3] = True

        if event.type == pygame.KEYUP:

            if event.key == pygame.K_UP:
                keys[0] = False
            
            elif event.key == K_LEFT:
                keys[1] = False

            elif event.key == K_DOWN:
                keys[2] = False
            
            elif event.key == K_RIGHT:
                keys[3] = False
    
    if keys[0]:
        if player_y > 100:
            player_y -= 1.5
    
    elif keys[2]:
        if player_y < 550:
            player_y += 1.5
    
    if keys[1]:
        if player_x > 0:
            player_x -= 1.5
    
    elif keys[3]:
        if player_x < 400:
            player_x += 1.5