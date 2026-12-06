# import pygame
# import numpy as np
# import random
# pygame.init()
# pygame.mixer.init()

# WIDTH, HEIGHT, = 800, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Music Visualizar")


# music_file = input("Enter MP3 File Path :")

# pygame.mixer.music.load(music_file)
# pygame.mixer.music.play()

# clock = pygame.time.Clock()

# bars = [random.randint(50, 300) for _ in range(60)]

# running = True
# while running :
#     screen.fill((0,0,0))
    
#     for event in pygame.event.get() :
#         if event.type == pygame.QUIT:
#             running = False
            
#     for i in range(len(bars)) :
#                 bars[i] += random.randint(-20,20)
#                 bars[i] = max(20, min(bars[i] , HEIGHT))
                
#                 x = i * (WIDTH // len(bars))
#                 pygame.draw.rect(
#                     screen ,
#                     (
#                        random.randint(100, 255) ,
#                        random.randint(100, 255) ,
#                        random.randint(100, 255) ,
#                     ),
#                     (x, HEIGHT - bars[i], 10, bars[i])
#                 )
            
#     pygame.display.flip()
#     clock.tick(30)

# ============================================================================================================================================================

import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

bars = [random.randint(50, 300) for _ in range(60)]

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    for i in range(len(bars)):
        bars[i] += random.randint(-10, 10)
        bars[i] = max(20, min(bars[i], HEIGHT))

        x = i * 13

        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (x, HEIGHT - bars[i], 10, bars[i])
        )

    pygame.display.flip()
    clock.tick(30)

pygame.quit()

# ============================================================================================================================================================

# import pygame
# import random

# pygame.init()
# pygame.mixer.init()

# WIDTH, HEIGHT = 800, 600

# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Music Visualizer")


# music_file = input("Enter MP3 File Path: ")

# pygame.mixer.music.load(music_file)
# pygame.mixer.music.play()


# clock = pygame.time.Clock()

# bars = [random.randint(50, 300) for _ in range(60)]


# running = True

# while running:

#     screen.fill((0, 0, 0))


#     for event in pygame.event.get():

#         if event.type == pygame.QUIT:
#             running = False


#     for i in range(len(bars)):

#         bars[i] += random.randint(-20, 20)

#         bars[i] = max(20, min(bars[i], HEIGHT))


#         x = i * (WIDTH // len(bars))


#         pygame.draw.rect(
#             screen,
#             (
#                 random.randint(100, 255),
#                 random.randint(100, 255),
#                 random.randint(100, 255)
#             ),
#             (x, HEIGHT - bars[i], 10, bars[i])
#         )


#     pygame.display.flip()

#     clock.tick(30)


# pygame.quit()