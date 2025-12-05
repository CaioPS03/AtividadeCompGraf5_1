# arquivo: tri_rgb.py
import sys
import pygame
from OpenGL.GL import *
from pygame.locals import *

def desenhar_triangulo_centro(largura, altura):
    # Posição centralizada: usa coordenadas da tela (0..largura, 0..altura) com glOrtho configurado
    cx = largura / 2.0
    cy = altura / 2.0
    tamanho = 120.0  # distância do centro aos vértices (aprox)

    # Vértices do triângulo (um em cima, dois em baixo)
    v1 = (cx, cy + tamanho)         # topo
    v2 = (cx - tamanho, cy - tamanho)  # inferior esquerdo
    v3 = (cx + tamanho, cy - tamanho)  # inferior direito

    glBegin(GL_TRIANGLES)
    # Vértice 1: vermelho
    glColor3f(1.0, 0.0, 0.0)
    glVertex2f(v1[0], v1[1])

    # Vértice 2: verde
    glColor3f(0.0, 1.0, 0.0)
    glVertex2f(v2[0], v2[1])

    # Vértice 3: azul
    glColor3f(0.0, 0.0, 1.0)
    glVertex2f(v3[0], v3[1])
    glEnd()

def executar():
    pygame.init()
    largura, altura = 800, 600
    pygame.display.set_mode((largura, altura), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Triângulo RGB - Aula 5 (modificado)")

    # Projeção 2D com coordenadas na escala da janela (origem em 0,0 bottom-left)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0, largura, 0, altura, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # Limpeza / blending (caso queira transparência depois)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    clock = pygame.time.Clock()
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == KEYDOWN and evento.key == K_ESCAPE:
                pygame.quit()
                sys.exit()

        glClearColor(0.1, 0.1, 0.1, 1.0)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # desenha o triângulo colorido central
        desenhar_triangulo_centro(largura, altura)

        pygame.display.flip()
        clock.tick(60)  # 60 FPS

if __name__ == "__main__":
    executar()
