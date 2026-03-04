import pygame

pygame.init()

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Colisiones")

#Colores
BLANCO = (255, 255, 255) 
NEGRO = (0, 0, 0) 
ROJO = (255, 0, 0) 
VERDE = (0, 255, 0) 
AZUL = (0, 0, 255)

#Jugadores
jugador = pygame.Rect(100, 100, 50, 50) 
enemigo = pygame.Rect(400, 300, 50, 50) 

velocidad = 1

ejecutando = True 

#Bucle principal
while ejecutando: 
    for evento in pygame.event.get(): 
        if evento.type == pygame.QUIT: 
             ejecutando = False

    teclas = pygame.key.get_pressed() 


    if teclas[pygame.K_LEFT]: 
        jugador.x -= velocidad 
    if teclas[pygame.K_RIGHT]: 
        jugador.x += velocidad 
    if teclas[pygame.K_UP]: 
        jugador.y -= velocidad 
    if teclas[pygame.K_DOWN]: 
        jugador.y += velocidad 

    if jugador.colliderect(enemigo):
        print("¡Has chocado contra el enemigo!")

    pantalla.fill(BLANCO) 
    pygame.draw.rect(pantalla, AZUL, jugador) 
    pygame.draw.rect(pantalla, ROJO, enemigo) 
    pygame.display.flip() 
    
pygame.quit()