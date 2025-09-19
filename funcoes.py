"""
    Funções são blocos que podem ou não ter dados de saida(retorno), mas, sempre de entrada(zero ou mais parametros de entrada). São códigos 'locais' que permitem serem reutilizados apenas chamando a função. Como entrada, utilizamos parametros de entrada(funcionam como variaveis) e argumentos para valores de execução
    Ex:
"""

def olaMundo(nome):#'nome' é um parametro
    print(f'Olá Mundo sou {nome}!')
    
olaMundo('Luís')#'Luís' é um argumento



#Função sem parametros:

def js():#Função sem parametros
    print('JavaScript é mais organizado do que python!')

js()#Retorno sem argumentos, retorna uma função 'pura'



#Argumentos e parametros dentro de expressão: (utilizando return)

def calculo(numero):
    return(numero * 2)

print(calculo(3) + 5)#O '3' representa o parametro 'numero' e esta retornando multiplicado por 2. Quanto imprimido na expressão, é somado o retorno + o 5