import pygame

pygame.init()

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Movimiento")

#Posición de inicio
x = 100
y = 100
velocidad = 5

#Colores
BLANCO = (255, 255, 255) 
NEGRO = (0, 0, 0) 
ROJO = (255, 0, 0) 
VERDE = (0, 255, 0) 
AZUL = (0, 0, 255)

#Bucle principal
ejecutando = True
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]: 
        x -= velocidad
    if teclas[pygame.K_RIGHT]: 
        x += 5
    if teclas[pygame.K_UP]: 
        y -= velocidad
    if teclas[pygame.K_DOWN]: 
        y += 5

    #Rellenamos la pantalla
    pantalla.fill(NEGRO)
    pygame.draw.rect(pantalla, (0, 255, 0), (x, y, 200, 150))

    pygame.display.update()

pygame.quit()