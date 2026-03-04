import pygame

pygame.init()

#Creamos una pantalla con pygame.display
pantalla = pygame.display.set_mode((800, 600))
#Le ponemos un título
pygame.display.set_caption("Juego nave")

#Inicializamos todo
puntos = 0
colisionando = False
enemigo_visible = False
estado = "inicio"

#Cargamos la fuente y el texto
fuente = pygame.font.Font("assets/fuentes/ARCADE_I.TTF", 22)
fuente2 = pygame.font.Font("assets/fuentes/ARCADE_I.TTF", 40)
fuente3 = pygame.font.Font("assets/fuentes/ARCADE_I.TTF", 16)
textoTitulo = fuente2.render("Tremenda nave", True, (255, 255, 255))
textoMensaje = fuente3.render("Pulsa espacio para empezar", True, (255, 255, 38))

#Cargamos personajes y fondos
jugador = pygame.image.load("assets/imagenes/player2.png")
enemigo = pygame.image.load("assets/imagenes/enemigo.png")
fondo = pygame.image.load("assets/imagenes/fondo3.png")
fondoInicio = pygame.image.load("assets/imagenes/fondo.png")
#Rectángulos para las colisiones entre jugador y enemigo
jugador_rect = jugador.get_rect()
enemigo_rect = enemigo.get_rect()

#Cargamos la música y efectos de sonido
movimiento = pygame.mixer.Sound("assets/musica/sonido-nave.mp3")
movimiento.set_volume(0.3)
explosion = pygame.mixer.Sound("assets/musica/explosion.mp3")
pygame.mixer.music.load("assets/musica/8-bit-music.mp3")
pygame.mixer.music.play(-1)

reloj = pygame.time.Clock()
EVENTO_TIEMPO = pygame.USEREVENT + 1
pygame.time.set_timer(EVENTO_TIEMPO, 5000) 

#Posición de inicio del jugador
x = 345
y = 500
velocidad = 200

#Posición de inicio del enemigo
e_x = 300
e_y = 100
e_velocidad = 200

#Colores
BLANCO = (255, 255, 255) 
NEGRO = (0, 0, 0) 
ROJO = (255, 0, 0) 
VERDE = (0, 255, 0) 
AZUL = (0, 0, 255)

#Bucle principal
ejecutando = True
while ejecutando:
    dt = reloj.tick(60) / 1000
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        #Detectar pulsación de espacio en pantalla de inicio
        if estado == "inicio" and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                estado = "jugando"
        
        if evento.type == EVENTO_TIEMPO and estado == "jugando":
             enemigo_visible = True
             e_x = 0


    #Rellenamos la pantalla
    pantalla.fill(NEGRO)

    #Pantalla de inicio
    if estado == "inicio":
        #Cargamos el fondo
        pantalla.blit(fondoInicio, (0, 0))

        #Cargamos el texto
        pantalla.blit(textoTitulo, (140,160))
        pantalla.blit(textoMensaje, (192,210))

    #Juego
    elif estado == "jugando":
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT]: 
            x -= velocidad * dt
            movimiento.play()
        if teclas[pygame.K_RIGHT]: 
            x += velocidad * dt
            movimiento.play()
        if teclas[pygame.K_UP]: 
            y -= velocidad * dt
            movimiento.play()
        if teclas[pygame.K_DOWN]: 
            y += velocidad * dt
            movimiento.play()
    
        #Ponemos límites al movimiento del personaje
        if x < 0:
            x = 0
        elif x > 724:
            x = 724
        if y < 0:
            y = 0
        elif y > 510:
            y = 510

        #Rectángulos para colisiones entre los personajes
        jugador_rect.topleft = (x, y)
        enemigo_rect.topleft = (e_x, e_y)

        #Cargamos las imagenes
        pantalla.blit(fondo, (0, 0)) #Cambiamos la posición
        pantalla.blit(jugador,jugador_rect)

        #El enemigo se mueve automáticamente de lado a lado
        if enemigo_visible:
            e_x += e_velocidad * dt
            enemigo_rect.x = e_x
            pantalla.blit(enemigo,enemigo_rect)
            
            #Si el enemigo toca el borde derecho
            if enemigo_rect.right >= 800:
                e_velocidad *= -1
            #Si toca el borde izquierdo
            if enemigo_rect.left <= 0:
                e_velocidad *= -1
        

        if jugador_rect.colliderect(enemigo_rect):
            if not colisionando:
                explosion.play()
                puntos += 1
                enemigo_visible = False
                colisionando = True
        else:
             colisionando = False

        #Cargamos el texto
        textoPuntos = fuente.render(f"Puntos: {puntos}", True, (255, 255, 38))
        pantalla.blit(textoPuntos, (50,40))

    pygame.display.update()

pygame.quit()