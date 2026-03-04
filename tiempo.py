import pygame

pygame.init()

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Prueba tiempo")

reloj = pygame.time.Clock() 

x = 100
y = 100
velocidad = 200
dt = reloj.tick(60) / 1000
ejecutando = True 

#Bucle principal
while ejecutando: 

    for evento in pygame.event.get(): 

        if evento.type == pygame.QUIT: 

            ejecutando = False 

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]: 
            x -= velocidad * dt
    if teclas[pygame.K_RIGHT]: 
            x += velocidad * dt
    if teclas[pygame.K_UP]: 
            y -= velocidad * dt
    if teclas[pygame.K_DOWN]: 
            y += velocidad * dt

    #Pantalla y rectángulo
    pantalla.fill((0, 0, 0)) 
    pygame.draw.rect(pantalla, (0, 255, 0), (x, y, 200, 150))

    pygame.display.update() 


    reloj.tick(60)


pygame.quit()