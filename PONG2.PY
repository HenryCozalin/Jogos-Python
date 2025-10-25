import pygame
import random


pygame.init()


largura_tela = 800
altura_tela = 600
tela = pygame.display.set_mode((largura_tela, altura_tela))
pygame.display.set_caption("🏓 Pong Deluxe")


branco = (255, 255, 255)
preto = (0, 0, 0)


fonte = pygame.font.Font(None, 60)
try:
    pygame.mixer.init()
    som_colisao = pygame.mixer.Sound("pong.wav")  
except:
    som_colisao = None  


largura_raquete = 15
altura_raquete = 100
velocidade_raquete = 8


raio_bola = 10
velocidade_inicial = 5


pontuacao1 = 0
pontuacao2 = 0


class Raquete:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, largura_raquete, altura_raquete)

    def desenhar(self, tela):
        pygame.draw.rect(tela, branco, self.rect)

    def mover(self, tecla_cima, tecla_baixo):
        keys = pygame.key.get_pressed()
        if keys[tecla_cima] and self.rect.top > 0:
            self.rect.y -= velocidade_raquete
        if keys[tecla_baixo] and self.rect.bottom < altura_tela:
            self.rect.y += velocidade_raquete

    def mover_ia(self, bola):
        if self.rect.centery < bola.rect.centery and self.rect.bottom < altura_tela:
            self.rect.y += velocidade_raquete * 0.85
        if self.rect.centery > bola.rect.centery and self.rect.top > 0:
            self.rect.y -= velocidade_raquete * 0.85


class Bola:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - raio_bola, y - raio_bola, raio_bola * 2, raio_bola * 2)
        self.velocidade_x = random.choice([-velocidade_inicial, velocidade_inicial])
        self.velocidade_y = random.choice([-velocidade_inicial, velocidade_inicial])

    def desenhar(self, tela):
        pygame.draw.ellipse(tela, branco, self.rect)

    def mover(self):
        self.rect.x += self.velocidade_x
        self.rect.y += self.velocidade_y

    def verificar_colisoes(self, raquete1, raquete2):
        if self.rect.top <= 0 or self.rect.bottom >= altura_tela:
            self.velocidade_y *= -1

        if self.rect.colliderect(raquete1.rect) or self.rect.colliderect(raquete2.rect):
            self.velocidade_x *= -1
            self.velocidade_x *= 1.05  
            if som_colisao:
                som_colisao.play()

    def resetar(self):
        self.rect.center = (largura_tela // 2, altura_tela // 2)
        self.velocidade_x = random.choice([-velocidade_inicial, velocidade_inicial])
        self.velocidade_y = random.choice([-velocidade_inicial, velocidade_inicial])


raquete1 = Raquete(30, altura_tela // 2 - altura_raquete // 2)
raquete2 = Raquete(largura_tela - 45, altura_tela // 2 - altura_raquete // 2)
bola = Bola(largura_tela // 2, altura_tela // 2)

relogio = pygame.time.Clock()
rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    raquete1.mover(pygame.K_w, pygame.K_s)
    raquete2.mover_ia(bola)  

    bola.mover()
    bola.verificar_colisoes(raquete1, raquete2)

    
    if bola.rect.left <= 0:
        pontuacao2 += 1
        bola.resetar()
    if bola.rect.right >= largura_tela:
        pontuacao1 += 1
        bola.resetar()

    
    tela.fill(preto)
    raquete1.desenhar(tela)
    raquete2.desenhar(tela)
    bola.desenhar(tela)

    
    pygame.draw.aaline(tela, branco, (largura_tela // 2, 0), (largura_tela // 2, altura_tela))

    
    texto = fonte.render(f"{pontuacao1}   {pontuacao2}", True, branco)
    tela.blit(texto, (largura_tela // 2 - texto.get_width() // 2, 20))

   
    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
