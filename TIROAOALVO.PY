import pygame
import random

pygame.init()


largura_tela = 800
altura_tela = 600
tela = pygame.display.set_mode((largura_tela, altura_tela))
pygame.display.set_caption('Jogo do Clique 🎯')


PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)


relogio = pygame.time.Clock()
TAMANHO_ALVO = 60
alvo_rect = pygame.Rect(random.randint(0, largura_tela - TAMANHO_ALVO),
                        random.randint(0, altura_tela - TAMANHO_ALVO),
                        TAMANHO_ALVO, TAMANHO_ALVO)

pontuacao = 0
tempo_total = 30  
inicio_tempo = None  
jogo_ativo = True

fonte = pygame.font.SysFont("bahnschrift", 35)


rodando = True
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

        if jogo_ativo and event.type == pygame.MOUSEBUTTONDOWN:
            if inicio_tempo is None:
                inicio_tempo = pygame.time.get_ticks()  

            if alvo_rect.collidepoint(event.pos):
                pontuacao += 1
                TAMANHO_ALVO = max(20, TAMANHO_ALVO - 2)
                alvo_rect.x = random.randint(0, largura_tela - TAMANHO_ALVO)
                alvo_rect.y = random.randint(0, altura_tela - TAMANHO_ALVO)
                alvo_rect.width = TAMANHO_ALVO
                alvo_rect.height = TAMANHO_ALVO

        if not jogo_ativo and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                pontuacao = 0
                TAMANHO_ALVO = 60
                alvo_rect.size = (TAMANHO_ALVO, TAMANHO_ALVO)
                inicio_tempo = None
                jogo_ativo = True

    tela.fill(PRETO)

    if jogo_ativo:
        
        if inicio_tempo is not None:
            tempo_decorrido = (pygame.time.get_ticks() - inicio_tempo) / 1000
            tempo_restante = max(0, tempo_total - tempo_decorrido)
        else:
            tempo_restante = tempo_total

        
        if tempo_restante <= 0 and inicio_tempo is not None:
            jogo_ativo = False
        else:
            cor_alvo = random.choice([VERMELHO, VERDE, AZUL])
            pygame.draw.ellipse(tela, cor_alvo, alvo_rect)

        texto_ponto = fonte.render(f"Pontos: {pontuacao}", True, BRANCO)
        texto_tempo = fonte.render(f"Tempo: {int(tempo_restante)}s", True, BRANCO)

        tela.blit(texto_ponto, (10, 10))
        tela.blit(texto_tempo, (largura_tela - 200, 10))

    else:
        msg = fonte.render("⏰ Tempo esgotado!", True, VERMELHO)
        pontos_final = fonte.render(f"Sua pontuação: {pontuacao}", True, BRANCO)
        reiniciar = fonte.render("Pressione R para jogar novamente", True, VERDE)

        tela.blit(msg, (largura_tela/2 - 150, altura_tela/2 - 60))
        tela.blit(pontos_final, (largura_tela/2 - 180, altura_tela/2))
        tela.blit(reiniciar, (largura_tela/2 - 230, altura_tela/2 + 60))

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
