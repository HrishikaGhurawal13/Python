import pygame , random
pygame.init()

s = pygame.display.set_mode((500,500))
c = pygame.time.Clock()

x = y = 240
dx , dy = 20 , 0
sn = [[x,y]]
f = [random.randrange(0,500,20) , random.randrange(0,500,20)]

while True :
    for e in pygame.event.get() :
        if e.type == pygame.QUIT : quit()
        if e.type == pygame.KEYDOWN :
            if e.key == pygame.K_LEFT : dx , dy = -20 , 0
            if e.key == pygame.K_RIGHT : dx , dy = 20 , 0
            if e.key == pygame.K_UP : dx , dy =  0 , -20
            if e.key == pygame.K_DOWN : dx , dy = 0 , 20

    x += dx
    y += dy

    if x < 0 or x >= 500 or y < 0 or y >= 500 :
        print("Game Over")
        break 
    
    sn.append([x,y])
    
    if x == f[0] and y == f[1] :
        f = [random.randrange(0,500,20),random.randrange(0,500,20)]
    else :
        sn.pop(0)
        
    s.fill((0,0,0))
    pygame.draw.rect(s,(255,0,0),(*f,20,20))
    
    for p in sn :
        pygame.draw.rect(s,(0,255,0),(*p,20,20))
        
    pygame.display.flip()
    c.tick(10)

