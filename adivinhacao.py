import os

os.system('cls')

print('Olá bora jogar um jogo de advinhação? <Enter>')
input()
os.system('cls')


perguntas = [
    ['O animal que você pensou gosta de banana?', 'macaco']
]

while True:

    print('Pense em um animal...')

    acertou = False
    for pergunta in perguntas:
        print()
        resposta = input( f'{ pergunta[0] } s/n: ')

        if resposta.lower() == 's':
            print()
            print( f'você pensou em { pergunta[1] }!')
            acertou = True
            break

    if not acertou:
        print('Desisto, não sei o animal!')
        print()
        animal = input('Qual animal você pensou?: ')
        novapergunta = input('Diga uma caracteristica do animal de você pensou: ')
        print()
        perguntas.append([ novapergunta, animal ])

    jogar = input('Gostaria de continuar jogando? [s/n]: ')
    if jogar.lower() != 's':
        print('Obrigado por jogar, volte sempre!')
        print()
        break

        
        


