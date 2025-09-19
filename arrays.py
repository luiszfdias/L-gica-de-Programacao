# Arrays são formas de guardar varios valores em uma unica variavel
# É possivel gravar matrizes em variaveis, basta colocar um array dentro de outro, como no exemplo abaixo 

x = [1, 2, 3, [3, 2, 1], 4, 5]
# Nesse caso sequeremos expecificar qual vetor estamos utilizando em usariamos ex. print(x[3]) → isso mostraria apenas [3, 2, 1]. Pois ele começa em 0 e estamos pedindo o "vetor interno"

print(x[3])

#  Outros exemplos

notas = [5, 6 ,7.5, 6, 9.8]

media = 0

for nota in notas:
    media += nota

media /= 4

print(f'A média desse aluno é: {media}')

# Colocamos 'f' antes das aspas para identificar um f-string: formatted string literal. Isso faz com que conseguimos adicionar uma variavel em forma de objeto dentro da string, para deixar o código mais 'limpo'

