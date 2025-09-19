import os
os.system('cls')

tabuleiro = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
    ]

jogador = 'X'

def exibeTabuleiro():
    print('coluna:  0   1   2')
    for indice, linha in enumerate(tabuleiro):
        print(f'linha:{indice}  {linha[0]} | {linha[1]} | {linha[2]}')
        if indice < 2:
            print('        ---+---+---')

exibeTabuleiro()

def jogada(linha, coluna):
    if (
        not 0 <= linha <= 2 or
        not 0 <= coluna <= 2 or
        tabuleiro[linha][coluna] != ' '
    ):
        print('Jogada inválida!')
        return jogador
    tabuleiro[linha][coluna] = jogador
    return 'O' if jogador == 'X' else 'X'

def ganhador():
    for linha in range(3):
        if (
            (
                tabuleiro[linha][0] != ' ' and
                tabuleiro[linha][0] == tabuleiro[linha][1] and
                tabuleiro[linha][1] == tabuleiro[linha][2]
            )
        ):
            print(f'Vitória de {tabuleiro[linha][0]} !')
            return True
    for coluna in range(3):
        if (
            (
                tabuleiro[0][coluna] != ' ' and
                tabuleiro[0][coluna] == tabuleiro[1][coluna] and
                tabuleiro[1][coluna] == tabuleiro[2][coluna]
            )
        ):
            print(f'Vitória de {tabuleiro[0][coluna]} !')
            return True
    if (
        (
            tabuleiro[1][1] != ' ' and
            tabuleiro[0][0] == tabuleiro[1][1] and
            tabuleiro[2][2] == tabuleiro[1][1]
        ) or
        (
            tabuleiro[1][1] != ' ' and
            tabuleiro[0][2] == tabuleiro[1][1] and
            tabuleiro[2][0] == tabuleiro[1][1]
        )
    ):
        print(f'Vitória de {tabuleiro[1][1]} !')
        return True


def empate():
    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == ' ':
                    return False
    print('Empate!')            
    return True


while True:
    print()
    print(f'Jogador: {jogador}, sua vez!')
    print()
    try:
        linha = int(input('Digite a linha: '))
        coluna = int(input('Digite a coluna:')) 
        os.system('cls')
        jogador = jogada(linha, coluna)
        print()
    except (ValueError, IndexError):
        os.system('cls')
        print('ERRO: Use apenas números inteiros entre 0 e 2')

    if ganhador() or empate():
        print()
        exibeTabuleiro()
        break
            
    exibeTabuleiro()