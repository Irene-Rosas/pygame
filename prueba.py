#Importamos e inicializamos la libreria de pygame
import pygame
pygame.init()

#Colores
BLANCO = (255, 255, 255) 
NEGRO = (0, 0, 0) 
ROJO = (255, 0, 0) 
VERDE = (0, 255, 0) 
AZUL = (0, 0, 255) 

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Mi primer juego con Pygame")

#Generamos una superficie manualmente (Surface es un área donde se pueden dibujar gráficos)
cuadro = pygame.Surface((200, 150))
cuadro.fill((255, 0, 0))  # rojo  

#Bucle principal
ejecutando = True
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    '''
    #Pintamos cosas en la pantalla
    pantalla.fill(BLANCO) #Fondo blanco
    pygame.draw.rect(pantalla, (0, 255, 0), (100, 100, 200, 150)) #100,100 = posición; 200,150 = tamaño
    pygame.draw.circle(pantalla, (255, 0, 0), (400, 300), 50) #400,300 = posición; 50 = radio
    '''
    #Cargamos las imagennes
    imagen = pygame.image.load("player3.png")
    fondo = pygame.image.load("fondo3.png")
    
    imagen = pygame.transform.scale(imagen,(90,90)) #Cambiamos el tamaño
    fondo = pygame.transform.scale(fondo,(800,600))
     
    pantalla.blit(fondo, (0, 0)) #Cambiamos la posición
    pantalla.blit(imagen, (345, 500))

    #Actualizamos la pantalla
    pygame.display.update()
pygame.quit()