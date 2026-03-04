import pygame

pygame.init()

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Música")

#Cargamos la fuente y el texto
fuente = pygame.font.Font("ARCADE_I.TTF", 20)
texto = fuente.render("Hola Pygame", True, (255, 255, 255))
pantalla.blit(texto, (100,50)) 

#Cargamos la música
pygame.mixer.music.load("musica.mp3")
pygame.mixer.music.play(-1)

#Bucle principal
ejecutando = True
while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    

    pygame.display.update()

pygame.quit()