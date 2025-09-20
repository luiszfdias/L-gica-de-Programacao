import os

print('Bem vindo ao WebMagic!🎩')
input('<Enter> para começar')

def nvl1():
    os.system('cls')
    print('Vou advinhar o número que você pensar!')
    print('Pense em um número inteiro de 1 a 10')
    input('<Enter> p/ continuar')

    print('Agora multiplique por 3 some + 15')

    x = int(input('Qual foi o resultado dessa conta? '))
    os.system('cls')

    x = (x-15) / 3

    print(f'O número que você pensou foi {x}🎉🎉🎉')

def nvl2():
    os.system('cls') 

    print('Agora escolha 2 números inteiros de 1 a 10!')
    input('<Enter> p/ continuar')
    print()
    print('Some os dois e multiplique por 10')
    print('Agora some o maior número ao valor')
    print()
    soma = int(input('Qual foi o resultado da conta: '))

    x = soma % 10
    y = (x * 11 - soma) / -10

    print(f'Os números que você pensou foram {x} e {y}!😎🎉')

while True:
    nvl1()
    print()
    continuar = input('Deseja passar para o nivel 2? [s/n]: ')
    if continuar.lower() == 's':
        nvl2(),
        print(🪄 🪄 'Espero que tenha gostado dos meus truques!🪄 🪄 ')
        break
    else:
        os.system('cls')
        print('Alakazim, esse é o fim!🎩🐇')
        break






