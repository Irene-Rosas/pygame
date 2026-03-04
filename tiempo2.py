import pygame

pygame.init()

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Tiempo2")

reloj = pygame.time.Clock()

EVENTO_TIEMPO = pygame.USEREVENT + 1
pygame.time.set_timer(EVENTO_TIEMPO, 1000) 

ejecutando = True 

#Bucle principal
while ejecutando: 

    for evento in pygame.event.get(): 

        if evento.type == pygame.QUIT: 
            ejecutando = False 
        if evento.type == EVENTO_TIEMPO: 
            print("Ha pasado 1 segundo")

    pantalla.fill([255,255,255])
    pygame.display.update()
    reloj.tick(60)

pygame.quit()