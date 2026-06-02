import pygame
import pandas
import random
import math


#colors
black = (0,0,0)
white = (255,255,255)
red = (255,0,0)
green = (0,255,0)
lightBlue = (200,200,255)
blue = (100,100,255)


#setup for screen
window = pygame.display.set_mode((1000,700))


#font
pygame.font.init()


#font size
font = pygame.font.SysFont('Courier New', 50, bold=True)


tabuleiroData = [['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                 ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n']]


jogoData = [['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
            ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n']]


escondendoNumeros = True
tabuleiroPreenchido = True
clickLastStatus = False
clickPositionX = -1
clickPositionY = -1
numero = 0


def TabuleiroHover(window, mousePositionX, mousePositionY):
    quadrado = 66.7
    ajuste = 50

    x = (math.ceil((mousePositionX - ajuste) / quadrado) - 1)
    y = (math.ceil((mousePositionY - ajuste) / quadrado) -1)

    pygame.draw.rect(window , white , (0, 0, 1000, 700))

    if x >= 0 and x <=8 and y >= 0 and y <= 8:
        pygame.draw.rect(window, lightBlue, ((ajuste + x * quadrado, ajuste + y * quadrado, quadrado, quadrado)))


def CelulaSelecionada(window, mousePositionX, mousePositionY, clickLastStatus, click, x, y):
    quadrado = 66.7
    ajuste = 50

    if clickLastStatus == True and click == True:
        x = (math.ceil((mousePositionX - ajuste) / quadrado) - 1)
        y = (math.ceil((mousePositionY - ajuste) / quadrado) -1)

    if x >= 0 and x <=8 and y >= 0 and y <= 8:
        pygame.draw.rect(window, blue, ((ajuste + x * quadrado, ajuste + y * quadrado, quadrado, quadrado)))
    
    return x, y


def Tabuleiro(window):
    pygame.draw.rect(window, black, (50, 50, 600, 600), 6)
    pygame.draw.rect(window, black, (50, 250, 600, 200), 6)
    pygame.draw.rect(window, black, (250, 50, 200, 600), 6)
    pygame.draw.rect(window, black, (50, 117, 600, 67), 2)
    pygame.draw.rect(window, black, (50, 317, 600, 67), 2)
    pygame.draw.rect(window, black, (50, 517, 600, 67), 2)
    pygame.draw.rect(window, black, (117, 50, 67, 600), 2)
    pygame.draw.rect(window, black, (317, 50, 67, 600), 2)
    pygame.draw.rect(window, black, (517, 50, 67, 600), 2)


def BotaoRestart (window):
    pygame.draw.rect(window, green, (700, 50, 250, 100))
    palavra = font.render('Restart', True, black)
    window.blit(palavra, (725, 75))


def LinhaEscolhida(tabuleiroData, y):
    linhaSorteada = tabuleiroData[y]
    return linhaSorteada


def ColunaEscolhida(tabuleiroData, x):
    colunaSorteada = []

    for n in range(8):
        colunaSorteada.append(tabuleiroData[n][x])

    return colunaSorteada


def QuadranteSelecionado(tabuleiroData, x, y):
    quadrante = []

    if x >= 0 and x <= 2 and y >= 0 and y <= 2:
        quadrante.extend([tabuleiroData[0][0], tabuleiroData[0][1], tabuleiroData[0][2],
                          tabuleiroData[1][0], tabuleiroData[1][1], tabuleiroData[1][2],
                          tabuleiroData[2][0], tabuleiroData[2][1], tabuleiroData[2][2]])

    elif x >= 3 and x <= 5 and y >= 0 and y <= 2:
        quadrante.extend([tabuleiroData[0][3], tabuleiroData[0][4], tabuleiroData[0][5],
                          tabuleiroData[1][3], tabuleiroData[1][4], tabuleiroData[1][5],
                          tabuleiroData[2][3], tabuleiroData[2][4], tabuleiroData[2][5]])

    elif x >= 6 and x <= 8 and y >= 0 and y <= 2:
        quadrante.extend([tabuleiroData[0][6], tabuleiroData[0][7], tabuleiroData[0][8],
                          tabuleiroData[1][6], tabuleiroData[1][7], tabuleiroData[1][8],
                          tabuleiroData[2][6], tabuleiroData[2][7], tabuleiroData[2][8]])

    elif x >= 0 and x <= 2 and y >= 3 and y <= 5:
        quadrante.extend([tabuleiroData[3][0], tabuleiroData[3][1], tabuleiroData[3][2],
                          tabuleiroData[4][0], tabuleiroData[4][1], tabuleiroData[4][2],
                          tabuleiroData[5][0], tabuleiroData[5][1], tabuleiroData[5][2]])
        
    elif x >= 3 and x <= 5 and y >= 3 and y <= 5:
        quadrante.extend([tabuleiroData[3][3], tabuleiroData[3][4], tabuleiroData[3][5],
                          tabuleiroData[4][3], tabuleiroData[4][4], tabuleiroData[4][5],
                          tabuleiroData[5][3], tabuleiroData[5][4], tabuleiroData[5][5]])

    elif x >= 6 and x <= 8 and y >= 3 and y <= 5:
        quadrante.extend([tabuleiroData[3][6], tabuleiroData[3][7], tabuleiroData[3][8],
                          tabuleiroData[4][6], tabuleiroData[4][7], tabuleiroData[4][8],
                          tabuleiroData[5][6], tabuleiroData[5][7], tabuleiroData[5][8]])


    elif x >= 0 and x <= 2 and y >= 6 and y <= 8:
        quadrante.extend([tabuleiroData[6][0], tabuleiroData[6][1], tabuleiroData[6][2],
                          tabuleiroData[7][0], tabuleiroData[7][1], tabuleiroData[7][2],
                          tabuleiroData[8][0], tabuleiroData[8][1], tabuleiroData[8][2]])
        

    elif x >= 3 and x <= 5 and y >= 6 and y <= 8:
        quadrante.extend([tabuleiroData[6][3], tabuleiroData[6][4], tabuleiroData[6][5],
                          tabuleiroData[7][3], tabuleiroData[7][4], tabuleiroData[7][5],
                          tabuleiroData[8][3], tabuleiroData[8][4], tabuleiroData[8][5]])
        

    elif x >= 6 and x <= 8 and y >= 6 and y <= 8:
        quadrante.extend([tabuleiroData[6][6], tabuleiroData[6][7], tabuleiroData[6][8],
                          tabuleiroData[7][6], tabuleiroData[7][7], tabuleiroData[7][8],
                          tabuleiroData[8][6], tabuleiroData[8][7], tabuleiroData[8][8]])
    
    return quadrante


def PreenchendoQuadrantes(tabuleiroData, x2, y2):
    quadrantePreenchido = True
    loop = 0
    tryCount = 0
    numero = 1

    while quadrantePreenchido == True:
        x = random.randint(x2, x2 + 2)
        y = random.randint(y2, y2 + 2)
        linhaSorteada = LinhaEscolhida(tabuleiroData, y)
        colunaSorteada = ColunaEscolhida(tabuleiroData, x)
        quadrante = QuadranteSelecionado(tabuleiroData, x, y)

        if tabuleiroData[y][x] == 'n' and numero not in linhaSorteada and numero not in colunaSorteada and numero not in quadrante:
            tabuleiroData[y][x] = numero
            numero += 1

        loop += 1

        if loop == 50:
            tabuleiroData[y2][x2] = 'n'
            tabuleiroData[y2][x2 + 1] = 'n'
            tabuleiroData[y2][x2 +2] = 'n'
            tabuleiroData[y2 + 1][x2] = 'n'
            tabuleiroData[y2 + 1][x2 + 1] = 'n'
            tabuleiroData[y2 + 1][x2 + 2] = 'n'
            tabuleiroData[y2 + 2][x2] = 'n'
            tabuleiroData[y2 + 2][x2 + 1] = 'n'
            tabuleiroData[y2 + 2][x2 + 2] = 'n'
            loop = 0
            numero = 1
            tryCount += 1

        if tryCount == 10:
            break

        count = 0

        for n in range(9):
            if quadrante[n] != 'n':
                count += 1

        if count == 9:
            quadrantePreenchido = False

    return tabuleiroData


def ReiniciandoTabuleiroData(tabuleiroData):
    tabuleiroData = [['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n'],
                     ['n', 'n', 'n', 'n', 'n', 'n', 'n', 'n', 'n']]
    return tabuleiroData


def GabaritoDoTabuleiro(tabuleiroData, tabuleiroPreenchido):
    while tabuleiroPreenchido == True:
        #Quadrante 1
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 0, 0)
        
        #Quadrante 2
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 3, 0)

        #Quadrante 3
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 6, 0)

        #Quadrante 4 
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 0, 3)

        #Quadrante 7
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 0, 6)

        #Quadrante 5
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 3, 3)

        #Quadrante 8
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 3, 6)

        #Quadrante 6
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 6, 3)

        #Quadrante 9
        tabuleiroData = PreenchendoQuadrantes(tabuleiroData, 6, 6)

        for nn in range(9):
            for n in range(9):
                if tabuleiroData[nn][n] == 'n':
                    tabuleiroData = ReiniciandoTabuleiroData(tabuleiroData)

        count = 0

        for nn in range(9):
            for n in range(9):
                if tabuleiroData[nn][n] != 'n':
                    count += 1

        if count == 81:
            tabuleiroPreenchido = False
            print(pandas.DataFrame(tabuleiroData))

    return tabuleiroData, tabuleiroPreenchido


def EscondendoNumeros(tabuleiroData, jogoData, escondendoNumeros):
    if escondendoNumeros == True:
        for n in range(40):
            sorteandoNumero = True
            while sorteandoNumero == True:
                x = random.randint(0, 8)
                y = random.randint(0, 8)

                if jogoData[y][x] == 'n':
                    jogoData[y][x] = tabuleiroData[y][x]
                    sorteandoNumero = False

        #print(pandas.DataFrame(jogoData))
        escondendoNumeros = False
    
    return jogoData, escondendoNumeros


def EscrevendoNumeros(window, jogoData):
    quadrado =  66.7
    ajuste = 67
    for nn in range(9):
        for n in range(9):
            if jogoData[nn][n] != 'n':
                palavra = font.render(str(jogoData[nn][n]), True, black)
                window.blit(palavra, (ajuste + n * quadrado, ajuste - 5 + nn * quadrado))
                if jogoData[nn][n] == 'X':
                    palavra = font.render(str(jogoData[nn][n]), True, red)
                    window.blit(palavra, (ajuste + n * quadrado, ajuste - 5 + nn * quadrado))


def DigitandoNumero(numero):
    try:
        numero = int(numero[1])
    except:
        numero = int(numero)
    return numero


def ChecandoNumeroDigitado(window, tabuleiroData, jogoData, clickPositionX, clickPositionY, numero):
    x = clickPositionX
    y = clickPositionY
    if x >= 0 and x <= 8 and y >= 0 and y <=8 and tabuleiroData[y][x] == numero and jogoData[y][x] == 'n' and numero != 0 :
        jogoData[y][x] = numero
        numero = 0
    if x >= 0 and x <= 8 and y >= 0 and y <=8 and tabuleiroData[y][x] == numero and jogoData[y][x] == numero and numero != 0 :
        pass
    if x >= 0 and x <= 8 and y >= 0 and y <=8 and tabuleiroData[y][x] != numero and jogoData[y][x] == 'n' and numero != 0 :
        jogoData[y][x] = 'X'
        numero = 0 
    if x >= 0 and x <= 8 and y >= 0 and y <=8 and tabuleiroData[y][x] == numero and jogoData[y][x] == 'X' and numero != 0 :
        jogoData[y][x] = numero
        numero = 0
    return jogoData, numero


def ClickBotaoRestart(mousePositionX, mousePositionY, clickLastStatus, click, tabuleiroPreenchido, escondendoNumeros, tabuleiroData, jogoData):
    x = mousePositionX
    y = mousePositionY
    if x >= 700 and x <= 950 and y >= 50 and y <= 150 and clickLastStatus == False and click == True:
        tabuleiroPreenchido = True
        escondendoNumeros = True
        tabuleiroData = ReiniciandoTabuleiroData(tabuleiroData)
        jogoData = ReiniciandoTabuleiroData(jogoData)

    return tabuleiroPreenchido, escondendoNumeros, tabuleiroData, jogoData

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:
            numero = pygame.key.name(event.key)

    #position variable
    mouse = pygame.mouse.get_pos()
    mousePositionX = mouse[0]
    mousePositionY = mouse[1]

    #mouse variable
    click = pygame.mouse.get_pressed()

    #game
    TabuleiroHover(window, mousePositionX, mousePositionY)
    clickPositionX, clickPositionY = CelulaSelecionada(window, mousePositionX, mousePositionY, clickLastStatus, click[0], clickPositionX, clickPositionY)
    Tabuleiro(window)
    BotaoRestart(window)
    tabuleiroData, tabuleiroPreenchido = GabaritoDoTabuleiro(tabuleiroData, tabuleiroPreenchido)
    jogoData, escondendoNumeros = EscondendoNumeros(tabuleiroData, jogoData, escondendoNumeros)
    EscrevendoNumeros(window, jogoData)
    numero = DigitandoNumero(numero)
    jogoData, numero = ChecandoNumeroDigitado(window, tabuleiroData, jogoData, clickPositionX, clickPositionY, numero)
    tabuleiroPreenchido, escondendoNumeros, tabuleiroData, jogoData = ClickBotaoRestart(mousePositionX, mousePositionY, clickLastStatus, click[0], tabuleiroPreenchido, escondendoNumeros, tabuleiroData, jogoData)

    #click last status
    if click[0] == True:
        clickLastStatus = True

    else:
        clickLastStatus = False

    pygame.display.update()